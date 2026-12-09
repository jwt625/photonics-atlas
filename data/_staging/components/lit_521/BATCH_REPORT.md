# lit_521 batch report

Papers: lit:zhu2009, lit:leonsaval2010, lit:hu2009a, lit:kim2010. Distilled 2026-12-09, verified_on 2026-12-08.
Totals: 4 components, 38 metric rows, 0 attribute rows. `merge_component_staging.py --dry-run`: 0 errors (the 5 warnings
it prints belong to other batches).

Every cached text matches its source row by the page-1 title (zhu2009 is the arXiv copy of the Nature Photonics paper,
main text plus supplement in one file).

## lit:zhu2009 (1 component, 3 metrics)

- `cmp_lit_zhu2009_silica_microtoroid` (resonator.disk, silica): q_loaded > 1e8 (one row, `band: unspecified`, both
  stated bands 665-675 nm and 1430-1480 nm in condition; p.14 Supp. Sec. I.A, also p.4), radius_um 15-20 (derived from
  the printed 30-40 um diameters), core_thickness_nm 2000 (thermal silica, design_target).
- Garbled text layer (pages 18-19, theory only): no values taken from those pages. All values come from clean passages
  (p.4, p.14); Fig. 3(a) (p.7) and Fig. S2 (p.20) were checked on the page renders.
- Not entered: per-particle mode splitting (about 105 MHz, Fig. 3(a) / S2) and linewidths (particle-induced, a sensing
  result, not a resonator property); detection limits (16 / 15 nm theoretical at 670 nm, 9.2 / 8.7 nm projected with
  Q 4e8) and sizing accuracy (2.37 % / 1.12 %): sensing metrics with no registry parameter; Fig. S3 toroid (30 um major,
  5 um minor diameter) and mode volume 1.47e-16 m3 are a simulated reference geometry, and an absolute volume is not
  converted to (lambda/n)^3; Q about 4e8 and Q > 1e8 in water are cited (refs. 11, 14); 80 um pad diameter (pre-reflow
  mask, not the device); taper fiber (setup).
- Fab / facility: fabrication is passive with no org named; no acknowledgments in the arXiv copy. Nothing missing.
- Judgment calls: unqualified Q taken as loaded; a single Q row for the two bands per the one-value-several-bands rule.
  Fig. 2(a) caption says spectra at the "1550 nm wavelength band" while the methods name 1430-1480 / 1450 nm lasers:
  not used for any row.

## lit:leonsaval2010 (0 components, 0 metrics)

- Pure modelling paper of a 7 x 1 fiber photonic lantern. The modelled structure is "adapted from" the device of
  ref. [4] (Noordegraaf et al.), i.e. a cited device approximated by the authors.
- Not entered (no registry parameter for mode_converter, or no performance value): Table 1 simulated mode effective
  indices at 110 um OD (effective_index is not allowed for mode_converter); beat length vs core separation (Fig. 4,
  about 90 to 10,000 m for 30-40 um separation; no parameter); Delta n_eff about 1e-6 at 20 um separation (p.9);
  design rule "core separation at least 60 um" (p.10, qualitative); no loss or MDL value is reported. Geometry alone
  (7 cores, d 6.5 um, 80 um pitch, 437 -> 90 um OD) would be a geometry-only row and is not entered.
- Registry gap (optional): `effective_index` for `mode_converter` (Table 1, p.6, simulated, e.g. LP01 1.44398 at OD
  110 um, 1.55 um); proposed definition as the existing one. Beat length between supermodes: one paper only, not
  proposed.
- Fab / facility: none (simulation). Acknowledgment thanks for software discussions only.

## lit:hu2009a (2 components, 25 metrics)

- `cmp_lit_hu2009a_ln_wire_w2um` and `cmp_lit_hu2009a_ln_wire_w1um` (waveguide_platform.straight, lnoi_rib):
  propagation loss qTE / qTM (6.3 / 7.5 dB/cm for 2 um; 12.9 / 9.9 dB/cm for 1 um), measured group index read off
  Fig. 7 (ranges 2.36-2.38 qTE 2 um, 2.37-2.39 qTM 1 um), calculated effective index at 1.55 um (about 2.05 / 1.87,
  simulated, Fig. 7), mode area of the 1 um wire (0.4 um2 qTM simulated; 0.5 um2 qTE abstract-only, author_estimate),
  input coupling efficiency (40 % / 30 %, per_facet), and geometry (top width, 730 nm film, 460 nm etch, 270 nm slab,
  1.3 um SiO2, 3 mm length).
- Fab: `org_paderborn_university` ("we used LNOI samples as starting material to fabricate LN photonic wires", p.2;
  all three authors at Paderborn University, Angewandte Physik). The LNOI is the authors' own development (ref. [11]).
  No facility statement; the acknowledgment names a funder (DFG) and colleagues only.
