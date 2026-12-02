# lit_372 batch report

Distilled 2026-12-02. Papers: lit:shao2019, lit:huang2018b, lit:wang2022e, lit:rong2006, lit:wang2020b. Totals: 15
components, 78 metric rows.
Validator: `merge_component_staging.py data/_staging/components/lit_372 --dry-run` -> +15 components, +78 metrics,
0 errors (the two WARN lines name rows of other batches: guo2024a, ni2025b).

Page-1 titles match the source rows for all five papers (no erratum, no other paper). shao2019, wang2022e and
wang2020b are arXiv v1 preprints of the listed works (shao2019 includes its supplement). None had merged or staged
rows. Figure values were read off the page renders / extracted raster figures (reading uncertainty in notes).

## lit:shao2019 (LN thin-film acoustic resonators for microwave-to-optical conversion, Optica 2019): 4 components, 24 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_shao2019_ao_mzi_arm_100um | phase_shifter.other | 13 |
| cmp_lit_shao2019_ao_racetrack_cavity | resonator.ring | 7 |
| cmp_lit_shao2019_ao_racetrack_modulator | phase_shifter.other | 2 |
| cmp_lit_shao2019_lensed_fiber_facet | fiber_chip_coupler.edge | 2 |

- Acousto-optic MZI arm: Vpi 4.6 / 5.8 V (3.33 / 2.24 GHz modes) and VpiL 0.046 / 0.058 V cm, all `derived` (Eq. 1
  model extraction from the own S21, D80a); simulated VpiL 0.045 V cm `author_estimate` (assumed typical acoustic Q
  2,000 and coupling 0.5); acoustic Q 3,600 (Fig. 3(c) label, `best`, "up to"); acoustic mode frequencies
  3330 / 2240 MHz (`derived`, GHz -> MHz); 0.95 um x 0.8 um film / 0.4 um etch, 70 deg sidewall, 100 um length.
- Racetrack: loaded Q 2.2e6 at 1574.9 nm TE; linewidth 95 MHz (`derived`, conflict note: 2.2e6 at 1574.9 nm is about
  87 MHz); power handling > 21.76 dBm (~150 mW estimated on-chip, no damage, `author_estimate`); geometry. Modulator
  row: effective Vpi 0.77 V (`derived`) and the 2.007 GHz acoustic mode (Table S2).
- Fiber facet: 10 dB fiber-to-fiber (`measured`) and < 5 dB per facet (`derived` bound).
- Not entered: g0 ~1.1 kHz (and simulated 1.6 kHz), C0 = 4e-8, photon-number conversion efficiency 0.0017 % at 1 mW
  (no parameter; see registry gaps); IDT microwave-to-acoustic coupling "up to 50%"; ~1 MHz conversion bandwidth
  (p.2, band-pass acoustic response); MZI fringe period 10 nm; f Q > 1e13 (product); 0 dB microwave-photonic link
  gain (system level) and projected 6.6 / 9 dB; 1.7 dB/facet (cited, ref. [40]); acoustic decay rate 1.28 MHz
  (Table S2, no Q printed); Table S1 (not legible in the text layer); 3.85 GHz Brillouin-like peak (speculative).
- Fab / facility: none. "To fabricate each device, three layers of electron beam lithography are used" (p.3) names
  no org; authors at Harvard, Caltech, UT Austin, CityU Hong Kong, HyperLight (D80b). arXiv v1 acknowledgment lists
  grants only. No missing org.
- Judgment calls: (1) acousto-optic modulators as `phase_shifter.other` with v_pi_v / vpi_l_v_cm (kittlaus2020a
  precedent; the modulation is acoustically mediated photoelastic + piezo-electro-optic, not a direct EO modulator,
  and shao2019 has no EO-atlas row) - the auditor may prefer to treat the cascaded piezo-EO part under rule 2.
  (2) The racetrack effective Vpi (a cavity-enhanced single-sideband response) put on a second `phase_shifter.other`
  row of the same physical racetrack (D396). (3) Platform `suspended_lnoi` for the MZI arm and racetrack (released
  acoustic resonator regions, "suspended optical racetrack cavity"); the facet row's platform left empty (D422: release
  state at the facet not stated). (4) Sidewall 70 deg `measured` ("fabricated devices feature", method not stated).
  (5) The 2.17 GHz mode named with g0 vs 2.007 GHz in Table S2 (noted, D417).

