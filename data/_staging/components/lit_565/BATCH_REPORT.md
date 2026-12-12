---
batch: lit_565
date: 2026-12-11
papers: lit:behunin2018, lit:colucci2022, lit:sia2020, lit:adar1994a, lit:martinelli1994
result: 14 components, 112 metric rows; merge dry-run 0 errors
---

# lit_565 batch report

All five cached texts match their source rows (page-1 titles checked). None has the garbled flag; adar1994a and
martinelli1994 are scanned IEEE PDFs whose text layer is fragmented in tables and figures, so Table I and Fig. 3 of
adar1994a were read from the page renders. No existing component rows for these papers.

| paper | components | metric rows |
|---|---|---|
| behunin2018 | 0 | 0 |
| colucci2022 | 2 | 9 |
| sia2020 | 5 | 35 |
| adar1994a | 6 | 51 |
| martinelli1994 | 1 | 17 |

## behunin2018 (arXiv, cascaded-order Brillouin laser noise theory)

- 0 rows. Analytical theory checked against stochastic numerical simulations only (abstract p.1: "We validate our
  results using stochastic numerical simulations"). Table I (p.8) is a list of simulation input parameters (coupling
  rate, decay rates, resonator length 0.0743 m, power coupling 0.0025, ...) not tied to any device of the paper;
  Figs. 4-9 are model outputs for that parameter set (e.g. Fig. 8 at 756 mW on-chip pump). The parameter set looks
  like a cited experimental resonator, but the paper does not say so; neither a fabricated nor a designed component
  of the paper exists. Same treatment as earlier theory-only papers (zhou2012, hafezi2012).

## colucci2022 (Optics Express, InGaAs nano-ridge O-band laser on 300 mm Si)

Measured vs simulated: the only device results are measured (lasing peaks, thresholds, SEM-measured grating period and
duty cycle); simulated items are the target duty cycle (37 %, "defined by simulations") and the mode leakage into
neighbouring ridges (no value). The intro values (1020 nm NR laser, NR photodiode 2e-8 A/cm2 and 0.65 A/W) are cited
earlier work (refs. 35-38) and not entered.

- `cmp_lit_colucci2022_dfb_nr_gen1` laser.dfb, iii_v_on_si_epi: lasing peak 1292 nm, measured period 198 nm, duty
  cycle 0.49 measured / 0.37 target (both % -> fraction, derived), trench 60 nm, ridge pitch 0.66 um.
- `cmp_lit_colucci2022_dfb_nr_gen2` laser.dfb (second process, aligned grating): lasing peak 1289 nm, period 203 nm,
  trench 60 nm.
- Not entered: threshold peak pump intensity 8 kW/cm2 (gen 1, p.9) and below 2 kW/cm2 (gen 2, p.9): registry gap,
  see below. PL peaks of samples 1 and 2 (1285 / 1405 nm and 1370 nm, p.4-5) and Table 1 compositions / strain:
  growth samples, not components (sample 3 composition in core_material). Grating period design range 190-210 nm
  (p.8): range over all devices, measured values entered instead. Ti/Au 5/40 nm grating metal: note only (no laser
  parameter for metal thickness).
- Fab: empty. First-person fabrication ("During the fabrication, we observed", p.8), but authors are at Ghent
  University-imec and imec, so the fabricating org is not unambiguous; NR growth sentence passive with no org.
  Judgment call: an alternative reading would put org_imec (all authors carry an imec affiliation); kept empty, like
  the merged shi2017 nano-ridge DFB rows. Acknowledgment of imec's Optical I/O industry-affiliation program is a
  program acknowledgment, not a facility.

## sia2020 (Optics Express, hybrid III-V/Si Vernier tunable laser, 1647-1690 nm)

