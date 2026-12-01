# lit_353 batch report

Distilled 2026-11-30. Papers: lit:fortier2011, lit:ghosh2013, lit:jankowski2021. Result: 5 components, 35 metric rows.
`merge_component_staging.py data/_staging/components/lit_353 --dry-run`: +5 components, +35 metrics, 0 errors (the two
warnings printed are on rows of other batches).

## lit:jankowski2021 (2 components, 20 metrics)

Source identity: the cached text is the arXiv v2 full paper "Quasi-static Optical Parametric Amplification" (compiled
2022-04-05); the source row's DOI is the NLO 2021 conference paper of the same authors. Kept and distilled per the
coordinator's instruction; noted in both component rows.

- `cmp_lit_jankowski2021_ppln_opa_6mm` (amplifier.parametric, lnoi_rib): 15 metrics. Gain 71 dB and 118 dB/cm
  (unsaturated, 4 pJ in-coupled), 88 dB and > 146 dB/cm (saturated, 18 pJ, authors' definition), all `derived`
  (OPG model extraction / authors' arithmetic, D80a, ledezma2022 precedent); gain bandwidth 1000 nm (1700-2700 nm OPG
  span, derived) and 900 nm (simulated > 50 dB at 1 pJ); conversion efficiency 15 % and signal pulse energy 2 pJ
  (`author_estimate`: in-waveguide values rest on the estimated 30 % collection efficiency); simulated GVD 6 / 80
  ps2/km (signal / pump); geometry (top width 1850 nm, etch 340 nm, film 700 nm, slab 360 nm derived, length 6000 um).
- `cmp_lit_jankowski2021_facet_objective` (fiber_chip_coupler.edge, lnoi_rib; hamrouni2024 precedent): input coupling
  2.2 % (measured, method not described), output collection 30 % (author_estimate, origin not stated), facet
  cross-section geometry.
- Not entered: poling period 5.12 um (registry gap below); simulated GVM ~5 fs/mm; fitted 35.5 dB/sqrt(pJ) vs
  predicted 55 dB/sqrt(pJ); OPG onset 60 fJ (detection-limited); pump depletion > 10 % / > 60 %; supercontinuum
  900-2900 nm (excluded from comb_span_nm); model-fit values (41 % TE00 coupling, 16 % clamp, 55 % depletion, TE20
  SHG period 4.99 um); saturated-OPG energy estimates 10 pJ / 5 pJ; tapered-coupler > 90 % (cited, ref. [18]).
- Fab / facility: fab org_stanford_university + org_harvard_university (acknowledgment names where poling and where
  patterning / dry etching were performed, D448); facilities SNF, SNSF, Cell Sciences Imaging Facility, Harvard CNS
  (all in the registry).
- Missing org: "Disco Hi-Tec America, Inc." (p.7 Acknowledgments, "Facet preparation was done by"), fab role on the
  facet row (and arguably the waveguide row). Registry has only `org_disco` (DISCO, JP parent); no alias for the US
  subsidiary, so not entered.

## lit:ghosh2013 (2 components, 11 metrics)

- `cmp_lit_ghosh2013_te_mzi_isolator` (nonreciprocal.isolator, soi): isolation 32 dB at 1540.5 nm (measured, best),
  insertion loss 22 dB at the maximum-isolation point (scope `unspecified`: grating couplers included or not is not
  stated; Fig. 6 forward peak near -23 dB), NRPS length 11440 um (4 x 2.86 mm, derived), footprint about 1.2e6 um2
  (6 mm x 0.2 mm, derived), NRPS overlay width 600 nm, Si 380 nm, BOX 2 um (design_target).
- `cmp_lit_ghosh2013_poly_si_overlay_rotator` (polarization.psr per D404, soi, row_kind fabricated per D80e: SEM of the
  fabricated rotator in Fig. 4(a), simulated values only): TE -> TM conversion about 84 % at 1540 nm (Fig. 5(a)) and
  73-87 % over 1510-1610 nm (Fig. 5(d)), both `simulated`, read +/- 2 %; c-Si width 400 nm, thickness 220 nm.
- Not entered: NRPS 0.27 rad/mm calculated from the measured spectra and simulated NRPS vs BCB thickness (no NRPS
  parameter); BCB 50-60 nm (inferred from the NRPS, in core_material); Faraday rotation 4500 deg/cm (simulation input);
  "scattering losses in the poly Si (20 dB/cm) and in the Ce:YIG (30 dB/cm)" (p.8; material vs modal loss and origin
  not stated, note only); nonreciprocal wavelength shift (not printed; Fig. 6 minima in notes only); Table 1 rows of
  other works (cited, rule 3); geometry-only parts without performance (rule 9): 220 -> 380 nm spot-size converter
  (taper 40 um, tip 100 nm), 1x2 MMI (6.64 x 2.8 um, output offset 820 nm, 600 nm ports), 30 um linear tapers
  600 -> 280 nm; TE grating couplers (cited design, no values). Rotator L_PR = 15 um / FF 0.8 / W 280 nm are the
  simulation parameters (implemented values not stated separately): conditions only, no geometry rows.
- Fab / facility: none. The SOI circuit "is fabricated in a CMOS pilot line with 193 nm DUV lithography" (no org named,
  D80b / D433; ghosh2012a precedent); process_name left empty (generic wording, as ghosh2012a). Acknowledgment thanks
  individuals only.
- Missing orgs: none.

## lit:fortier2011 (1 component, 4 metrics)

`garbled_text_layer` (pages 12-13, references; symbol substitutions such as mu / ohm elsewhere): all values come from
clean passages of the Methods (p.9-10), main text (p.5) and supplement (p.21).

- `cmp_lit_fortier2011_ingaas_pin_pd` (photodetector.other, platform empty): responsivity 0.34 A/W at 900 nm (p.9)
  and 0.35 A/W at 980 nm (Supp. p.21), both `author_estimate` (origin not stated, the two statements differ); RF output
  power about -8 dBm at 10 GHz with 4 mA / ~12 mW, +9 V (measured); 12 GHz bandwidth rating (`specification`, 3-dB
  criterion not stated; acknowledgment says "10 GHz InGaAs photodiodes").
- Not entered: everything else is the system of bulk 1 GHz Ti:sapphire ring-laser combs and CW lasers locked to ULE
  Fabry-Perot cavities (finesse 200,000 / 300,000), out of scope (D411); oscillator-level phase noise (-104 dBc/Hz at
  1 Hz, -157 dBc/Hz floor), 760 as integrated jitter, 8e-16 instability (system metrics of the bulk combs); calculated
  shot-noise floor; photodiode diameter 60 um and InP cap 0.3 um (no parameter, in core_material); supplement scaling
  estimates and cited high-power photodiodes ([S7], [S8]).
- Fab: org_discovery_semiconductors (acknowledgment: Discovery Semiconductor provided the photodiodes; vendor of the
  supplied device, rule 12).
- Missing alias: "Discovery Semiconductor" (singular, p.11 Acknowledgments) for `org_discovery_semiconductors`; used the
  existing id since only the plural "s" differs.

## Judgment calls for the auditor

1. fortier2011 photodiode row at all (rule 13): entered as the optical-to-microwave converter of the demonstrated
   oscillator, not as a setup instrument; if ruled setup equipment, delete the row (paper then has 0 rows, like
   ludlow2015 D818).
2. fortier2011 basis split: responsivities `author_estimate` (origin unstated) vs the "12-GHz" rating `specification`;
   bw3db_ghz entered although the 3-dB criterion is not printed.
3. jankowski2021 71 dB / 88 dB gains `derived` (model extraction, ledezma2022 m3) rather than `measured`; the
   gain-per-length rows inherit it.
4. jankowski2021 wavelength on the saturated gain rows: 2090 nm inferred (design signal centre); the unsaturated rows
   use the printed 1700-2700 nm span.
5. jankowski2021 facet row: one row for input and output facets (same design, two operating points); collection 30 %
   wavelength inferred as 2090 nm though it is applied to all collected outputs.
6. jankowski2021 fab: Stanford + Harvard from the acknowledgment's place statements (D448); Disco Hi-Tec America facet
   preparation not entered (org missing).
7. ghosh2013 rotator as a row with simulated-only values (D80e) and polarization_conversion_efficiency_pct read from
   Fig. 5 ("normalized efficiency").
8. ghosh2013 isolator insertion loss scope `unspecified` (Fig. 6 level suggests grating couplers are included, not
   stated).

## Registry gaps

- `poling_period_um` not allowed for `amplifier` (jankowski2021: 5.12 um, p.3 Sec. 2, design). Proposed: allow
  poling_period_um for amplifier (parametric amplifiers in PPLN), same definition.
- Nonreciprocal phase shift (rad/mm) for `nonreciprocal` (ghosh2013: 0.27 rad/mm calculated from measured spectra, p.7
  Sec. 4; ghosh2012a precedent 0.987 rad/mm). Proposed `nrps_rad_per_mm`: nonreciprocal phase shift per unit length of
  the magneto-optic section, mode and field in condition.
- Photodiode active-area diameter (fortier2011: 60 um, p.9). Proposed `pd_diameter_um` (photodetector, geometry):
  diameter of a circular surface-illuminated detector mesa / active area.
- Group-velocity mismatch (jankowski2021: ~5 fs/mm simulated, p.3; hamrouni2024 6 fs/mm precedent). Proposed
  `gvm_fs_per_mm` (frequency_converter, amplifier): group-velocity mismatch between the stated waves.
