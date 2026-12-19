# lit_660 batch report

Distilled 2026-12-19. Papers: lit:kono2007, lit:xiong2011a, lit:turner2008, lit:wolf2017. All four cached texts match
their source rows (page-1 titles checked; none garbled; values cross-checked on the page renders where the text layer splits
figures). Totals: 20 components, 79 metrics, 0 attributes (no modulators).
Validation: `merge_component_staging.py data/_staging/components/lit_660 --dry-run` -> +20 components, +79 metrics, 0 errors,
no warnings on this batch's rows. Notes grepped for internal ids / rule numbers / org ids / e-mail: none.

## kono2007 (Opt. Express 2007, nonreciprocal garnet microdisk isolators, simulation only) - 8 components / 22 metrics

All rows `row_kind: design`, class `nonreciprocal.isolator`, platform `other` (magnetic garnet core stated: n = 2.302, Faraday
rotation ~3000 deg/cm assumed; air cladding in the 2-D model, SiO2 below / air above in 3-D). No fab / facility (nothing made).

- `..._disk_isolator_2d_rd1/rd3/rd4/rd5` (1-2 metrics each): Table 1 (p.8) nonreciprocal resonance shift 0.82 / 0.75 / 0.66 /
  0.60 nm at the printed resonance wavelengths; R_D 1 um also isolation < 2 dB for any kappa (p.5, Fig. 8).
- `..._disk_isolator_2d_rd2_d310` (5): shift 0.81 nm (Table 1), 20-dB isolation bandwidth ~0.02 nm (transfer matrix, kappa 0.1,
  p.6) and 0.005 nm (FEM, p.8), IL < 0.1 dB at 1322.04 nm (kappa < 0.102 statement, p.5-6), waveguide width 400 nm.
- `..._disk_isolator_2d_rd2_d240` (3): shift 0.81 nm, FEM 20-dB bandwidth 0.018 nm, width 400 nm.
- `..._parallel_3disk_isolator_2d` (4): T21 < -21 dB (isolation_db 21 gt), T12 > -0.1 dB (IL 0.1 lt), FEM bandwidth ~0.4 nm, and
  transfer-matrix bandwidth > 0.4 nm for 5.80 < L < 5.83 um (Fig. 14).
- `..._parallel_3disk_isolator_3d_h500_rd4` (5): T21 < -22 dB, T12 > -0.1 dB, bandwidth ~0.4 nm, H 500 nm, footprint < 400 um2
  (10 x 40 um, derived).
- Not entered: radiation loss per circulation gamma (Table 1, Figs. 2/7/18; roundtrip_loss_db is not allowed for nonreciprocal,
  kept in notes); disk radius, bubble radius R_B, waveguide-disk gaps D, disk separation L, coupling coefficients (no isolator
  parameter: radius_um / gap_nm not allowed for nonreciprocal; in label / notes); FSR 11.28 THz (R_D 2 um) and > 5 THz (3-D);
  transfer-matrix bandwidth > 0.5 nm for 120 < B < 130 GHz (text L = 5.8 um vs Fig. 15 caption L = 5.82 um; notes);
  Figs. 4/5/6/19 phase-shift curves (no printed values); T24 drop transmission (no number); 0.5 dB/cm garnet absorption (cited, ref. [3]).
