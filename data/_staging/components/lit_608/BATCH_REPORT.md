---
batch: lit_608
date: 2026-12-13
papers: pai2023, fickler2012, love2011, liu2018f, krasnokutska2019a
totals: 10 components, 82 metric rows, 0 attribute rows (no modulator rows)
validation: merge_component_staging.py --dry-run, 0 errors
---

# lit_608 batch report

All five cached texts match their source rows (page-1 titles checked). pai2023 and krasnokutska2019a are arXiv v1
preprints of the listed journal papers; fickler2012 is arXiv 1207.2376 of the listed Science paper. Values were
distilled from the preprints as cached; where the journal version could differ is noted per paper.

## lit:krasnokutska2019a (High coupling efficiency grating couplers on LNOI; arXiv v1, 2019-03-06)

- 6 components (all `fiber_chip_coupler.grating`, `lnoi_rib`, `test_structure` true), 64 metric rows.
  - TE straight, period 0.96 um, D 40 % (`gc_te_p960`): 44.6 %/coupler (`loopback_half`, `derived`, sqrt of T), 20 %
    fiber-to-fiber (`measured`), simulated fiber-to-fiber peak about 23.3 % (Fig. 2(a) dashed, `simulated`), peak
    wavelength about 1604 nm (figure), geometry (period, fill factor, etch depth, film, BOX, 12 x 10 um grating, 200 um
    taper, 1 um waveguide, 8 deg fiber).
  - TE straight, period 0.92 um (`gc_te_p920`): figure-only peak 8.9 % fiber-to-fiber near 1571 nm.
  - TE curved, period 0.96 um (`gc_te_curved_p960`): 24 %/coupler (text, `derived`), 6.0 % fiber-to-fiber (figure).
  - TM straight, period 1.04 um, D 55 % (`gc_tm_p1040`): figure-only 2.6 % fiber-to-fiber near 1593 nm, simulated
    5.6 % near 1588 nm.
  - TM curved, period 1.04 um (`gc_tm_curved_p1040`): figure-only 1.65 % near 1585 nm.
  - TM curved, period 1.08 um (`gc_tm_curved_p1080`): 19.4 %/coupler (`derived`), 3.8 % fiber-to-fiber (`measured`).
- Not entered: Fig. 1(b) semi-analytic period / duty-cycle design curves (design maps, not a device); simulated
  Au-layer absorption insets of Fig. 2 (no parameter); 3-dB bandwidths (not printed; not read off the figures); the
  "4 % less than predicted" comparison (absolute vs relative not stated; the simulated curve itself is entered).
- Wavelengths: no wavelength is printed with any efficiency; every value carries the peak wavelength of its Fig. 2 curve
  with `wavelength_inferred` true and the reading uncertainty in notes.
- Fab `org_rmit_university` ("We designed and fabricated", p.1 Sec. II; etch process of the authors' earlier paper,
  ref. 23; all authors at RMIT). Facilities as in the merged krasnokutska2018 / krasnokutska2019 rows: Melbourne Centre
  for Nanofabrication (Victorian Node of ANFF), Nanolab at Swinburne, AMMRF at RMIT (p.4). All in the registry.
- Preprint note: the abstract / conclusion numbers (44.6 % TE, 19.4 % TM) are the ones most likely to be restated in
  the journal version; any change there would not be visible here.
- Judgment calls: (1) `derived` (not `measured`) for the per-coupler values because the authors take sqrt(T) with
  equal couplers and lossless taper / waveguide assumed; scope `loopback_half` with the taper / waveguide in
  `includes`. (2) "12 x 10 um" read as 12 um lateral width (taper starts at 12 um) and 10 um length. (3) The dashed
  FDTD curve is entered as a simulated fiber-to-fiber transmission (plotted on the transmission axis, caption
  "simulated and measured transmission"), although p.2 calls it "the simulated coupling efficiency". (4) Duty cycle
  of the curved TE grating not printed: no fill-factor row there. (5) Four figure-only designs kept as rows with
  `extracted_from_figure` fiber-to-fiber peaks (sibling designs on the same chip).

