# Batch lit_477 report

Distilled 2026-12-06 under pic-component-distill (Contracts v4-v7). Papers: lit:liang2011a, lit:kruckel2017,
lit:rieker2014, lit:javerzacgaly2016, lit:liu2002. Page-1 titles match the source rows; none is a correction or another
paper. `garbled_text_layer` false on all five; liu2002 (IEEE scan copy) values checked on the page renders (p.2, p.3).
Validation: `merge_component_staging.py data/_staging/components/lit_477 --dry-run` -> +9 components, +39 metrics,
errors 0 (only the three pre-existing WARNs on merged rows).

| paper | components | metric rows |
|---|---|---|
| kruckel2017 | 7 (5 fabricated waveguides, 1 facet, 1 design) | 34 |
| liu2002 | 2 (design) | 5 |
| liang2011a | 0 | 0 |
| rieker2014 | 0 | 0 |
| javerzacgaly2016 | 0 | 0 |

## lit:kruckel2017 (Opt. Express 25(13) 15370, 2017, Chalmers)

Components: five straight LPCVD SiN strip waveguides, one per DCS:NH3 gas ratio (0.3 / 4 / 8 / 12 / 16.7), each a
sibling design (different film); one lensed-fiber facet row (one value for all compositions); one simulated
maximum-gamma design for DCS:NH3 16.7.

Per waveguide row: propagation loss at 1550 nm (printed Fig. 2 panel labels ~0.4 / 1.4 / 1.4 / 4.4 / 7.3 dB/cm, mean
of 5 waveguides, cutback, measured); target width 1650 nm and height 700 nm (design_target, p.4); film refractive
index at 1000 nm read off Fig. 1(a) (1.99 / 2.08 / 2.13 / 2.18 / 2.22); measured gamma read off Fig. 4(a) circles
(~1.4 / 2.05 / 3.0 / 4.4 / 5.95 1/(W m), around 1563 nm); simulated Aeff read off Fig. 4(b) (0.890 / 0.843 / 0.808 /
0.779 / 0.764 um2). DCS:NH3 16.7 also simulated beta2 about -95 ps2/km at 1550 nm (Fig. 3(a)). Cross-check: printed
n2 (0.31 e-18 for 0.3, 1.13 e-18 for 16.7, p.9) = gamma x lambda x Aeff / 2 pi reproduces with the readings (1.40 and
1.13), so the readings are consistent.

Facet: ~4 dB per facet (cutback, all compositions, p.6), tapered lensed fibers 2.5 um spot size; wavelength range
1510-1610 nm entered as inferred (no wavelength printed with the value).

Design row: 0.82 x 0.4 um cross-section, gamma ~10.0 1/(W m) simulated (Fig. 4(a) diamond), quasi-TE 1550 nm.

Not entered:
- Material Kerr coefficient n2 values (0.31 +/- 0.04 and 1.13 +/- 0.13 e-18 m2/W, p.9 / p.11): no registry parameter
  (in component notes).
- Optical bandgap per composition (Fig. 1(b), about 3.25 / 2.44 / 2.25 / 2.09 / 2.05 eV read off the plot): no registry
  parameter.
- Film stress (> 1200 MPa for 0.3, ~500 MPa for 12, p.4), film thickness uniformity (< 3 % deviation from 700 nm,
  Fig. 1(c)), index reproducibility (< 0.15 %, Fig. 1(d)): no registry parameter; uniformity and stress in notes.
- gamma x max Leff (Fig. 5(b), rad/W): no registry parameter.
- Simulated maximum-gamma (diamond) and zero-GVD-constrained (square) designs for compositions other than 16.7 and the
  16.7 square: their dimensions are not printed (no design identity).
- Loss spectra 1510-1610 nm (Fig. 2 curves) beyond the printed 1550 nm labels: not read (the printed labels are the
  headline values; the curves could be added as figure reads if wanted).
- Scattering loss share 0.2 dB/cm: credited to ref. [20] (rule on cited values).
- GVD of compositions other than 16.7: only "anomalous" / "normal" stated (Fig. 3(c), p.8), no values.
- Refractive index at 1550 nm: extrapolated region of Fig. 1(a) (fit outside the 245-1000 nm measured range), so the
  1000 nm point was used instead.

Orgs: fab `org_chalmers_university_of_technology` (first-person "We fabricated", p.3 / p.4; all authors Chalmers
Photonics Laboratory). No facility named; Centrotherm is the furnace maker (equipment, note only). Nothing missing.

Judgment calls:
- J1 The DCS:NH3 0.3 loss (~0.4 dB/cm) is treated as the annealed waveguide: the text gives "around 0.4 dB/cm" after
  the 1200 C anneal and the Fig. 2 panel shows no 1.53 um dip (stated in notes).