## lit:huang2018b (heterogeneous isolators and circulators with lasers on Si, OME 2018, invited): 2 components, 15 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_huang2018b_te_ring_isolator | nonreciprocal.isolator | 7 |
| cmp_lit_huang2018b_te_tm_rotator | polarization.psr | 8 |

- Text layer of pp.3-10 is column-interleaved (fragments); source.json says `garbled_text_layer: false`, but all
  values were read from the page renders (pp.3, 5-10). Coordinator may want to flag the extraction.
- Isolator (Sec. 4, own new result): 25 dB isolation at 1549.5 nm, 40 mA (`best`); > 20 dB over 1540-1580 nm with
  tuning (Fig. 6(d) points near 1540 / 1558 nm read about 19.5-20 dB, D417 note); 6.5 dB IL vs a Si-only reference
  waveguide (`per_component`, `reference_structure`, includes rotator, transitions and the 2 mm Si/Ce:YIG bus);
  nonreciprocal split about 0.40 nm max (Fig. 6(b), `extracted_from_figure`); Si 600 x 220 nm (Fig. 4(a) labels);
  bus 2 mm.
- Rotator: 0.8 dB at 1550 nm, < 2 dB over 1520-1580 nm (vs a TM-input Si/Ce:YIG reference); PER 25 dB near 1550 nm and
  20-30 dB over 1520-1580 nm; 100 um adiabatic coupler, 150 um taper (design_target); Si 220 nm, BOX 2 um (Fig. 3
  labels).
- Not entered: 20-dB isolation bandwidth 2.8 GHz (registry gap, below); FSR tuning (FSR not printed); reciprocal
  Joule shift up to ~2.4 nm at ~195 mA (nonlinear in current); electromagnet NRPS results (1 mm waveguide: 27 mA for
  180 deg, saturation 270 deg/mm, 13.5 mA / 3.6 mW per arm for 90 deg push-pull, 20 ohm; Fig. 4(b), p.7) - no NRPS
  parameter, and the paper does not say whether these data are new or from the authors' ref. [71] (JLT 2017, same
  electromagnet topic); Sec. 2-3 values (2.3 dB, 33 dB, 18 nm, 14.1 / 14.7 dB/mm, 3000 / 3274 / 4500 deg/cm,
  Fig. 2(b) NRPS map from ref. [58]) are cited (rule 3); Fig. 3(a) stage widths 450 / 1000 / 600 nm (labels of a
  mode-profile schematic, not tied to the fabricated rotator).
- Fab / facility: none. "is fabricated and characterized" (p.10, passive); all authors at UCSB (D80b). "Jonathan
  Peters for fabrication assistance" (p.10): person, no org printed (D84b not applied). Ce:YIG "provided" by
  T. Mizumoto and Y. Shoji (persons; org not printed) - note only. UCSB Nanofabrication Facility is not mentioned.
  No missing org.
- Judgment calls: (1) pure TE0 -> TM0 rotator as `polarization.psr` (D404). (2) Platform `soi` for the Ce:YIG-bonded
  parts (bi2011 / ghosh2012 precedent), Ce:YIG / SGGG in core_material. (3) Isolator IL scope `per_component`
  (reference waveguide) although it includes the rotator; stated in `includes`.

## lit:wang2022e (QFC and single-photon detection with LN nanophotonic chips, arXiv 2022): 2 components, 14 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_wang2022e_ppln_sfg_qfc_5p3mm | frequency_converter.sfg_dfg | 13 |
| cmp_lit_wang2022e_lensed_fiber_facet | fiber_chip_coupler.edge | 1 |

- QFC waveguide: internal CE ~73 % `author_estimate` (maximum of the sin^2 fit at ~310 mW, beyond the last measured
  point near 270 mW, D435); 72 % from the Table 1 loss budget (`author_estimate`, origin not stated); normalized
  efficiency 2837 %/(W cm2) `measured` (fit parameter, zaske2012 precedent) and 3552 simulated; phase-matching signal
  1531.1 nm at ~18 C; period 4.1 um; 5.3 mm; 800 nm film, 422 nm ridge, 378 nm slab (derived), 1.8 um top width, 60 deg
  sidewall, 2 um BOX (design).
