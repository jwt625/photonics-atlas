# lit_473 batch report

Distilled 2026-12-06. Papers: lit:ma2017a, lit:nagy2019, lit:liu2004b, lit:mishra2022. Totals: 10 components, 55 metric
rows, 0 attributes. `merge_component_staging.py data/_staging/components/lit_473 --dry-run`: errors 0 (the 3 warnings
are on rows already merged from other batches). Page-1 titles match the source rows for all four papers; none is a
correction or another paper. All four papers were selected as benchmark-table citations; only values each paper
reports as its own were entered.

## lit:ma2017a (3 components, 14 metrics)

- `cmp_lit_ma2017a_ring_r10` resonator.ring (9): q_loaded 9.2e4 at 1550 nm, linewidth 2.1 GHz (measured, p.4);
  linewidth 0.03 nm (p.5, kept as printed with a note: it disagrees with the 2.1 GHz / ~0.017 nm of p.4); q_intrinsic
  ~9e5 (author_estimate: computed from the test-site loss, not from the ring spectrum); photon lifetime 76 ps
  (derived from the loaded Q); R 10 um, width 650 nm, height 220 nm, slab 70 nm.
- `cmp_lit_ma2017a_rib_wg_test` waveguide_platform.straight (4): ~1 dB/cm measured on test sites (method and
  wavelength not stated; 1550 nm inferred) + cross-section.
- `cmp_lit_ma2017a_lensed_fiber_facet` fiber_chip_coupler.edge (1): 3.5 dB per coupler, author_estimate ("estimated ...
  based on previous experiments", p.4; earlier measurements neither shown nor cited).
- Not entered: all photon-pair metrics (PGR coefficient 149 +/- 6 MHz/mW2, CAR 12,105 +/- 1,821 / 532 +/- 35,
  spectral brightness 1.5e8 / 1.6e8 pairs/s/GHz/mW2, heralded g2(0) 0.0053 +/- 0.021 and 0.11 +/- 0.051, Klyshko
  3-4 %, Franson visibilities 98.9 / 98.2 / 97.1 %) - no registry parameter (photon-pair metrics deferred in the
  registry decisions); listed in the ring notes. Filter losses 5.0 / 7.2 dB, SNSPD efficiencies 90 / 65 %, DLI FSR
  2.5 GHz / 25 dB extinction: setup (purchased bench parts). The 7-10 dB per-photon loss sum includes bench filters.
- Garbled page 11 (Table 1, comparison with other works) was not used; every entered value comes from the clean
  pages 3-5 (checked on the page-4 render).
- Fab / facility: none. "foundry silicon photonic process" names no org or process (process_name empty). No facility
  acknowledged. No missing orgs.
- Judgment calls: (1) 3.5 dB coupler entered as author_estimate rather than dropped under the "previously reported"
  rule: "previous experiments" is not a citation of published work. (2) linewidth_pm 30 kept despite the internal
  inconsistency with the 2.1 GHz FWHM; the auditor may prefer deleting it to notes. (3) Q_i wavelength 1550 nm marked
  inferred (taken from the loaded-Q clause of the same sentence).

## lit:nagy2019 (1 component, 10 metrics)

- `cmp_lit_nagy2019_sin_loaded_ppln_shg` frequency_converter.shg, platform lnoi_loaded_sin (10): SH peak at 1532 nm
  pump wavelength (measured, 6.00 um device); poling period 6.00 um; poled length 2 mm and total waveguide 5.8 mm;
  LN 700 nm, SiN strip width 1.3 um, BOX 1 um; film roughness < 0.5 nm RMS (measured, method not stated); simulated
  TE0 mode areas 2.1 um2 (1550 nm) and 1.3 um2 (775 nm, 1/e field cutoff).
- Not entered and why: SH power only in a.u., no efficiency or loss (Fig. 3(a)); SiN strip thickness 200 nm
  (layer2_thickness_nm / a second core thickness not allowed on frequency_converter; in core_material); domain duty
  cycle 50 % / 55 %, domain depth ~65 % (one pulse) and 100 % (two pulses), poling threshold voltage 439.5 +/- 16.5 V
  (LNOI), 436.5 +/- 13.5 V and 271.5 +/- 3.0 V (bulk), domain stability 4 months, simulated n_eff 2.00 / 2.13, LN power
  fractions 88 / 90 %, SiN index 2.16 / 2.20 (ellipsometry): no parameter on this class (registry gaps below). Bulk
  MgO:LN poling samples and the 80 um poling test electrodes have no optical metric: not rows (bulk is also out of
  scope).
- Fab org_the_ohio_state_university ("fabricated in-house" + "we report the fabrication and poling", p.2; both authors
  at OSU). No facility. No missing orgs.
- Judgment calls: (1) fab from "in-house" + first-person fabrication with a single-org author list. (2) cladding "air"
  from the Fig. 3(b) simulation label only.

## lit:liu2004b (3 components, 15 metrics)

- `cmp_lit_liu2004b_si_raman_amp_4p8cm` amplifier.other (5): net gain 2 dB at 1680 nm (derived: ~3 dB on-off minus
  0.22 dB/cm x 4.8 cm), on-off gain ~3 dB as signal_enhancement_db (measured), Fig. 6 best net gain ~2.1 dB
  (extracted_from_figure, +/- 0.1 dB), length 4.8 cm, rib width 1.52 um.
- `cmp_lit_liu2004b_si_rib_wg_4p8cm` waveguide_platform.straight (9): 0.22 dB/cm incl. bends, Fabry-Perot (measured,
  FDTD-modelled facet reflectance as model input), mode areas 1.57 (TE) / 1.41 (TM) um2 simulated, cross-section,
  400 um bend radius, length.
- `cmp_lit_liu2004b_facet_objective` fiber_chip_coupler.edge (1): ~12 % input coupling (derived from in / out power and
  the waveguide loss; split between facets not stated; wavelength 1545-1680 nm inferred).
- Not entered: on-off loss 2.85 dB off-Raman (no parameter); gr = 10.5 cm/GW (model fit; Raman efficiency not a
  registry parameter); SRS FWHM 75 GHz and the carrier lifetime are from the authors' ref. [4] (not entered as cited
  values); TPA coefficient and FCA cross section cited; modelling figures (Figs. 2-4, 5(b)) simulated carrier densities
  only.
