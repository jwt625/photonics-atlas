# Batch lit_452 report (2026-12-05)

Papers: lit:zhang2025h, lit:shoji2012, lit:morito2005. Page-1 titles match the source rows for shoji2012 and
morito2005. zhang2025h: the cached file is arXiv 2406.19368 v3 (2024-09-06), titled "Integrated Triply Resonant
Electro-Optic Frequency Comb in Lithium Tantalate", the preprint of the listed Nature paper ("Ultrabroadband integrated
electro-optic frequency comb in lithium tantalate"); distilled from the preprint as instructed. Every zhang2025h
component note says so.
Validation: `merge_component_staging.py data/_staging/components/lit_452 --dry-run` -> +17 components, +74 metrics,
+0 attributes, 0 errors (the 3 warnings are for other papers already in data/components). No
component_attributes.csv (no modulator rows).

| paper | components | metric rows |
|---|---|---|
| zhang2025h | 11 | 39 |
| shoji2012 | 5 | 18 |
| morito2005 | 1 | 17 |

## lit:zhang2025h (arXiv preprint; triply resonant LiTaO3 EO comb)

Components:
- `laser.comb` x3: resonant-electrode comb C4_R202 (span > 450 nm at 37 dBm, > 2000 lines, 29.6 GHz spacing, < 7 W
  gross on-chip power, <= 1 cm2 footprint, 35 fs analytic pulse width as author_estimate); under-coupled
  resonant-electrode comb C2_R104 (80 nm at 13 dBm); non-resonant-electrode comparison C11_R102 (100 nm at 37 dBm).
- `resonator.ring` x7: the three comb racetracks (kappa_0 / kappa_ex from Supp. Fig. S15, FSR about 29.6 GHz; stack
  geometry on C4_R202), the Fig. 3(d) racetrack (Q_i 7.8e6), and three width rows 2.0 / 2.1 / 2.2 um with measured
  D2/2pi 16.4 / 5.7 / -2.9 kHz (Supp. Fig. S14) and their geometry.
- `chip_chip_coupler.butt` x1: DFB laser diode butt-coupled to the LTOI chip, 3 dB per interface (author_estimate,
  origin not stated).

