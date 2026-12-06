# lit_458 batch report

Distiller run 2026-12-05. Papers: lit:li2013g, lit:mahmudlu2023, lit:tanaka2012a, lit:alloatti2016, lit:gu2007.
Totals: 8 components, 54 metric rows, 0 attribute rows (no modulator rows). Validation:
`merge_component_staging.py data/_staging/components/lit_458 --dry-run` -> +8 components, +54 metrics, errors 0.

Page-1 titles checked against the source rows: all five match (none is an erratum or another paper).

## lit:li2013g (Unified approach to mode splitting and scattering loss in high-Q WGM microresonators)

- Components 0 / metrics 0.
- Theory paper. The only measurement (Fig. 2, p.4) is the transmission of a 20 um radius Si microdisk (220 nm SOI,
  pulley-coupled 680 nm access waveguide); no performance value is printed in text or caption, and the fabrication
  sentence cites the authors' earlier paper (ref. [21], Opt. Express 17, 2247, 2009), so the device and possibly the
  data are from that work. Not entered: figure readings of the Fig. 2(a)-(e) dip depths and doublets (rule 3 / D259 /
  D408 risk; geometry alone would not make a row, skill rule 9).
- Simulations (2 um and 10 um radius microdisks with hypothetical 10 nm scatterers at doubled index, Figs. 4-8; coupling
  Q 600,000 as a simulation input) are model validations, not component designs: not entered.
- Fab / facility: none stated (DARPA MTO grant only).
- Auditor question 1: confirm that no row is wanted for the Fig. 2 microdisk (alternative: resonator.disk row with
  extracted_from_figure extinction readings, e.g. resonance I about 14 dB, reading +/- 1 dB).

## lit:mahmudlu2023 (Fully on-chip photonic turnkey quantum source)

- Components 2 / metrics 7.
  - `cmp_lit_mahmudlu2023_hybrid_vernier_laser` (laser.tunable, platform other; precedent boller2019 / fan2016):
    SMSR > 55 dB, lasing 1550 nm (193.4 THz), R1 FSR about 107 GHz (author_estimate, design-correspondence statement),
    RSOA HR coating 90 % (derived from R = 0.90, wavelength inferred 1550 nm).
  - `cmp_lit_mahmudlu2023_ring_r3` (resonator.ring: ring inside the laser cavity and SFWM source, D400): linewidth
    5.1 GHz (5100 MHz derived), FSR 198.9 GHz measured, designed power coupling 0.03 (3 %, author_estimate).
- Not entered:
  - R2 FSR: Fig. 1 caption prints about 167 GHz, Methods 169 GHz (source conflict, no figure settles it; component notes).
  - Detected excitation power 3.9 mW (reference plane not stated; used as condition text only).
  - Vernier ASE suppression over 15.3 THz (design statement), TriPleX < 0.1 dB/cm and 100 um bends (sentence carries
    a citation to the platform paper).
  - Photon-pair metrics: CAR about 80 (at least about 40 for all four pairs), detected pair rate about 620 Hz,
    calculated on-chip pair rate about 8200 Hz, about 1 THz pair bandwidth, coherence time about 150 ps, Bell
    visibilities 0.975 / 0.976 / 0.968, fidelities 0.988 / 0.981 / 0.806 (0.857 with noise model), CHSH S up to 2.793.
    Registry gap (deferred class of photon-pair metrics, D250): proposed `car` (unitless, resonator / frequency
    converter, pump power and resonance pair in condition) and `pair_rate_hz` (detected vs generated in condition);
    locators p.4 Fig. 2(c)-(d), p.5, p.12-13.
  - RSOA length 700 um (purchased gain chip geometry, kept in core_material).
- Fab: RSOA "fabricated by Fraunhofer HHI" (p.9) -> `org_fraunhofer_heinrich_hertz_institute` on the laser row; chip
  "fabricated, and assembled by Lionix Intl." (author contributions, p.7) -> `org_lionix_international` on both rows.
- Missing alias: "Lionix Intl." (p.7 author contributions; also affiliation 6 on p.1) -> `org_lionix_international`
  (registry has "LioniX International B.V." variants only).