- Fab org_intel: "we designed and produced a low-loss silicon waveguide" (p.2), all authors at Intel Corporation.
  No facility. No missing orgs.
- Judgment calls: (1) fab org_intel on the first-person "we designed and produced" with a single-company author list.
  The merged jones2005 rows (same Intel group, same geometry family) have fab empty because that paper has only a
  passive fabrication sentence; please confirm "produced" counts as an explicit fabrication statement. (2) 12 %
  coupling basis derived (explicit arithmetic described, implicit symmetric-facet split); author_estimate would be the
  alternative. (3) Raman amplifier and waveguide as two rows of one physical device (one row per class, as jones2005).

## lit:mishra2022 (3 components, 16 metrics)

- `cmp_lit_mishra2022_lnos_dfg_wg1` frequency_converter.sfg_dfg, platform lnos_rib (10): normalized DFG efficiency
  102 %/W/cm2 (+/- 8, derived from detected powers and own collection efficiencies, 185 C) and 167 %/W/cm2 simulated;
  idler center ~3.4 um (185 C); idler range 2.8-3.8 um in one waveguide (tuning_range_nm 1000, derived); phase-matching
  temperature tuning > 10 nm/C (thermal_drift_pm_per_k > 10000, derived); poling period 7.957 um; ~5 mm; design film
  ~940 nm, top width ~3670 nm, etch ~670 nm.
- `cmp_lit_mishra2022_facet_input` fiber_chip_coupler.edge (3): input coupling ~1-2 % (author_estimate, no method),
  500 nm tip width, 30 um taper.
- `cmp_lit_mishra2022_facet_output` fiber_chip_coupler.edge (3): output collection ~25 % (1 um), ~33 % (1.5 um band),
  ~40 % (3 um band), measured (printed with +/- uncertainties, calibration method not stated; scope per_facet including
  the reflective objective).
- Text layer lost most Greek letters and many numbers (not flagged garbled); every value was read from the page
  renders (pages 2-4). Page 1 has no render; the abstract's lost numbers were not needed (all restated on pages 2-4).
- Not entered: DFG FWHM ~18.5 THz (~700 nm) and > 1 um / 26.5 THz between sinc zeros (no bandwidth parameter on
  frequency_converter); effective period 7.954 um (fit) and -12 nm shift; simulated GVM; ~25 % water-absorption peak
  difference; waveguide 3 transfer function (shape only); the "2.6-4 um and possibly wider" tuning claim (no measured
  range shown); ~5x / 1-2 orders comparisons with other works.
- Fab org_stanford_university, facilities org_stanford_nanofabrication_facility, org_stanford_nano_shared_facilities,
  org_cell_sciences_imaging_facility ("Devices were fabricated at ...", p.5), as the merged hamrouni2024 rows of the
  same group. Authors also at NTT Research (not fab). No missing orgs.
- Cached text is arXiv v2 of the Optics Express paper (same title and authors); journal version unread.
- Judgment calls: (1) 102 %/W/cm2 basis derived (on-chip powers de-embedded with own collection efficiencies) versus
  measured; wavelength_nm 1064 (pump) as in the hwang2023 row, idler of the peak not printed. (2) output collection
  efficiencies as measured fiber_chip_coupler rows (they include the objective); alternative is notes only.
  (3) input and output facets split into two rows because only the input taper geometry is stated.

## Registry gaps (skipped value + locator, proposed definition)

- Photon-pair source metrics on resonator (ma2017a p.5-9): `pair_generation_coefficient_mhz_per_mw2` (on-chip PGR /
  P^2), `car` (coincidences-to-accidentals ratio, max and condition), `heralded_g2_0`, `heralding_efficiency_pct`,
  `two_photon_visibility_pct`. Previously deferred; ma2017a adds one more paper with all five.
- Frequency-converter acceptance bandwidth (mishra2022 p.3, Fig. 3(c)): `pm_bandwidth_fwhm_nm` / `_thz` - FWHM of the
  measured phase-matching (transfer) function of the stated wave.
- Periodic-poling quality on frequency_converter (nagy2019 p.4, p.8): `poling_duty_cycle_pct` (inverted-domain
  fraction), `domain_depth_pct` (inverted depth / film thickness), `poling_threshold_voltage_v` (with gap in condition).
- effective_index and confinement_factor_pct on frequency_converter (nagy2019 p.6-7: 2.00 / 2.13, 88 / 90 %).
- Raman gain coefficient on amplifier (liu2004b p.7-8, gr 10.5 cm/GW, model fit) - previously rejected as "not
  confirmed"; now two Intel papers (jones2005 9.5 cm/GW, liu2004b 10.5 cm/GW).
- Probe on-off loss from pump-induced free-carrier absorption on amplifier (liu2004b p.7, ~2.85 dB).

## Privacy / notes check

No e-mail or postal addresses copied; notes grep for decision ids, rule numbers, batch ids and component ids: 0 hits.
