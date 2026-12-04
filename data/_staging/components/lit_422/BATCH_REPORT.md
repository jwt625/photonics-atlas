# Batch lit_422: distill report

Date: 2026-12-04. Papers: lit:zaman2008, lit:ledezma2023, lit:ronn2020, lit:feuchter1994, lit:yin2021.
Totals: 22 components, 94 metric rows, 0 attribute rows (no modulator with its own device-level result).
Validation: `merge_component_staging.py data/_staging/components/lit_422 --dry-run` -> +22 components, +94 metrics,
errors 0 (3 pre-existing duplicate warnings in other batches). Page-1 titles checked against the source rows: all five
match (yin2021 and ledezma2023 are arXiv copies of the journal works; the ledezma2023 arXiv title reads "Octave-spanning
tunable parametric oscillation in nanophotonics").

## lit:zaman2008 (invited review, JLT 2008) - 3 components / 10 metrics

- `cmp_lit_zaman2008_fe_inp_highmesa_faraday_wg` (waveguide_platform.straight, inp): prop loss 4.34 dB/cm (p.9,
  FP fringes, measured, wavelength 1540 nm inferred from the figure-of-merit sentence); geometry width 1400 nm
  (derived from 1.4 um design), core 500 nm (derived), InP upper / lower cladding 1.0 um.
- `cmp_lit_zaman2008_mmi_isolator_design` (nonreciprocal.isolator, row_kind design): isolation 18 dB max (simulated,
  p.10), IL ~1.2 dB at 1.54 um read off simulated Fig. 15.
- `cmp_lit_zaman2008_ysplitter_isolator_design` (nonreciprocal.isolator, design): isolation 40 dB (simulated),
  isolation_bw_nm ~20 nm at >= 30 dB, IL ~1.5 dB at 1.54 um (Fig. 15 read).
- Not entered: Sections II-IV and Table I values (other groups' isolators: 23 dB / 3 dB, 30 dB / 236 um, 14.7 dB/mm;
  material Verdet / absorption / FOM; cited work); Fig. 8 Fe:InGaAsP Verdet data (cited to the authors' ref. [25]);
  modal Verdet coefficient 100 deg/cm/T at 1540 nm and FOM 23 deg/dB (no parameter, registry gap below); Fig. 9
  birefringence and the 50 nm -> 40 nm zero-birefringence sensitivity (simulated, no parameter for this class);
  HWP designs (Fig. 12: curves only, no component metric); MMI 3.4 x 51 um and Y-splitter 1 mm taper 0.5-3.0 um
  (geometry only, kept in core_material); simulated HWP / Faraday rotator interface reflection < -60 dB (no parameter
  for nonreciprocal); Fig. 11 FOM vs detuning (model).
- Fab / facility: none stated ("were fabricated and tested", passive, p.8). No missing orgs.

## lit:ledezma2023 (Science Advances 2023, arXiv v3) - 5 components / 21 metrics

- `cmp_lit_ledezma2023_opo_fig2` (frequency_converter.other, lnoi_rib): threshold ~32 mW on-chip peak (fit, measured);
  pump-to-signal efficiency ~9 % (measured), signal + idler ~15 % (author_estimate: idler estimated from the
  output-coupler response); pump depletion ~75 % (power_conversion_efficiency_pct, definition in condition);
  signal output ~13 mW (Fig. 2(b) read); FSR ~10 GHz (design, author_estimate); geometry width 2500 nm (derived),
  film 700 nm, etch 250 nm, poled length 5000 um (derived).
- `cmp_lit_ledezma2023_opo1` (frequency_converter.other): tuning range > 750 nm (1.76-2.51 um, 30 nm pump tuning);
  same FSR and geometry rows.
- `cmp_lit_ledezma2023_adiabatic_coupler` (wdm.other, nehra2022 dichroic-coupler precedent): pump-path IL 0.32 dB
  derived from the printed loss factor 0.929 (straight vs OPO comparison), 0.22 dB simulated (0.95).
- `cmp_lit_ledezma2023_lensed_fiber_facet` (fiber_chip_coupler.edge): ~10 dB per facet at the ~1 um pump (measured,
  printed directly).
- `cmp_lit_ledezma2023_test_ring` (resonator.ring, test chips): Q ~6e5 (q_loaded, unqualified), loss < 0.3 dB/cm
  (author_estimate, ng / Q convention not stated); wavelength not stated -> band unspecified; platform empty.
- Not entered: chip-level 1.53-3.25 um coverage (five OPOs together, not one device); output "tens of milliwatts"
  (vague, signal + idler); escape-efficiency ratio ~9 % at 1950 nm (no parameter); tuning magnification ~12; poling
  periods 5.55-5.7 um (not tied to Fig. 2 device or OPO1); simulated coupler coupling factors > 80 % (> 1.8 um) and
  < 10 % (pump) (no coupling-factor parameter for wdm; registry gap below); Fig. 3 / Fig. 5 per-OPO ranges and powers
  (not readable per device with confidence); Fig. 4 spectral regimes (qualitative); Extended Data Fig. 1(c)-(d)
  alternative geometry (simulated curves only).
- Fab org_caltech ("We fabricate our devices", p.6; authors Caltech + JPL), facility org_kavli_nanoscience_institute
  (p.7 "nanofabrication was performed at the Kavli Nanoscience Institute (KNI) at Caltech"); same convention as the
  merged ledezma2022 / nehra2022 / guo2023 rows. Wafer NANOLN (note).

## lit:ronn2020 (Optics Express 2020) - 10 components / 47 metrics

- 8 amplifier rows `cmp_lit_ronn2020_edwa_l{1..4}_{1p2mm,1p6mm}` (amplifier.rare_earth, sin): per row signal
  enhancement max (Table 2, measured, +/- 0.15 dB), net modal gain per cm (Table 2, derived, uncertainty in notes; for
  several rows the printed uncertainty exceeds the value), unpumped channel loss alpha_tot (insertion_loss_db
  device_total, author_estimate: assumed average taper confinement 0.095), length (derived from mm).
- `cmp_lit_ronn2020_er_sin_strip_cutback` (waveguide_platform.straight, test structure): unpumped total loss per
  layer read off Fig. 2(b) (9.4 / 19.9 / 25.5 / 32.3 dB/cm, +/- 0.5); alpha_0 = 1.912 dB/cm (author_estimate:
  intercept extrapolated to zero Er, below the data range); confinement factor 31.7 % (author_estimate, origin not
  stated); width 400 nm, Si3N4 600 nm, SiO2 1.4 um (design_target).
- `cmp_lit_ronn2020_grating_coupler` (fiber_chip_coupler.grating): 10 dB at 1480 nm, 14 dB at 1533 nm per coupler and
  ~50 nm 3-dB bandwidth (author_estimate, origin not stated; printed as -10 / -14 dB coupling efficiency); grating
  15 x 100 um, 600 nm (design_target).
- Not entered: absorption cross-section 5.698e-21 cm2 (material); Table 1 film compositions / thicknesses (kept in
  core_material); transition taper 500 um and its confinement 0.06-0.13 (geometry only / no row); "saturation-like
  behaviour after ~5-10 mW" (qualitative); 2.1 / 3.1 mm channels (no gain value; cutback points only in Fig. 2(a)).
- Fab empty (passive description; authors at Aalto, C2N, Southampton, STMicroelectronics; "fully industrial 300 mm
  silicon nitride photonic platform" without a named foundry, process_name left empty). Facility
  org_micronova_nanofabrication_centre ("thank Micronova Nanofabrication Centre for providing the facilities", p.7;
  ronn2019 precedent).

## lit:feuchter1994 (IEEE PTL 1994) - 1 component / 4 metrics

- `cmp_lit_feuchter1994_sion_bent_wg_45mm` (waveguide_platform.other, sion): fiber-to-fiber insertion loss 3.39 dB
  (Fabry-Perot technique, mean over fringes, measured) and 3.5 dB (control transmission measurement), 1550 nm;
  length 45000 um and bend radius 7000 um (derived from mm).
- Not entered: 0.02 dB spread (std of single-fringe values) and 0.1 dB repeatability (measurement-method precision,
  in notes); 15.2 % mirror reflectivity (setup); Fig. 2 calculated contrast curves (method model); core 6 x 9 um
  (which is width not stated; in core_material).
- Fab empty: "fabricated by plasma enhanced chemical vapor deposition" with a citation, no org named in this paper.
  Authors' affiliation printed as Mikroelektronik Centret, Technical University of Denmark (p.1 footnote): not in the
  registry, but not a fab / facility role here (no statement), so no request.

## lit:yin2021 (Optics Letters 2021, arXiv v1) - 3 components / 12 metrics

- `cmp_lit_yin2021_er_ln_ring_d400um` (resonator.ring): Q 1.54e5 at 1542 nm (q_loaded, unqualified), FSR 0.805 nm,
  radius 200 um (derived from 400 um diameter).
- `cmp_lit_yin2021_er_ln_racetrack` (resonator.ring) and `cmp_lit_yin2021_er_ln_racetrack_laser` (laser.other): same
  physical racetrack, one row per class with cross-notes. Passive: Q 1.3e5 at 1551.82 nm, FSR 0.46 nm, bend radius 200
  um. Laser: threshold < 3.5 mW, output ~3.35e-5 mW (Fig. 4(b) read), EO tuning 0.33 pm/V, tuning range 0.2 nm over
  -300..+300 V, lasing mode spacing ~0.47 nm, main emission ~1530 nm.
- Not entered: ~130 lasing peaks (count of lasing modes, no fitting parameter); 42 % of FSR (ratio); electrode gap
  ~50 um (no laser / resonator electrode-gap parameter; notes); r33 30.9 pm/V (cited material value).
- Platform empty (PLACE etch profile not stated); process_name "PLACE (photolithography assisted chemo-mechanical
  etching)" as in the merged liang2022a rows. Fab empty (passive; authors at SIOM / UCAS / ECNU and others). Wafer
  NANOLN (note).

## Judgment calls for the auditor

1. ledezma2023: separate rows for the Fig. 2 OPO (threshold / efficiency / power) and OPO1 (tuning range), because
   the paper does not say which OPO Fig. 2 shows; both rows carry the shared cavity FSR and geometry. Alternative:
   D159-style drop of one set, or a single row.
2. ledezma2023: pump depletion ~75 % entered as power_conversion_efficiency_pct with its definition in condition
   (dean2025 depletion-efficiency precedent); the idler-including 15 % as author_estimate.
3. ronn2020: one waveguide row for the four-layer cutback series (the paper regresses the four layers jointly) with the
   layer in condition, but one amplifier row per layer and length (eight rows). alpha_tot entered as insertion_loss_db
   device_total author_estimate; confinement factor 31.7 % author_estimate (origin not stated; could be simulated).
4. ronn2020: Fig. 2(b) per-layer losses entered as extracted_from_figure (only plotted); signal enhancement entered as
   signal_enhancement_db (the 2019 sibling paper's rows predate that parameter and left it out).
5. yin2021 threshold: text and Fig. 4 caption say about 3 mW, Fig. 4(b) label ~3.5 mW, abstract / summary "below /
   lower than 3.5 mW": entered 3.5 with qualifier lt (repeated, consistent with all statements).
6. zaman2008: invited review that "presents a summary of our own work"; Section V-A loss and the Section V-D
   simulations carry no citation and are entered, but the high-mesa design form is attributed to the authors' ref.
   [31] (PTL 2006) and the Faraday rotator work may come from their ref. [25] (APL 2007); neither is in the corpus. If
   the auditor applies the own-earlier-work rule to whole Section V (heck2010 precedent), all three zaman2008 rows go.
7. feuchter1994: class waveguide_platform.other (whole bent sample, insertion loss only) and platform sion
   ("silica/silica-oxynitride" with an index-matched oxynitride core); fiber_to_fiber scope for the loss excluding
   the fiber-end mirrors.
8. zaman2008 loss wavelength 1540 nm inferred from the FOM sentence; design isolator isolation peak wavelength 1540 nm
   read from the Fig. 15 axis (wavelength_inferred true).

## Registry gaps

- Verdet coefficient of a waveguide Faraday rotator: zaman2008 100 deg/cm/T at 1540 nm (p.9, Fig. 10). Proposed
  `verdet_deg_per_cm_t` (unit deg/cm/T; nonreciprocal, waveguide_platform): modal Faraday rotation per length per
  applied field, field and fit method in condition.
- Faraday-rotator figure of merit: zaman2008 23 deg/dB at 1540 nm, 1 T (p.9). Proposed `faraday_fom_deg_per_db`
  (rotation per dB of loss); low priority (derived from two values).
- Wavelength-selective coupler coupling factor: ledezma2023 simulated > 80 % for > 1.8 um, < 10 % at ~1 um (p.6,
  Extended Data Fig. 1(a)). `split_ratio_pct` is splitter-only; proposal: allow `split_ratio_pct` for wdm (port in
  condition).
- OPO escape-efficiency ratio (output-coupler transmission over total round-trip loss): ledezma2023 ~9 % at 1950 nm
  (p.4-5). Proposed `escape_efficiency_pct` (frequency_converter); single value, defer.

## Missing orgs

None needed: org_caltech, org_kavli_nanoscience_institute and org_micronova_nanofabrication_centre exist. Mikroelektronik
Centret (DTU), printed as the feuchter1994 authors' affiliation (p.1), has no fab / facility role in the paper.