- Judgment calls: SMSR kept as `> 55` (caption + abstract) against the figure label "~ 55 dB"; R3 FSR basis measured
  (198.9 GHz used to set the EOM frequency, more precise than the design 199 GHz); R1 FSR on the laser row as an
  intracavity-filter FSR (no separate R1 row, the paper gives R1 no other value).

## lit:tanaka2012a (Ultra-small, self-holding optical gate switch using Ge2Sb2Te5 with a multi-mode Si waveguide)

- Components 2 / metrics 17.
  - `cmp_lit_tanaka2012a_gst_mmi_gate` (phase_shifter.phase_change, amplitude-only, D155; precedent chen2022c 1x1
    switch): ER 12.6 dB mean over 1525-1625 nm; ER 9.3 / 9.2 / 5.9 dB at 1550 nm over cycle windows 900-1100,
    1800-2000, 3000-3200; ON 8.4 dB and OFF 21.0 dB mean losses (scope de_embedded, author_estimate: subtract an 8.2 dB
    coupling loss of unstated origin); endurance 2000 cycles; rise 0.13 us / fall 0.4 us (derived from ns); simulated
    ER 10.69 dB and IL 1.23 dB; geometry (MMI length 15.3 um, width 2250 nm derived, Si 210 nm, under / over cladding
    2.95 / 1.56 um derived).
  - `cmp_lit_tanaka2012a_ssc` (fiber_chip_coupler.edge): coupling loss 8.2 dB, scope unspecified, author_estimate.