- Not entered: calculated end-face modal reflectivities (Fig. 5) and Delta R converging to about 11 % (no parameter for
  a waveguide end-face reflectivity; back_reflection_db is defined for on-chip transitions, bends and converters);
  substrate leakage < 0.05 dB/cm (calculated, stated for the wires in general, kept in component notes); calculated
  group index curves (the measured points are entered); trench / wall slope of about 27 deg from vertical (p.3: "Their
  slope" can refer to the trenches or the ridge walls, not entered); single-mode width 500 nm (expectation); 17 dB/cm
  and 16 um2 comparison values (cited).
- Judgment calls for the auditor:
  1. Loss basis `author_estimate`, method `direct`: Fabry-Perot contrast with an FDTD-calculated end-face reflectivity
     (calculated-reflectivity precedent), not the bulk Fresnel case.
  2. "estimated (calculated) coupling efficiency of about 40% (30%) ... of 2 (1) um top width" read with the paper's
     own pairing of parentheses (as in "9.9 dB/cm (12.9 dB/cm) for qTM (qTE)"): 40 % estimated for 2 um
     (author_estimate), 30 % calculated for 1 um (simulated). Polarization not stated. Entered on the waveguide rows
     as per_facet coupling with the objective in condition; drop them if objective-lens coupling is treated as setup.
  3. Etch depth 460 nm and slab 270 nm `measured` (printed as the resulting depth / remaining film, method not stated);
     could be `design_target` under a strict reading.
  4. 1.3 um SiO2 (p.3) vs 1.2 um (p.6): 1.3 entered with the discrepancy in notes.
  5. `test_structure` true (straight wires as loss test samples).
- Registry gap (optional): waveguide end-face modal reflectivity (`facet_reflectivity_pct` for waveguide_platform,
  calculated, Fig. 5 p.5, e.g. qTE / qTM vs top width at 730 nm thickness); one paper only so far.

## lit:kim2010 (1 component, 11 metrics)

- `cmp_lit_kim2010_pc_bel_mgf2_diamond` (laser.pcsel, inp_membrane): fiber-coupled CW output up to about 0.2 mW
  (derived from uW), SMSR > 30 dB, pump threshold about 17 mW (input pump power, read off Fig. 2(a)), CW lasing
  wavelength 1588.5-1589.1 nm (Fig. 4(b)), thermal drift 112 pm/K (pulsed, derived from 0.112 nm/K), 95.6 pm/mW per
  absorbed pump power (derived from 0.0956 nm/mW), thermal resistance 854 K/W (derived from 0.854 K/mW), lattice
  constant 600 nm, hole diameter 240 nm (derived from r = 0.20a), PC area about 5625 um2 (derived), MgF2 lower cladding
  0.3 um (derived).
- Fab: `org_seoul_national_university` ("we van-der-Waals-bonded our PC lasers", p.1 abstract; all authors at Seoul
  National University departments / institutes). The Inter-university Semiconductor Research Center appears only as an
  affiliation, not as a place where the work was done: no facility entered. Acknowledgments are grants only.
- Not entered: CW lifetime > 1 h (no laser lifetime parameter; registry gap below); slope efficiency (not printed;
  "constant slope efficiency" only); simulated device temperatures (85 C BEL, 220 C sapphire reference); thermal
  resistances of other PC lasers and VCSELs (cited, refs. [14], [15]); pulsed lasing wavelength vs temperature points
  (Fig. 4(a), used only through the printed slope); thermal-simulation material conductivities (literature values).
- Judgment calls for the auditor:
  1. Platform `inp_membrane` for an InGaAsP MQW membrane (InP substrate removed) bonded on MgF2 / diamond / Si; `other`
     is the alternative.
  2. Class `laser.pcsel` for an optically pumped Gamma-point band-edge (surface-emitting) PC laser.
  3. Thermal resistance and pm/mW kept `derived` (unit conversion of printed values from the authors' own measured
     slopes, as in earlier dlambda/dP over dlambda/dT rows), although how the absorbed pump power was obtained is not
     stated for the measurement (the simulation section assumes 30 % absorption, cited). `author_estimate` would be the
     strict alternative.
  4. Optical pump as the actuator in `tuning_efficiency_pm_per_mw` (wang2020b-style precedent).
  5. Pump threshold read as the zero crossing of the fitted line in Fig. 2(a) (about 17 mW input power, not absorbed).
- Registry gap: laser operating lifetime / time to failure under stated conditions (`lifetime_h` or `operating_time_h`,
  laser; p.3 Sec. 3 and Fig. 2(b): "a large fraction of the tested devices survived beyond 1 h" in CW constant-current
  mode from 10 uW output). Proposed definition: time a laser operates at the stated condition before failure or a
  stated degradation, statistic and n in columns. One concrete skipped value.

## Missing orgs

None: Paderborn University and Seoul National University are in the registry; zhu2009 and leonsaval2010 have no fab
or facility statement.