- `cmp_lit_sia2020_shrec_laser` laser.tunable, platform other: threshold 296 mA, max output 31.03 mW (Sec. 4.1;
  abstract prints 31.1, note), 26.79 mW at 380 mA, slope 0.312 W/A, WPE 5.6 %, SMSR 46.01 dB best and > 34.41 dB
  over 1647-1690 nm, tuning 43 nm discrete and 2.5 nm fine (derived from printed ranges), linewidth 700 Hz (derived:
  half of the 1.4 kHz beat FWHM, Lorentzian), SOA facet angle 6.5 deg, SOA width 5 um, length 2200 um, AR coating
  < 1.5 % (author_estimate). ref_plane chip: emission collected directly by the detector, off-chip loss stated
  negligible (p.5).
- `cmp_lit_sia2020_vernier_rings` resonator.ring (rings inside a laser cavity): IL 0.48 dB, MTD 10.29 dB as
  extinction_db, FWHM 80 pm as linewidth_pm, all at 1625.17 nm (the nearest source-supported Vernier peak); FSRs
  5.96 / 5.70 nm computed (simulated); radii 17.3 / 18.3 um; tuning 85.3 pm/mW (derived from 11.718 mW/nm); TiN
  120 nm; SiO2 cladding 1.2 um.
- `cmp_lit_sia2020_si_strip_wg` waveguide_platform.straight: 0.52 dB/cm author_estimate ("estimated", method not
  stated), wavelength 1625.17 nm inferred.
- `cmp_lit_sia2020_loop_mmi` splitter.mmi: simulated 0.12 dB at 1670 nm and <= 0.18 dB over 1647-1690 nm as
  excess_loss_db (printed as insertion loss of the MMI); geometry 6 x 29.2 um, taper 1.5 um wide, 50 um long.
- `cmp_lit_sia2020_soa_si_butt` chip_chip_coupler.butt, platform soi: measured coupling loss 2.4 dB per_interface
  (SOA -> Si slab -> SSC), wavelength unstated (operating range entered, inferred); SSC tip 100 nm, SSC 200 um,
  slab 20 um.
- Not entered: Si strip / slab cross-sections 0.5 x 0.22 and 6 x 0.07 um (sentence carries a citation to the
  authors' earlier paper, ref. 37; kept in core_material text only); Vernier design coupling strength 0.305 (field vs
  power not stated); SOA gain ripple < 0.26 dB (registry gap); 10 dB laser-to-lensed-fiber loss (measurement setup);
  MMI output-taper gap 3.14 um (no parameter); Si slab slant 11 deg (facet_angle_deg not allowed for
  chip_chip_coupler; in notes); Fig. 1 comparison with refs. 2-15 (cited).
- Judgment calls: the Vernier pair is one resonator.ring row with per-ring conditions (chu2009 precedent) rather than
  two rows; MTD entered as extinction_db (contrast between the Vernier peak and adjacent peaks); hybrid laser platform
  `other` as the merged hybrid Vernier lasers.
- Fab / facility: empty. "fabricated via a CMOS process line utilizing the immersion lithography system" names no
  org; Nanyang Nanofabrication Centre appears only as an author affiliation (p.1), not as a facility statement.

## adar1994a (JLT 1994, phase coherence of silica waveguides)

- Six rows `cmp_lit_adar1994a_mzi_order_<m>` (m = 1.5, 3.5, 9.5, 27.5, 81.5, 243.5), wdm.cascaded_mzi, silica,
  test_structure true (unbalanced-MZI test-structure precedent, yang2015a). Each: null-wavelength S.D. over 15
  devices read off Fig. 3 (std, extracted_from_figure, +/- 0.05 nm; assignment of points to orders by the abscissa
  sqrt(L_MZ)/m computed from Table I), designed null wavelength (author_estimate), long-arm length, n_stages 1, core
  7 x 4 um (derived from um), 15 um base oxide, 6 um top cladding.
- m = 9.5 also: rejection 40 dB best (n = 5, measured), 20 dB worst rejection at a fixed centre wavelength
  (author_estimate: an inference the authors draw from the Fig. 1 spread), null spread about 4 nm full range over five
  adjacent devices (measured).
- Table I order "27.5" confirmed on the page render (the text layer reads "21.5").
- Not entered: phase coherence length L_coh about 27 m (p.3-4) and the fitted slope 0.97e-7 m^0.5: registry gap.
  Fig. 2 / Fig. 4 individual null wavelengths (per-device scatter, summarized by the Fig. 3 S.D. rows). Mask grid
  0.25 um (process detail).