## lit:liu2018f (End-fire injection of light into high-Q silicon microdisks, Optica 2018)

- 2 components, 12 metric rows.
  - `wcm_r15` (`resonator.disk`, `soi`): Q about 2e5 (Fig. 2(d), 1531.675 nm), EIT-like dip Q 713000 / 516000 (Fig. 4(b)
    labels), linewidth about 2 pm, Q about 4.9e5 at 1549.621 nm (temperature test), Q about 4e5 (nanoparticle test),
    thermal drift about 87 pm/K read off Fig. 5(b), radius 15 um, channel waveguide 550 nm (`bus_width_nm`), 220 nm Si,
    3 um BOX. All Q values unqualified -> `q_loaded`.
  - `gc` (`fiber_chip_coupler.grating`): about 8 dB per coupler (p.3), method unspecified (isolation is in Supplement 1).
- Not entered:
  - End-fire injection coefficients: r = 5 um WCM 51.5 % measured (from the 26.5 % normalized reflection peak, p.3)
    and 52 % / 27 % FDTD (p.2, Fig. 1(c)); r = 15 um about 40 % (Fig. 2(d) mode) and about 57 % (EIT dip, p.4);
    width series 450-700 nm "kept above 40 %" and tilt series 0-5.74 deg (Fig. 3(a)/(b), r = 5 um). No registry
    parameter (see registry gaps). Because the r = 5 um WCM and the width / tilt variants have no other performance
    value, they are not rows.
  - 487 nm/RIU and FOM 1e5 (p.4): computed from the temperature shift via an unstated silicon index coefficient; not
    the analyte sensitivity that `bulk_sensitivity_nm_per_riu` defines.
  - Nanoparticle shifts (30 pm for a ~30 nm particle; 1540 -> 1540.2 / 1540.3 / 1540.35 nm for 1-3 particles of
    r = 250 nm): sensing results, no parameter.
  - Y-splitter split ratio (used for normalization, value only in Supplement 1); shadow-mask WCMs (only cited, ref. 32).
- Fab empty: first-person "we have fabricated" (p.2) but authors at Harbin Institute of Technology (Shenzhen),
  Institute of Semiconductors CAS and Shanxi University. "Public Platform for Fabrication and Detection of Micro- &
  Nano-sized Aerospace Devices" is listed under Funding (p.5): treated as a program acknowledgement, not a facility.
- Judgment calls: (1) The r = 15 um values from Figs. 2(d), 4 and 5 are on one row (one design); the paper does not
  say whether they are one physical disk. (2) The nanoparticle-test Q (4e5) is printed at ~1549.62 nm while the
  Fig. 5(c) axis spans 1509.00-1509.10 nm; kept as printed with a conflict note. (3) The 8 dB per-coupler value is
  `measured` with method unspecified (the paper points to experimental results in the supplement, not cached); an
  auditor may prefer `author_estimate`. (4) Thermal drift entered from the figure (slope not printed).

## lit:pai2023 (In situ backpropagation in photonic neural networks; arXiv v1, 2022-05-17)