- Facet: ~4 dB per facet (`measured`, "estimated ... by dual-edged coupling", Table 1 4.0 dB; separation from
  propagation loss not stated).
- Not entered: phase-matching FWHM 10.5 nm (registry gap); signal depletion 14.8 dB / 96.7 % at 246 mW (no
  parameter); on-chip NCR 900 cps, 2.3 log-log slope, SHG-SPDC share (no parameter; wang2026b precedent); g(2) 22 /
  0.14 / 0.23 (external SPDC source and converted photons); upconversion SPD system DE 8.7 % / NCR 300 cps at ~240 mW
  (system with bulk filters, etalon and a commercial Si SPAD: rule 13 / D411, no row); Table 1 setup losses (0.5 /
  1.6 dB, SPAD 50 %); simulated alternative geometries (Fig. 1(b)-(c)).
- Fab / facility: none. "we design and fabricate" (p.2) is first-person, but the authors sit at USTC units, the Jinan
  Institute of Quantum Technology (`org_jinan_institute_of_quantum_technology`, a separate registry org) and the Hefei
  National Laboratory; left empty following the wang2026b precedent (same affiliation set). Film from "NANOLN Inc."
  (note; registry alias of `org_jinan_jingzheng_electronics`). Facet polishing thanks to a person (staff thanks).
- Judgment calls: (1) fab empty vs `org_university_of_science_and_technology_of_china` (every author lists an
  affiliation line that prints "University of Science and Technology of China"; D154-style parent rule) - auditor to
  confirm. (2) No photodetector row for the upconversion SPD (bulk free-space filtering + purchased SPAD).
  (3) "As shown in Fig. 2(a)" for the tuning curve is Fig. 2(b) (locator uses 2(b)).

## lit:rong2006 (FWM wavelength conversion of 10 Gb/s data in Si waveguides, Opt. Express 2006): 5 components, 15 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_rong2006_pin_rib_wg_w1p5 | waveguide_platform.straight | 7 |
| cmp_lit_rong2006_fwm_l8cm | frequency_converter.other | 3 |
| cmp_lit_rong2006_fwm_l4p8cm | frequency_converter.other | 2 |
| cmp_lit_rong2006_fwm_l1p6cm | frequency_converter.other | 2 |
| cmp_lit_rong2006_lensed_fiber_facet | fiber_chip_coupler.edge | 1 |

- Waveguide: 0.4 +/- 0.1 dB/cm (Fabry-Perot, `direct` / `measured`, C band inferred); W 1.5 / H 1.55 / etch 0.7 um
  (derived), slab 0.85 um (derived), 400 um bends, mode area ~1.6 um2 (simulated).
- 8 cm converter: CE -11.5 dB -> 7.08 % (320 mW, Fig. 3) and -8.5 dB -> 14.13 % best (640 mW, -25 V); both `derived`
  (dB -> %, ding2022 precedent). 4.8 cm / 1.6 cm: flat-top CE about -18.5 / -27 dB from Fig. 5
  (`extracted_from_figure`, 1.41 / 0.20 %), 200 mW pump.
- Facet: 4 dB lensed-fiber coupling loss per facet (`measured`, C band inferred; AR state at the time not stated).
- Not entered: 3-dB conversion bandwidths 20 nm (4.8 cm) and 32 nm / "> 30 nm" (1.6 cm) - no frequency_converter
  bandwidth parameter (registry gap); "> 3 dB improvement" by bias; lambda4 product ~37 dB below the signal;
  10 Gb/s eye / waveform results (qualitative); carrier lifetime ~1 ns (cited, ref. [10]); doping ~1e20 cm-3 and
  6-8 um p-n separation (component notes / core_material). Pump intensity printed "40 W/cm2" (p.5) vs "40 MW/cm2"
  (abstract) - noted, not entered.
- Fab / facility: none. Passive fabrication sentence (p.3); all authors Intel Corporation. The acknowledgment thanks
  five named people "for assistance in device fabrication and sample preparation" without naming their org.