- Fab: org_bell_labs, borderline. "The MZI's were made with our silica channel waveguides" (p.2) plus "the masks we
  use" (p.3), all four authors at AT&T Bell Laboratories (alias AT&T Bell Laboratories -> org_bell_labs exists).
  Own-process wording, the same class of statement as "our process fab".

## martinelli1994 (PTL 1994, 1.95 um strained InGaAs DFB laser)

- `cmp_lit_martinelli1994_dfb_1p95um` laser.dfb, inp: 1950 nm at 273 K (derived from 1.95 um), SMSR about 20 dB,
  threshold 40 mA and 1600 A/cm2 (derived from 1.6 kA/cm2) at 283 K, 0.09 mW at 140 mA, external quantum efficiency
  0.14 % (entered as differential_quantum_efficiency_pct; the paper prints "external quantum efficiency eta_ext",
  differential not stated, flagged in condition and notes), 130 pm/K and 4.3 pm/mA (derived), 0.11 nm current tuning
  over 25 mA, kappa 65 1/cm and grating-layer overlap 3.5 % (calculated, simulated), facet coatings 95 % / 5 %
  (author_estimate), period 301.3 nm, grating depth 50 nm, ridge 5 um, bar 500 um.
- Not entered: single-mode range 190-300 K (measured range, not a maximum operating temperature); linewidth < 0.3 nm
  (OSA resolution); 73 nm two-mode spacing at 180 K; F-P mode tuning 0.7 nm/K (modes of the same device below 150 K,
  no separate component; the 2 um F-P laser values are cited, ref. 7); calculated modal index 3.2360 (registry gap,
  effective_index not allowed for laser); -340 MHz/mA (same measurement as the pm/mA row; static current tuning is not
  an FM efficiency).
- Fab: empty. "We have fabricated" (p.1), but authors are at David Sarnoff Research Center and Sensors Unlimited (two
  orgs). Epitaxy by Epitaxial Products International (ref. 10 note, p.3): wafer supplier, note only.

## Missing fab / facility orgs (name as printed + locator)

- None required for entered fab values. For reference (fab left empty because of two-org authorship):
  "David Sarnoff Research Center" (martinelli1994 p.1 footnote; registry has `org_sarnoff` "Sarnoff Corp.", alias
  missing for the research-center name); "Sensors Unlimited, Inc." (martinelli1994 p.1 footnote; `org_sensors_unlimited`
  exists); "Epitaxial Products International, Ltd." (martinelli1994 p.3 ref. 10, epitaxy supplier, not in registry).

## Registry gaps (skipped value + locator + proposed definition)

1. `phase_coherence_length_m` (waveguide_platform): adar1994a L_coh about 27 m (p.3 Sec. III-B, p.4 Sec. IV);
   "length over which the mean-square random phase deviation of nominally identical waveguides reaches 2 rad^2
   (<dphi^2> = 2L/L_coh), from MZI null-wavelength statistics; method in condition".
2. `pump_threshold_intensity_kw_per_cm2` (laser): colucci2022 8 kW/cm2 (p.9) and < 2 kW/cm2 (p.9); "optical pump
   threshold as peak pump intensity (pulsed / CW, pump wavelength and spot in condition)". The merged shi2017 row
   enters a pump power in mW and keeps the kW/cm2 in notes.
3. `gain_ripple_db` (amplifier): sia2020 SOA gain ripple < 0.26 dB (p.5 Sec. 3.2, Fig. 4 inset); "peak-to-valley
   Fabry-Perot ripple of the amplified spontaneous emission / gain spectrum, positive dB".
4. `effective_index` for laser: martinelli1994 calculated modal index 3.2360 (p.1 Sec. II); widen the class list.

## Validation

`uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_565 --dry-run`: +14
components, +112 metrics, 0 errors (5 warnings, all on rows of other batches). Notes grepped for internal ids, rule
numbers, e-mail and postal addresses: none.