- 2 components, 6 metric rows, both `splitter.directional_coupler`, fab `org_amf` ("fabricated at the
  AdvancedMicroFoundry (AMF) in Singapore", p.8 Methods).
  - MZI 50/50 directional coupler: nominal split 50 % (`author_estimate`), gap 300 nm, 40 um interaction length,
    30 um S-bend arc radius, about 165 um coupler length (all design).
  - Bidirectional grating-tap coupler: nominal 3 % tap (`author_estimate`).
- Not entered (no registry performance value printed):
  - 6 x 6 triangular MZI mesh (15 MZIs): only ML-level results (classification accuracies 87-98 %, gradient errors,
    fidelity-error plots); no insertion loss, extinction or crosstalk. Not a row (geometry-only).
  - TiN thermo-optic phase shifters: 80 x 2 um heaters, 10.5 ohm/sq sheet resistance, deep trenches 80 x 10 um, 7 um
    from the waveguide (p.8); Fig. 8(e) shows the 0-2pi voltage range (about 1.3-4.1 V) but no Vpi, Ppi or
    resistance is printed. Not a row (geometry-only); heater resistance not computed from the nominal sheet
    resistance.
  - Fiber array (W2 Optronics, 127 um pitch, 10 deg mirror facet) and the chip's grating couplers: no performance
    value. Setup laser (5 mW / 3 mW), IR camera: setup equipment.
  - Packaging by Silitronics (wire bonding) noted in component notes only.
- Preprint note: the cached text is the arXiv v1 (title "... nanophotonic neural networks"); the Science version
  (title "... photonic neural networks") may differ in figures and methods wording; nothing taken depends on wording
  beyond the Methods paragraph.
- Judgment calls: (1) Platform `soi` from "silicon waveguide wires clad by silicon oxide" (p.1); film thicknesses
  not printed. An auditor applying the "platform not stated -> empty" ruling strictly may clear it. (2) Nominal split
  ratios kept as performance rows (`author_estimate`, design-stated ratio precedent).
- Missing orgs: none for fab. Silitronics (packaging, p.8-9) is not entered as an org (wire bonding / packaging
  of the chip, not a component maker under the fab rule).

## lit:fickler2012 (Quantum entanglement of high angular momenta; arXiv 1207.2376)

- 0 rows. Bulk free-space quantum-optics experiment: type-II SPDC crystal in a Sagnac source, PBS / HWP interferometer,
  a commercial LCoS SLM (1920 x 1080, 8 um pixels) as mode transformer, laser-cut cardboard slit masks, bucket
  detectors. No integrated or fiber-coupled passive component with a reported performance value; SLM mode-transformation
  efficiency only described qualitatively. Polarization-entanglement visibility 97.99 % and witness values are
  source / state metrics, not component parameters.

## lit:love2011 (Single-, few-, and multimode Y-junctions, JLT 2012)

- 0 rows. Conceptual theory paper: 2-D weakly guiding Y-junctions simulated with BPM (pure silica cladding, "small
  index contrast", 1.55 um); index contrast of the main examples not printed, arm widths only partly (7 um stem with
  1 / 4 um arm, 5 um stem), taper angles of Figs. 6-11 not printed. Results are parametric curves (Figs. 3, 7, 12-14)
  of relative arm power vs phase, width, wavelength, index contrast and taper angle; no device with a fully printed
  geometry and a performance value (the theory-paper precedent: hjelme1991, mcintyre1972). Software courtesy of the
  ANU Laser Physics Centre (thanks, not a facility).

## Registry gaps

1. `injection_efficiency_pct` (resonator): on-resonance fraction of the guided input power coupled into a resonator
   mode through a directly connected (end-fire) waveguide or a single-port coupler, linear %, method (from the
   normalized reflection peak, simulated) in condition. Skipped: liu2018f r = 5 um 51.5 % (p.3), 52 % FDTD (p.2),
   r = 15 um about 40 % (p.3) and about 57 % (p.4), width / tilt series (Fig. 3).
2. Widen `reflectivity_pct` to resonator (peak reflection of a single-port / reflection-read resonator). Skipped:
   liu2018f r = 5 um highest normalized reflection about 26.5 % (p.3), 27 % FDTD (p.2).
3. `temperature_sensitivity_nm_per_riu` or similar is not proposed: the 487 nm/RIU value rests on an unstated
   conversion coefficient.

## Missing fab / facility orgs

None. (Checked: org_rmit_university, org_melbourne_centre_for_nanofabrication,
org_nanolab_at_swinburne_university_of_technology, org_australian_microscopy_and_microanalysis_research_facility,
org_amf are in the registry.)