- Judgment calls: (1) D84b not applied because the thanked people's org is not printed (alternative: `org_intel`,
  borderline, as xie2024 / bhasker2026 where the org was named) - auditor to decide. (2) One row per length (rule 9,
  ding2022 / ayan2023 precedent); the 8 cm Fig. 3 point has no bias stated. (3) Figure-read CE on the 4.8 / 1.6 cm
  rows so that those rows carry a performance metric (the printed values for them are only bandwidths).

## lit:wang2020b (on-chip tunable Er3+:LNOI microdisk laser, Opt. Lett. 2020): 2 components, 10 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_wang2020b_er_ln_microdisk_d200 | resonator.disk | 4 |
| cmp_lit_wang2020b_er_ln_microdisk_laser | laser.other | 6 |

- Disk: Q 1.02e6 at 1553.16 nm (`q_loaded`, unqualified Q, Lorentzian fit), radius 100 um (derived), 10 deg wedge
  (`measured`, SEM), ~2 um silica (design).
- Laser: threshold ~0.25 mW absorbed 976 nm pump (`derived`, uW -> mW; own linear fit); tuning -17.03 pm/mW (< 13 mW)
  and +10.58 pm/mW (> 13 mW) per mW of pump power (`measured`, linear fits); lasing ~1560 nm (multimode, 0.92 mW) and
  ~1551 nm (quasi-single-frequency); radius 100 um.
- Not entered: disk thickness (600 nm film thinned by a secondary CMP, final value not printed); undoped-disk Q
  (cited, ref. [21]); GHz/mW equivalents (printed conversions); fluorescence lines (Fig. 3); LN material constants in
  the introduction (cited).
- Fab / facility: none (passive process description; authors at SIOM, ECNU, UCAS, ShanghaiTech, UVic and others).
  Wafer / film suppliers as notes: "Shanghai Daheng Optics and Fine Mechanics Co., Ltd" (Er:LN wafer) and "Jinan
  NANOLN Co., Ltd" (ion slicing) (p.2, D428). No missing fab / facility org.
- Judgment calls: (1) pump-power tuning slopes in `tuning_efficiency_pm_per_mw` with the optical pump as actuator in
  condition (definition names heater power or device electrical input; an optical actuator is a stretch - auditor
  may prefer a registry note). (2) The 1551 nm spectrum has conflicting printed pump powers (23.1 mW text, 82.3 mW
  Fig. 5(a) caption; D417 note). (3) Platform `suspended_lnoi` (disk on SiO2 pedestal, luo2017 precedent).

## Registry gaps (skipped value + locator + proposed definition)

1. `frequency_converter` phase-matching / conversion bandwidth in nm: rong2006 3-dB conversion bandwidth 20 nm
   (4.8 cm) and 32 nm (1.6 cm), p.6; wang2022e phase-matching FWHM 10.5 nm, p.3 Fig. 2(b) (zaske2012 reported the
   same gap). Proposal: allow `bw_3db_nm` and `bw_fwhm_nm` for frequency_converter ("full width of the conversion
   efficiency vs signal (or pump) wavelength / detuning at -3 dB / half maximum; which wave is swept in condition").
2. Isolation bandwidth in frequency: huang2018b 20-dB isolation bandwidth 2.8 GHz, p.8-9 Fig. 6(a). Proposal:
   `isolation_bw_ghz` (nonreciprocal; full width over which isolation exceeds the stated level, level in condition).
3. Optomechanical / acousto-optic single-photon coupling rate: shao2019 g0 / 2pi ~1.1 kHz (p.6, Table S2).
   Proposal: `g0_khz` (resonator, phase_shifter; vacuum coupling rate g0 / 2pi, mode pair and method in condition).
4. Photon-number conversion efficiency of a transducer / QFC device: shao2019 0.0017 % at 1 mW (p.7, Eq. 3), and the
   wang2026b audit precedent. Proposal: `photon_conversion_efficiency_pct` (frequency_converter, phase_shifter;
   output photons per input photon, input / output domains and pump in condition).
5. Nonreciprocal phase shift: huang2018b saturation 270 deg/mm and 27 mA for 180 deg in a 1 mm Si/Ce:YIG waveguide
   (p.7 Fig. 4(b)). Proposal: `nrps_deg_per_mm` (nonreciprocal; forward-backward phase difference per length, field
   source / current in condition). Low priority (one value here).

## Missing fab / facility orgs

None (no paper names a fabricating org or shared facility).