- J2 DCS:NH3 8: p.10 says this composition "corresponds to the results previously reported in [20, 33]" (the
  authors' own earlier papers). The Fig. 2 / Fig. 4 data are presented as this paper's own series (five compositions
  fabricated here, process with an added cleaning step, p.4), so the 8 values were kept; the auditor may rule
  otherwise if the sentence is read as reproduced data.
- J3 gamma rows basis `extracted_from_figure` (measured data read off Fig. 4(a)); the 0.3 circle is mostly hidden
  behind the simulated markers (value ~1.4 from the visible edge, consistent with the printed n2).
- J4 Aeff wavelength: Fig. 4(b) prints none; C band inferred because the Aeff is combined with the ~1563 nm gamma.
- J5 Facet row is `fiber_chip_coupler.edge` with no taper (plain waveguide facet, direct core coupling).
- J6 Refractive index rows are film (ellipsometry) values put on the waveguide row of that composition.

Registry gaps:
- G1 `kerr_n2_m2_per_w` (unit m2/W, waveguide_platform): material nonlinear refractive index evaluated from a waveguide
  measurement (gamma, Aeff); values above, p.9.
- G2 `optical_bandgap_ev` (unit eV, waveguide_platform): optical (Tauc-Lorentz) bandgap of the core film; Fig. 1(b), p.5.
- G3 `film_stress_mpa` (unit MPa, waveguide_platform): residual film stress; p.4 (low priority).

## lit:liu2002 (IEEE PTL 14(5) 600, 2002, Calient Networks / UC Santa Cruz / UCSB)

Proposal and analysis only ("proposed and analyzed", abstract and conclusion); no device fabricated or measured. Two
design rows (`laser.tunable`, platform and materials not stated, left empty):
- Fig. 4 analysed design (kappa1 0.2, gain section 500 um, indices 3.3 / 3): tuning range 100 nm with ~0.05 % index
  change at ring loss < 2 dB/cm, SMSR held at 30 dB at 1 mW (simulated, p.3).
- Fig. 2 example ring pair: FSR1 2.254 nm (simulated), r1 50 um (design_target), r2 56.536 um (derived r1 + delta r).

Not entered:
- Tuning enhancement factors (M about 40 for kappa 0.1 at < 3 dB/cm; about 50 at about 10 dB/cm; about 100 at about
  1 dB/cm; M = 40, delta M = 30 for the 50 nm / 1.25 nm example, p.2-3): no registry parameter.
- Extra threshold gain (Fig. 3, Fig. 4 dashed, cm^-1): no registry parameter; plot curves only.
- "> 40 dB SMSR at 1 mW" (p.2): rests on the loss-margin result of the authors' earlier ref. [5]; "> 30 dB SMSR even at
  50 dB/cm" also refers to [5]; SMSR 30 dB in Fig. 4 is an imposed criterion, not a result.
- "< 100 kHz linewidth, even < 1 kHz" (p.3): stated as possible with no calculation or design parameters (in notes).
- 10 dB/cm ring loss: cited from ref. [8].

Orgs: none (no fabrication). Judgment call J7: theory-only paper given design rows (simulated performance of defined
model parameters), following merged design-row precedents; the auditor may prefer 0 rows (the robinson2008 outcome) if
the Fig. 4 parameter set is not seen as a design identity.

Registry gap: G4 `tuning_enhancement_factor` (unit 1, laser): Vernier wavelength-tuning enhancement M (lasing
wavelength shift over filter shift); p.2 Eq. (1), p.3.

## lit:liang2011a (Phys. Rev. B 84, 195119, 2011, arXiv version; Kyoto University)

0 rows. Theory paper (3D coupled-wave model for square-lattice PCSELs, TE). The numerical results are the radiation
constant alpha_r (cm^-1) and normalized mode frequency of band-edge modes A / B versus fill factor for circular,
equilateral-triangle and right-isosceles-triangle holes (Figs. 6-8, 10, p.8-10), computed for an infinite periodic
structure on a model GaAs / AlGaAs stack with infinite claddings (Table I, p.3; a = 295 nm). No finite device, no
fabrication or measurement; no registry parameter for the radiation constant or normalized band-edge frequency.
Registry gap G5 (low priority): `radiation_constant_per_cm` (laser, PCSEL band-edge mode out-of-plane loss), values only
as plot curves.

## lit:rieker2014 (Optica 1(5) 290, 2014, NIST)

0 rows. Field dual-comb spectrometer: two Er fiber frequency combs, LMA fiber compression, HNLF broadening, telescope and
a 50 cm plane mirror over a 2 km open-air path. Fiber lasers / amplifiers and bulk optics are out of scope; detectors
and filters are setup equipment. All reported numbers are spectroscopy and gas-retrieval results.

## lit:javerzacgaly2016 (Phys. Rev. A 94, 053815, 2016, arXiv version; EPFL)

0 rows. Proposal of a microwave-to-optical converter (superconducting microstrip resonator over a z-cut LiNbO3
microring embedded in SiO2). Own results are simulated coupling rates g0 / 2 pi (0.15 / 0.75 / 12 / 50 kHz for
geometries G1-G4), single-photon cooperativity C0 and pump power for C = 1 (single- and dual-mode), Table I p.4,
computed with assumed Qa ~ 1e5 and Qb ~ 1e3 (inputs, not results). No Vpi, bandwidth, extinction or tuning result, so
no `modulator.cavity` row; no electrode or ring dimensions printed except d ~ 1.5 um (p.3). r51 30 pm/V and the TiN
Q ~ 1e7 are cited. No EO-atlas row exists for this paper.
Registry gaps (EO transducer, as in the modulator rules): G6 `eo_vacuum_coupling_rate_khz` (g0 / 2 pi), G7
`single_photon_cooperativity` (C0), G8 `pump_power_for_unit_cooperativity_mw`; values in Table I, p.4.

## Missing orgs

None.