- Judgment calls: (1) one design row per Table 1 radius (sibling designs; the shift is a disk property repeated on both R_D 2 um
  gap designs, as merged practice for cross-section properties); (2) the kappa = 0.1 transfer-matrix values go on the 0.31 um gap
  row because the paper picks D = 0.31 um to give kappa = 0.1 (p.8); (3) isolation entered as reverse-transmission (T21)
  suppression where the paper prints T21, as in merged ring-isolator design rows; (4) parallel-coupled devices classed
  `isolator` (the paper's metrics are isolator metrics) with "also a circulator" in notes; (5) Fig. 12 caption prints gaps in
  "um" (310 / 240), text gives 0.31 / 0.24 um: text used, typo noted; Fig. 14 caption B = 100 GHz vs text 125 GHz: text used.

## xiong2011a (Opt. Express 2011, GaN-on-insulator microring SHG) - 4 components / 21 metrics

- `cmp_lit_xiong2011a_gan_ring_r40` (resonator.ring, 15): typical Q ~10,000 and ER ~20 dB near 1560 nm, loaded Q 3,000 +/- 1,500 at
  780 nm (OSA-limited), FSR 3.8 nm; geometry: R 40 um, ring width 860 nm, input bus 860 nm, pulley bus 500 nm, both gaps 150 nm,
  pulley coupling length 17.5 um, GaN 400 nm, sidewall ~82 deg (printed ~8 deg from vertical, derived), AFM roughness 4 nm rms
  (5 x 5 um), oxide below 3.3 um (1.5 + 1.8, derived).
- `cmp_lit_xiong2011a_gan_ring_shg` (frequency_converter.shg, 3): conversion efficiency printed "45 dB" / "roughly -45 dB" ->
  0.00316 % (derived), 2.2 uW SH per direction at 120 mW on-chip pump, SH tuning range 20.8 nm (EDFA-limited).
- `cmp_lit_xiong2011a_gc_1550` (fiber_chip_coupler.grating, 2): typical 8.5 +/- 1 dB per coupler, peak transmission ~1540 nm.
- `cmp_lit_xiong2011a_gc_780` (fiber_chip_coupler.grating, 1): 7.5 +/- 1 dB per coupler.
- Not entered: chi(2) 16 +/- 7 pm/V (model extraction, no parameter); log-log slope 2.03; field enhancement ~24 / ~8 (estimates,
  no parameter); > 40 dB pump suppression of the 780 nm couplers (no parameter); 24.5 deg pulley coupling angle
  (coupling_angle_deg is splitter-only); mode splitting (no number); FEM phase matching to the 6th-order SH mode (no value).
- Fab / facility: empty. First-person fabrication by authors at Yale and MIT (two orgs, site not stated); acknowledgment thanks
  named individuals for fabrication help, no org; Nitronex Corporation = GaN-on-Si(111) wafer supplier (note only). Platform
  `other` (GaN on SiO2, no enum value).
- Judgment calls: (1) ring and SHG converter split into two rows of one physical ring (cross-noted); (2) the 45 dB efficiency kept
  as printed (both "45 dB" and "-45 dB" appear) with the arithmetic in notes: 2.2 uW / 120 mW = -47.4 dB per direction, -44.4 dB
  for both directions, the paper does not say which; (3) grating-coupler losses scoped `per_coupler` with method `unspecified`
  (stated as the loss of a coupler; isolation method not described); (4) the 3.3 um oxide is a sum of two printed layers.

## turner2008 (Opt. Express 2008, Si microring FWM wavelength conversion) - 7 components / 26 metrics

- `cmp_lit_turner2008_si_ring_r50` (resonator.ring, 9): Q 19,000 at 1550 nm (loaded), FSR 1.6 nm, ER > 15 dB, ring loss 5 dB/cm,
  R 50 um, 400 x 300 nm, BOX 3 um, cladding 1 um.
- `cmp_lit_turner2008_si_ring_r10` (resonator.ring, 9): Q 23,000, FSR 8 nm, ring loss 7 dB/cm, gap 200 nm (Fig. 1 label), R 10 um,
  cross-section, BOX, cladding.
- `cmp_lit_turner2008_fwm_ring_r50` (frequency_converter.other, 1): peak -25.4 dB -> 0.288 % at 11.3 mW pump / 100 uW signal.
- `cmp_lit_turner2008_fwm_ring_r10` (frequency_converter.other, 2): about -30 dB -> 0.1 % at 1 mW pump; idler 100 nW.
- `cmp_lit_turner2008_fwm_ring_r5_design` (frequency_converter.other, design, 1): model -13 dB -> 5.01 % (R 5 um, D = 0,
  500 ps, 3 mW).
- `cmp_lit_turner2008_bus_wg` (waveguide_platform.straight, 3): ~3 dB/cm (author_estimate), cross-section.
- `cmp_lit_turner2008_inverse_taper` (fiber_chip_coupler.edge, 1): 5 dB input coupling per facet (author_estimate).
- Facility `org_cornell_nanoscale_facility` on the six fabricated rows ("performed in part at the Cornell NanoScale Facility",
  p.7); none on the design row. Fab empty (passive "fabricated on a SOI substrate", no org).
- Not entered: GVD D = 1600 ps/(nm km) (D not converted to beta2); ~15 dB resonant enhancement; conversion span > 30 nm
  (filter-limited; no converter-bandwidth parameter, registry gap below); "response time 100 ps" (no measurement shown, no
  parameter); 10 Gb/s capability (cited ref. [27]); straight-waveguide -9.6 dB (authors' earlier ref. [7]); output-side 5 dB
  (free-space collimator path to the OSA, not a chip coupler); near-zero-dB prediction with 10 ps lifetime and 9 mW (no number;
  design-row note); the inset spectrum (5 mW pump) carries no efficiency value.
- Judgment calls: (1) ring and FWM converter split per physical ring (cross-noted); (2) ring losses 5 / 7 dB/cm `measured` because
  the paper calls them "experimental values obtained", method unspecified (auditor may prefer author_estimate); the bus 3 dB/cm
  and the 5 dB input coupling are de-embedding terms with no measurement described -> `author_estimate`, origin not stated;
  (3) the R 10 um -30 dB is the text value (Fig. 3(a) point near -32.5 dB, noted); (4) C band inferred where no wavelength is
  printed; (5) design row platform empty (cross-section with D = 0 not given).

## wolf2017 (Opt. Express 2017, cascaded SRS / SHG / SFG in z-cut LNOI microring WGRs) - 1 component / 10 metrics

- `cmp_lit_wolf2017_ln_wgr_d200_cascaded` (frequency_converter.other, 10): maximum conversion into the visible ~1.9e-5 -> 0.0019 %
  at 19 mW pump (derived); measured wavelengths of the pump mode (975.79 nm), SH 488 nm, SRS lines 1040 / 1114 nm, green 520 /
  557 nm; LN film 2 um and ridge width 7 um (unit-converted, derived), SiO2 1 um (purchased wafer, design_target). Platform
  `lnoi_strip` (ridge etched through the LN film and the SiO2).
- Not entered (stopped on sample identity): intrinsic Q 0.9e6-3.0e6 at 976 nm (headline "up to 3e6") and > 95 % pump coupled at
  critical coupling (p.5). The paper uses two wafers (0.7 um film "to establish the polishing process", 2 um film "for the
  non-linear optical frequency conversion", p.3-4) and does not say which wafer's rings the Q values come from; the 0.7 um film
  device has no other value, so no row for it. Both values are in the component notes.
- Also not entered: sidewall roughness 4 nm (AFM, statistic not stated); Raman shift 632 cm-1 (no parameter); Fig. 3 linewidth /
  coupling-contrast curve (no printed values); coupling-chip 3 um ridge waveguides (no value); thresholds of SRS / SHG onset
  (only spectra at 3-4, 7, 13 mW).
- Fab / facility: empty. First-person fabrication; all authors at the University of Freiburg, two also at Fraunhofer IPM, site
  not stated (dual affiliations). NANOLN = LNOI wafer supplier (note).
- Judgment calls: (1) one `frequency_converter.other` row for the cascaded processes (the efficiency counts all visible light);
  (2) text 4 mW vs Fig. 4 3 mW for the first spectrum (noted); (3) the 7 um / 200 um ring dimensions are taken as applying to the
  2 um film device (the process section states them for "our" rings in general).

## Coordinator questions

1. wolf2017 Q 0.9e6-3.0e6 (p.5): keep out (two wafers, sample identity not stated) or enter on the 2 um film row? Recommendation:
   keep out, as distilled; the nonlinear setup is shared with the Q setup but the paper never ties them.
2. kono2007 Table 1 radii 3 / 4 / 5 um as separate design rows with only the nonreciprocal shift: keep (recommended; one row per
   designed disk, each with a printed performance value) or fold into the R_D 2 um notes?

## Registry gaps (skipped value + locator + proposed definition)

- `radius_um` / `gap_nm` on nonreciprocal and frequency_converter: kono2007 R_D 1-5 um and gaps 0.31 / 0.24 / 0.157 / 0.06 um
  (p.8, p.11); wolf2017 ring diameter 200 um (p.4). Proposal: allow radius_um and gap_nm on nonreciprocal and frequency_converter
  (ring / disk radius and bus-resonator gap, as for resonator).
- `roundtrip_loss_db` on nonreciprocal: kono2007 radiation loss per circulation 8.09e-4 dB (R_D 2 um, Table 1 p.8).
- Converter bandwidth: turner2008 conversion span > 30 nm (signal detuning range with measurable conversion, p.5). Proposal:
  `conversion_bw_nm` (frequency_converter) = signal / pump detuning span over which conversion is observed or stays within a
  stated level (criterion in condition).
- Nonlinear susceptibility: xiong2011a chi(2) 16 +/- 7 pm/V (p.9). Proposal: `chi2_pm_per_v` (frequency_converter, extraction
  method in condition) - deferred unless more rows appear (bruch2018 6.2 pm/V is a second example).

## Missing orgs

None needed: no fab statement names an org in this batch; the only facility (Cornell NanoScale Facility) is in the registry.
