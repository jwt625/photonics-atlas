# lit_433 batch report

Distilled 2026-12-04. Papers: lit:liu2019f, lit:simard2011, lit:domenech2014, lit:kennedy2002, lit:liu2017c.
Totals: 16 components, 154 metric rows, 0 attribute rows (no `modulator` family rows; see judgment call 1).
Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_433 --dry-run`
-> +16 components, +154 metrics, 0 errors (the 3 warnings printed belong to already merged papers).
Page-1 titles checked against the source rows: all five match (kennedy2002 is the particle-swarm paper the row names).

## lit:liu2019f (Electromechanical Brillouin scattering in integrated optomechanical waveguides; arXiv v1 of Optica 2019)

- 3 components / 16 metrics: `mode_converter.converter` rows for the three suspended AlN optomechanical waveguides
  of Fig. 3 (5 x 100 um, 5 x 500 um, 0.8 x 600 um; sibling designs). Each: highest Brillouin scattering efficiency
  (-56 / -58 / -67 dB, p.7) entered as `insertion_loss_db` 56 / 58 / 67 (statistic best, scope unspecified, measured),
  wavelength = the axis range of Fig. 3(c) / (d) / (e) with `wavelength_inferred`; width, length, 330 nm AlN
  thickness, sidewall angle 75 deg (author_estimate, "estimated"). 5 x 500 um row also gets `mech_frequency_mhz` 16400
  (16.4 GHz drive / sideband offset of Fig. 3(b), derived by unit conversion).
- Not entered: Lorentzian / sinc2 widths of efficiency vs RF frequency (19 / 21 / 31 MHz labels, "about 20 MHz to
  40 MHz" transmission band) and the passband tuning spans (~200 MHz homodyne, > 300 MHz heterodyne): no MHz
  bandwidth or tuning parameter for this class; IDT electromechanical efficiency 17 % (7.65 GHz mode 2.3 %), S11
  resonances 16.2 / 10.3 / 12.0 GHz and on-resonance impedance 12.57 - j30.85 ohm (circuit model of "a representative
  device", identity not tied to a Fig. 3 row, and not a photonic quantity); acoustic phase / group velocities, phase
  matching slope -0.20 nm/MHz, acoustic propagation lengths (>= ~150 um, ~25 um) and effective length ~150 um
  (notes only); theoretical near-unity efficiency at 1 mW acoustic power (SI, not cached); grating couplers and
  directional couplers (no values).
- Fab empty: "The devices are fabricated with standard nanofabrication processes" (p.3) and Methods (p.10) are passive
  with no org named, all authors at the University of Washington.
- Facility: `org_washington_nanofabrication_facility;org_molecular_analysis_facility` (p.10, "Parts of this work were
  carried out in the Minnesota Nano Center ... and the Washington Nanofabrication Facility / Molecular Analysis
  Facility"; joint printed alias exists).
- Missing org (facility): "Minnesota Nano Center" (p.10 acknowledgments). The registry holds
  `org_university_of_minnesota_nanofabrication_center` ("University of Minnesota Nanofabrication Center",
  lit:youngblood2014); if the org round confirms the Minnesota Nano Center is the renamed same facility, add it as an
  alias and append the id to the three rows. Not entered now.

## lit:simard2011 (Impact of Sidewall Roughness on Integrated Bragg Gratings, JLT 2011)

- 2 components / 15 metrics, both `reflector.bragg`, `row_kind: design`, platform `soi` (the paper's subject is SOI
  photonic-wire IBGs; waveguide dimensions not stated):
  - uniform 2.8 mm grating, kappa 1000 1/m (kappa L 2.8): ideal SLSR ~6 dB (p.6), mean SLSR per roughness set 1.4 /
    2.9 / 3.2 / 4.4 dB (Fig. 7(a) printed labels, 1000 gratings each, assigned by label colour), central-wavelength
    mean 1549.998 nm and std 42.37 pm for sigma 4 nm / Lc 300 nm (p.5; std row derived by pm -> nm conversion),
    kappa 10 1/cm and length 2800 um (derived unit conversions);
  - Gaussian-apodized 2.8 mm grating (FWHM 1.2 mm, integrated kappa 1.3): ideal SLSR ~42 dB, mean SLSR 7.3 / 15.9 /
    14.6 / 23.1 dB for the four roughness sets (p.6, Fig. 8(a)), length 2800 um.
- Not entered: experimental 2.8 mm weak / strong uniform and chirped gratings of Fig. 5 (p.4-5): compared only
  qualitatively, no platform / fab / geometry details, and the sentence presenting them carries the citation to a
  thesis (ref. 18, Dumon 2006), so their origin is ambiguous (values from cited work not entered; ambiguous sample
  identity); yield percentages (registry gap below); chirped-grating simulations (Fig. 4, 14 nm/cm chirp, spectra
  only), Fig. 3 low-pass-filter validation (3 mm, kappa 1000 1/m, sigma 3 nm, Lc 200 nm; method check), weak-grating
  analytical results (Figs. 11-15; theory), ideal unapodized SLSR ~10 dB for equal integrated kappa (notes).
- Fab / facility: none (design rows). Acknowledgment thanks a CMC Microsystems person for discussions (not a facility).

## lit:domenech2014 (Arbitrary Coupling Ratio MMI Couplers in SOI, JLT 2014)

- 8 components / 90 metrics: one `splitter.mmi` row per design #1-#8 (Table I): 50:50 A, 85:15 C (canonical), 95:05 B
  sym, 85:15 B sym, 75:25 C, 65:35 D, 55:45 D, 72:28 D (canonical). Per row: `split_ratio_pct` range of the per-die
  wavelength-averaged cross-labelled ratios K01 / K10 over dies A1-A3 and B1-B3 (Figs. 6 / 7,
  extracted_from_figure, +/- 0.2 pp), `excess_loss_db` range of the Fig. 8(a) points (author_estimate, scope
  per_component, method reference_structure), geometry from Table I (W 10 um, L*, Wt*, taper 50 um, wt 450 nm derived),
  220 nm Si, etch 130 nm (wafer A) and 160 nm (wafer B), 2 um BOX. MMI #1 also gets the printed imbalance rows
  0.52 dB (worst, dies A1 / B3) and < 0.34 dB (other dies), derived (the paper shows the 10 log10 arithmetic).
- Not entered: split deviations "+/- 0.01" (Fig. 4, MMI #2 / #3 on die A1) and "as low as +/- 0.02" (conclusion):
  no split-deviation parameter (open gap); standard deviations over wavelength (error bars of Figs. 6 / 7); MMI #8 K10
  range (A3 marker above the plotted axis, > 0.74); paper-wide average excess loss ~0.6 dB (abstract, p.6) kept in the
  row notes instead of a row, since it pools all eight designs; process-monitor metrology (waveguide 520-541 nm,
  grating line / space); FP ripple period 0.26 nm of the setup; straight reference waveguides (no loss value);
  focusing grating couplers (no values); comparison values of refs. 12 / 13 (other works).
- Fab: `org_astar_ime`, `process_name` "248 nm CMOS line multi-project wafer" ("fabricated ... using a 248 nm CMOS
  line multi-project wafer at the Institute of Micro-Electronics, Singapore", p.3). No facility.

## lit:kennedy2002 (Particle swarm optimization, Kennedy and Eberhart)

- 0 components / 0 metrics. The cached text is the right paper (page 1: "Particle Swarm Optimization", Kennedy /
  Eberhart), but it is an optimization-algorithm paper with no photonic component or measurement (benchmark function
  tests and neural-network training only).
- Registry metadata for the owner list: source row year 2002 vs the DOI 10.1109/icnn.1995.488968 (ICNN 1995).

## lit:liu2017c (Integrated continuous-wave aluminum nitride Raman laser, Optica 2017)

- 3 components / 33 metrics:
  - `resonator.ring` AlN-on-sapphire microring, outer radius 80 um: QL / Q0 / QC 1.2e6 / 2.3e6 / 2.6e6 (TM00) and
    0.9e6 / 1.5e6 / 2.2e6 (TE00), TE00 linewidth 211 MHz, FSR ~279 / 286 GHz (TM / TE), radius, 3.5 um width,
    1.2 um height, 418 nm unetched layer, 700 nm gap, 1.35 um bus (unit conversions derived).
  - `laser.other` CW Raman laser in the same ring: TM pump 1st Stokes (~1725 nm, threshold ~8 mW best, slope ~3.6 %,
    SMSR > 70 dB, discrete tuning 1700-1790 nm), TM 2nd Stokes (~1928.7 nm, 602 mW, 5.4 %, 11.3 mW at 794 mW), TE 1st
    Stokes (~1738 nm, 34 mW, 15 %, up to 13.5 mW at 126 mW), TE 2nd Stokes (1963.4 nm, 40 mW, 0.037 %).
  - `fiber_chip_coupler.edge` (1.35 -> 4 um taper at the cleaved m-plane facet): ~3 dB/facet, measured (directly
    stated per-facet value), method unspecified; facet width 4000 nm.
- Not entered: TM00 linewidth label "156 Hz" in Fig. 1(b) (evidently MHz; printed unit conflicts, so left out);
  Raman gain coefficients 0.45 / 0.25 cm/GW (deduced through the uncached supplement; material quantity), Raman shifts
  and phonon linewidths (material), facet reflection ~11 % ("in our estimation", coupler class has no reflectivity
  parameter), 60 / 100 um rings (Kerr combs, no values), comb lines at ~158 mW (qualitative), backward Stokes
  (qualitative), AlN index 2.1 (material).
- Fab empty: "we have designed and fabricated AlN microrings" (p.1) is first person, but the authors are at Tsinghua
  University and the Institute of Semiconductors, CAS (not one org); the AlN grower is not stated. No facility
  acknowledged (the acknowledgment thanks a Tsinghua professor for help with spectrum measurement: not a facility).

## Judgment calls for the auditor

1. liu2019f class: `mode_converter.converter` (backward TE0 -> forward TE0 with a 16 GHz frequency shift), following
   the acousto-optic precedents sohn2018 (released AlN, S0 Lamb wave, backward phase matching), kittlaus2020a and
   cheng2025, and the ruling that acousto-optic modulators stay out of the `modulator` family, although the paper calls
   the device a single-sideband modulator. Alternatives: `modulator.other` (would need attributes; eo_effect would be
   `other`) or `frequency_converter.other`.
2. liu2019f efficiency: printed dB efficiency entered as `insertion_loss_db` (cheng2025 precedent for a dB-printed
   conversion; sohn2018 kept a %-printed value in `coupling_efficiency_pct`). Scope `unspecified` (P0 is the carrier
   power, stated "in the waveguide" for Fig. 3(b); whether P_ASB is coupler-corrected is not stated). Wavelength =
   the scan range of each 2D plot, inferred.
3. simard2011: design rows from a statistical simulation (two gratings); experimental Fig. 5 data left out
   (ambiguous origin, ref. 18 on the same sentence).
4. domenech2014: excess-loss ranges read off Fig. 8(a) kept `author_estimate` (authors' +0.4 dB correction, "estimated",
   "best case") rather than `extracted_from_figure` (reading uncertainty in notes); split-ratio ranges
   `extracted_from_figure`. MMI #7 upper end uses the complement of a K00 marker because the K01 marker is above the
   axis; MMI #8 limited to K01. Whether to add one pooled ~0.6 dB `mean` row per design is open (I kept it in notes).
5. liu2017c: one laser row for both pump polarizations and both Stokes orders (operating points as conditions);
   Q0 / QC `measured` (coupling regime determined from the measured phase response); Stokes output and slope
   efficiencies `ref_plane` unspecified; TM linewidth with the printed "Hz" left out.

## Registry gaps (value, locator, proposed definition)

- liu2019f: passband width of an acousto-optic conversion vs RF drive frequency, 19 / 21 / 31 MHz (p.6 Fig. 3(c-e)
  labels; "about 20 MHz to 40 MHz", p.8) -> `rf_passband_mhz` on mode_converter / modulator: "full width at half
  maximum of the converted-sideband power vs drive frequency at fixed optical wavelength".
- liu2019f: tuning span of that passband by optical wavelength, ~200 MHz / > 300 MHz (p.8, Fig. 4) ->
  `rf_tuning_range_mhz`: "drive-frequency span over which the passband is tuned (actuator in condition)".
- liu2019f: IDT electromechanical conversion efficiency 17 % at 16.2 GHz (p.5, circuit model; also sohn2018 3.9 %)
  -> `transducer_efficiency_pct`: "electrical-to-acoustic power conversion efficiency of the drive transducer".
- liu2019f: acoustic propagation length ~25 um / >= ~150 um (p.7) -> `acoustic_propagation_length_um` (low priority).
- simard2011: fraction of fabricated (emulated) gratings meeting a criterion, e.g. ~10 % with SLSR > 3 dB, 95 % / 30 %
  with SLSR > 3 / 5 dB (p.5-6) -> `yield_pct`: "fraction of devices meeting the criterion in condition (simulated or
  measured population, n in n_samples)".
- domenech2014: split deviation +/- 0.01 / +/- 0.02 (p.4, p.7) -> the open `split_deviation` parameter (coupling
  ratio deviation from target over the stated band).
- liu2017c: facet power reflectivity ~11 % (p.4, estimate) -> `reflectivity_pct` widened to fiber_chip_coupler (low
  priority).