- Not entered: initial-state loss 15.3 dB (as-fabricated state, notes); GST complex indices by ellipsometry
  (refractive_index not allowed for phase_shifter; registry gap: allow `refractive_index` for phase_shifter.phase_change,
  value 4.39 + 0.16i / 7.25 + 1.55i at 1550 nm, p.3; only the real part would fit the parameter); simulated reflections
  -24.7 / -21.5 / -22.0 dB (back_reflection_db not allowed for phase_shifter); simulated MMI loss variation < 0.02 dB
  1450-1650 nm (no parameter for this class); GST disk diameter 1.06 um and film thicknesses 35 / 37 nm (SEM; no
  phase-shifter parameter, in core_material); optical write pulses (40 ns / 160 mW, 400 ns / 50 mW; optical write energy
  excluded from switching_energy_pj); switching energies 0.79 / 8.6 nJ (authors' earlier device, ref. [18], cited).
- Fab / facility: none (passive wording, authors at Keio University and AIST; acknowledgment lists funding only).
- Judgment calls: endurance counted as printed ("2,000 irradiation cycles", conclusion "two thousand switching
  cycles"); rise / fall rows carry no wavelength (dynamic test probe wavelength not printed); the SSC row is entered
  although the 8.2 dB may be a two-facet total (scope unspecified).

## lit:alloatti2016 (Resonance-enhanced waveguide-coupled silicon-germanium detector)

- Components 3 / metrics 16.
  - `cmp_lit_alloatti2016_sige_ring_pd` (photodetector.ge_waveguide; precedent de2020 SiGe ring PD in the same node):
    responsivity 0.55 A/W at 1176.9 nm, 0 V, on-chip (GC loss subtracted; +/- 0.1 in notes); QE 58 % (derived,
    authors' conversion); dark current < 0.02 nA and < 0.116 mA/cm2 over -5 to 0 V (bias_v -5); 3-dB bandwidth 5 GHz
    (100 uA) and about 2 GHz (10 uA) at -4 V; open eyes 12.5 Gb/s at -4 V and 5 Gb/s at -1 V; radius 5 um; SiGe width
    0.5 um (derived).
  - `cmp_lit_alloatti2016_sige_ring_resonator` (resonator.ring, same physical ring, D396): loaded Q 8530, FWHM
    0.138 nm, FSR 13.75 nm, resonance dip about 15 dB, radius 5 um.
  - `cmp_lit_alloatti2016_broadband_gc` (fiber_chip_coupler.grating): >= 10 dB per coupler over 1170-1560 nm,
    author_estimate (origin not stated).
- Not entered: 1.2 dB optimized GCs and 5 dB/cm waveguides (earlier work, cited); 0 V bandwidth (no value printed,
  30 % normalization uncertainty); higher-order-mode peak suppressed by about 19 dB (no parameter, notes); projected
  sensitivity -22.6 dBm (calculation with a cited receiver).
- Fab: `org_globalfoundries` (borderline, same as de2020): abstract "fabricated in a 45 nm ... SOI foundry process",
  conclusion "realized in the 45 nm 12SOI CMOS node", introduction names "the GlobalFoundries (formerly IBM) 45 nm 12SOI
  node"; process_name "45 nm 12SOI CMOS node (zero-change)". Taped out March 2015, manufacturing completed by
  September 2015 (p.3), i.e. across the IBM Microelectronics to GlobalFoundries transfer; printed name kept.
- Post-processing: "chip substrate transfer" performed by a thanked non-author (p.7), org not printed: not entered.
- Auditor question 2: keep `org_globalfoundries` (printed name) or empty fab (12SOI named without a fabrication
  sentence naming the foundry)?

## lit:gu2007 (Thermooptically tuned photonic crystal waveguide SOI Mach-Zehnder interferometers)

- Components 1 / metrics 14.
  - `cmp_lit_gu2007_pcw_to_mzi` (phase_shifter.thermo_optic; precedent yan2017 PhC MZI heater rows): switching power
    78 mW as p_pi_mw (Fig. 5 maximum at 0 mW to minimum near 78 mW; precedent chu2005 / espinola2003 "switching
    power"), ER 7.96 dB derived from the 84 % modulation depth, rise 19.6 us / fall 11.4 us (10-90 %, 3 kHz), simulated
    temperature rise time < 20 us, heater resistance about 20 ohm, geometry (PCW 80 um, heater 120 x 8 um x 250 nm,
    heater offset 5.2 um, hole diameter 212 nm, Si 260 nm derived, BOX 2 um).
- Not entered: simulated 9 C rise for 70 mW and the 460 um conventional-MZI length (calculations, notes); lattice
  constant 400 nm (period_nm not allowed for phase_shifter; in core_material); insertion loss (not reported); ~100 us
  switching time of the earlier top-heater device (ref. [10], cited).
- Fab: empty (passive "defined by electron-beam lithography and reactive ion etching", authors at UT Austin and Omega
  Optics). Facility: the funding note says the Microelectronics Research Center (MRC) at The University of Texas at
  Austin operates with NSF NNIN support (p.1); it does not say the device was made there, so not entered. If the
  coordinator reads it as a facility statement, the org is missing from the registry: "Microelectronics Research Center
  (MRC) at The University of Texas at Austin" (p.1 footnote; facility role).
- Judgment calls (auditor question 3): ER derived from the modulation depth (the paper does not define modulation
  depth; formula as in the modulator rules); p_pi_mw from "switching power" although the paper never says pi.
- Registry gap: `period_nm` (and `hole_diameter_nm` is allowed) for phase_shifter to hold PhC lattice constants of
  slow-light phase shifters (value 400 nm, design, p.2).

## Registry gaps (summary)

| value | locator | proposal |
|---|---|---|
| CAR about 80; pair rates 620 Hz detected / 8200 Hz calculated | mahmudlu2023 p.4 Fig. 2(c)-(d), p.5 | `car` (1) and `pair_rate_hz` (Hz) for resonator / frequency_converter, pump power and pair in condition |
| GST n + ik 4.39 + 0.16i / 7.25 + 1.55i at 1550 nm (ellipsometry) | tanaka2012a p.3 | allow `refractive_index` (and an `extinction_coefficient` k) for phase_shifter |
| simulated reflection -24.7 / -21.5 / -22.0 dB | tanaka2012a p.6 | allow `back_reflection_db` for phase_shifter |
| PhC lattice constant 400 nm | gu2007 p.2 | allow `period_nm` for phase_shifter |

## Missing orgs / aliases

- "Lionix Intl." (mahmudlu2023 p.7 author contributions, p.1 affiliation) -> alias of `org_lionix_international`
  (fab role).
- "Microelectronics Research Center (MRC) at The University of Texas at Austin" (gu2007 p.1 funding footnote) -> only
  if the coordinator treats the funding sentence as a facility statement (facility role); not entered.