Fab / facility: fab org_epfl + org_center_of_micronanotechnology + org_epfl_institute_of_physics_cleanroom ("The
samples were fabricated in the EPFL CMi and the IPHYS cleanroom", p.6 Acknowledgments; "C.W. and J.Z. fabricated the
devices", p.6 Author contributions); facility CMi + IPHYS cleanroom (named place of fabrication, same as lin2025).
LTOI wafers by Shanghai Novel Si Integration Technology and SIMIT-CAS: wafer supplier, notes only. Butt coupler fab
empty (assembly with no named maker; DFB vendor not named). process_name left empty (DUV stepper ASML PAS 5500/350C,
DLC hard mask, IBE are described in core_material; no named process).

Not entered and why:
- No modulator row: no Vpi / VpiL, EO bandwidth, extinction or data result for any device; the EO quantities are
  coupling rates (below).
- Registry gaps (no parameter), proposed names:
  - single-photon EO coupling rate g0/2pi = 2.2 kHz (p.4, p.6; fits 2.22 +/- 0.04 and 2.19 +/- 0.18 kHz, simulation
    2.20 kHz, p.25 Supp. II-C) -> `eo_coupling_rate_g0_khz` (laser.comb, modulator.cavity: vacuum three-wave EO
    coupling rate g0/2pi, method in condition).
  - effective EO coupling rate g/2pi = 7.5 GHz at 37 dBm (p.15-16 Supp. I-F/G) and kappa/g about 0.013 (p.14) ->
    `eo_coupling_rate_ghz` (pump-enhanced g = g0 sqrt(n_m), pump power in condition).
  - intrinsic microwave resonator Q 12.8 measured (p.22-23; Fig. 3(e) label 1.3 x 10^1) vs 36.7 simulated, standard
    CPW 16.5 simulated (p.23 Table I) -> `microwave_q_intrinsic` (laser.comb, modulator: intrinsic Q of an on-chip
    microwave / RF resonator driving an EO device).
  - resonant return loss > 40 dB (Fig. 3(e)) -> `rf_return_loss_db`.
  - comb existence range > 28 GHz (> 90 % of the FSR) vs laser detuning (p.6, Fig. 4(e)) -> `comb_existence_range_ghz`
    (detuning span over which the comb is sustained, criterion in condition).
  - comb envelope slope about 0.3 dB/THz (resonant) and 1.2 dB/THz (non-resonant) (p.6, Fig. 3 caption) ->
    `comb_slope_db_per_thz` (lit precedents hu2022 / zhang2019b also left slopes out).
  - > 10 dB frequency-noise reduction of the DFB by self-injection locking (p.27, Supp. Fig. S16) -> no reduction
    parameter; the PSD curves were not read off the log plot.
- Simulated microwave effective index 3.05 / 2.228 (Supp. Table I, p.23): n_rf is a modulator-only parameter.
- 8 THz span at -20 dB (non-resonant, p.6) and > 60 THz (abstract): spans printed only in THz are not comb_span_nm.
- 16-fold power / four-fold span comparisons (Fig. 3(g) simulated; p.6): ratios, no parameter.
- LiNbO3 comparison racetrack (Fig. 2(c), 2.0 um; mode mixing above 215 THz) and simulated effective indices / comb
  spectra (Fig. 2): no parameter value; birefringence ne - no = 0.004 is cited to ref. [9].
- Fig. 4 hybrid comb: device identity not stated; only the coupling loss is entered (on the butt-coupler row).

Judgment calls:
1. EO comb generators as `laser.comb` with separate `resonator.ring` rows for the same racetracks (zhang2019b / hu2022
   precedent; one row per class), not `modulator.cavity`.
2. Span conflict for C2_R104 at 13 dBm: 80 nm (p.2 abstract paragraph and p.6 conclusion) vs 100 nm (p.26 Supp. IV):
   80 nm entered (repeated reading), both readings in notes.
3. kappa_0 / kappa_ex and the Fig. 3(d) Q_i 7.8e6 as author_estimate: single-resonance fits; the paper states the
   coupling regimes but not how they were determined. C11_R102 is called over-coupled in the main text (p.6) while its
   printed rates (kappa_ex 21 < kappa_0 32.7 MHz) read under-coupled; conflict noted, values kept as printed.
4. Fig. 3(d) racetrack kept as its own row (device not identified; its Q does not match the three S15 devices).
5. "< 7 W" gross power entered as measured (printed as the device's own result, sum not shown); the 35 fs pulse
   width as author_estimate (analytic formula with rounded kappa and g).
6. Width-series racetracks (2.0 / 2.1 / 2.2 um) as three rows with d2_khz measured (fit within the measured data);
   whether any is a comb device is not stated.

Missing orgs: none (all fab / facility orgs exist in the registry).

## lit:shoji2012 (Ce:YIG / Si-wire MZI isolator by surface-activated direct bonding)

Components: `nonreciprocal.isolator` (isolation 18 dB at 1322 nm TM, ~45 dB fiber-to-fiber IL, nonreciprocal shift
8.5-13 nm read off Fig. 8, NRPS length 752 um design, device 1.5 mm, Si 300 x 300 nm, BOX 3.0 um, Ce:YIG 0.5 um);
`waveguide_platform.transition` (Ce:YIG-clad section: ~6 dB measured against the air-clad reference waveguide, ~3 dB
absorption share author_estimate; shoji2016 precedent); `splitter.mmi` (~10 dB excess loss assigned to the MMI
couplers, author_estimate, scope unspecified; 28.6 x 4.9 um design); `waveguide_platform.straight` (5 dB/cm,
author_estimate, origin not stated); `fiber_chip_coupler.edge` (~12 dB per facet, "estimated", author_estimate).

Fab: org_tokyo_institute_of_technology on all five rows (time-correct pre-merger org): first-person fabrication
("We fabricate", p.1; "we've therefore fabricated an MZI isolator", p.3; "We fabricated", p.8) and all four authors
at Tokyo Institute of Technology. No facility acknowledged (JSPS, NEDO are grants). SOI from SOITEC: wafer supplier,
note only.

Not entered and why:
- Measured NPS 0.8 pi at 1322 nm (p.1, p.7-8): `phase_shift_pi` is phase_shifter-only; registry gap: allow
  `phase_shift_pi` (or a new `nonreciprocal_phase_pi`) for `nonreciprocal` (nonreciprocal phase difference between
  propagation directions, units of pi, method 2 pi delta-lambda / FSR in condition). Same gap as ghosh2012a.
- FSR about 22-32 nm vs wavelength (Fig. 8) and the expected 30 nm (p.4): `fsr_nm` not allowed for nonreciprocal
  (existing gap, ghosh2012 precedent).
- Calculated NPS curves (Figs. 1, 3, 9), Faraday rotation -4500 / -7900 deg/cm (model inputs), Ce:YIG material
  absorption 42 dB/mm and 4.6 % field fraction (inputs of the absorption estimate), N2-plasma surface roughness
  (Fig. 5) and bonding strength ratio 1.5 (process, no component parameter).
- Table 1 rows of MIT, Ghent / IMEC, UCSB and the authors' earlier 4-mm rib isolator (earlier work); projected
  improvements (spot-size converters < 1 dB, annealing to one third of the absorption).

Judgment calls:
1. Fab set on the side rows (straight waveguide, facet, Ce:YIG section, MMI) from the first-person isolator
   fabrication statement: they are on the same SOI sample and the same single waveguide fabrication (p.6 Sec. 4).
2. ~6 dB Ce:YIG section loss as measured with method reference_structure (printed as the measured difference of the
   two straight waveguides; shoji2016 precedent), not derived.
3. ~10 dB MMI excess loss: scope unspecified (two MMIs in the MZI; per-coupler share not stated).
4. Fig. 8 nonreciprocal shift entered as one range row (8.5-13 nm over 1262-1331 nm) rather than six point rows.
5. Wavelength of the loss values: not stated with the values; entered as the 1260-1340 nm measured span with
   wavelength_inferred.

Missing orgs: none.

## lit:morito2005 (broad-band thin-MQW SOA, Fujitsu)

Component: one `amplifier.soa` row, platform inp. Metrics: chip gain > 15 dB (1450-1570 nm) and 18 dB peak at
1500 nm; 3-dB bandwidth 120 nm; Psat > 19.6 dBm over the band, 24.0 dBm at 1590 nm, 23.6 dBm at 1550 nm; NF < 4.5 dB
and 3.6 dB minimum (1510-1530 nm); penalty-free 40 Gb/s NRZ output 18.1 dBm (BER 1e-12, PRBS 2^31-1); CWDM total
output about 16.5 dBm (author_estimate: chip-referred through the estimated 4 dB loss per side) and < 1 dB channel
variation; differential resistance 1.3 ohm; confinement factor 1 % (author_estimate, "estimated"); length 1800 um
(derived from 1.8 mm), active width 3.5 um; design calculation (Fig. 1, 3 wells): Psat 24 dBm and NF 4 dB simulated.

Fab: empty. "The MQW SOA ... was fabricated" (p.2) is passive with no org; all authors at Fujitsu Laboratories Ltd.
(authorship alone is not a fab statement; akiyama2005 precedent).

Not entered and why: cladding loss 6 cm-1 (design input; `internal_loss_per_cm` is laser-only; registry gap: allow
`internal_loss_per_cm` for `amplifier`, p.1-2 Sec. II-B/C); QW thickness 5.1 nm, three wells, PL 1580 nm, +0.8 %
strain (no parameters; in core_material); the 4 dB per-side loss budget (setup: lensed fiber, isolator, connector);
Fig. 1 points for 2, 4, 5, 6 wells (other designs); QD SOA values of the introduction (refs. [6], earlier work);
Fig. 2 individual data points (the text values cover them).

Judgment calls:
1. Chip gain / Psat / NF kept measured although the de-embedding of the fiber coupling is not described (printed as
   chip results; akiyama2005 precedent).
2. "maximum" and "minimum" spectral values entered with statistic best.
3. Saturation output power: compression level not stated (noted on each row).

Missing orgs: none.
