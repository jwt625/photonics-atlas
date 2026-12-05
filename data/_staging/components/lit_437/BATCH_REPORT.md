# lit_437 batch report

Distilled 2026-12-04. Papers: lit:kimble2008, lit:qiu2023, lit:block2014, lit:luo2019a, lit:kuo2006. Totals: 11
components / 65 metric rows / 0 attribute rows (no modulator). `merge_component_staging.py
data/_staging/components/lit_437 --dry-run`: 0 errors, no warnings on this batch (the three remaining warnings are
pre-existing merged rows of other papers). Page-1 titles checked against the source rows: all five cached texts are
their papers (kimble2008 = arXiv 0806.4195 of the Nature paper; luo2019a = arXiv 1809.06476v1 of the LPR paper;
qiu2023 = arXiv 2312.07203v2, which is the source row itself). No existing component rows for these sources. No text is
`garbled_text_layer`; qiu2023 and luo2019a plot values were read from the vector paths of the PDF figures (axis
calibrated on the tick labels) and checked against the page renders.

## kimble2008 (0 components / 0 metrics)

Perspective / review (Nature 2008). Every experimental value is credited to cited work: Fig. 2(b) Fabry-Perot cavity
(l = 10 um, finesse ~5e5, ref. [15]), Fig. 2(c) critical photon numbers (refs. [43]-[45], with projections), Fig. 3
ensemble entanglement (refs. [75], [93]), readout efficiencies 74 % / 84 % (refs. [86], [90]). The devices are also bulk
mirror cavities and atomic ensembles (outside the chip-scale scope). Nothing entered.

## qiu2023 (4 components / 31 metrics)

- `cmp_lit_qiu2023_sin_ring_sicl4_clad` `resonator.ring`, `sin`: < 2.5 dB/m (0.025 dB/cm, lt) at 1550-1620 nm after a
  1 h 500 C anneal (text, author_estimate); Fig. 3(d) reads 4.46 / 10.06 dB/m (as deposited, 1550 / 1310 nm), 6.56 dB/m
  (annealed, 1310 nm); Fig. 3(e) 9.95 dB/m at 1380 nm (as deposited); FSR 50 GHz (design statement, author_estimate);
  ~23 % top-cladding intensity fraction (simulated); 5 um x 200 nm core, > 7.2 um wet oxide, ~1.85 um cladding.
- `cmp_lit_qiu2023_sin_ring_sih4_clad` `resonator.ring`: 200 dB/m OH peak at 1380 nm (text, 2.0 dB/cm approx,
  author_estimate); Fig. 3(d) reads 7.94 / 14.8 dB/m at 1550 / 1310 nm; 1.77 um cladding.
- `cmp_lit_qiu2023_sin_ring_lpcvd_ref` `resonator.ring`: 1200 C-annealed LPCVD reference, Fig. 3(d) reads 2.28 / 2.23
  dB/m at 1550 / 1310 nm; cladding 3 um (1 + 2 um, derived).
- `cmp_lit_qiu2023_lnoi_ring_sicl4_clad` `resonator.ring`, `lnoi_rib`: kappa_0/2pi 31.9 MHz at 193.06 THz
  (1552.84 nm, typical, author_estimate); Fig. 4(c) reads 8.7 / 9.13 dB/m (as deposited / annealed, 1550 nm) and
  6.96 / 6.03 dB/m (1310 nm); FSR 80 GHz (design statement); 600 nm z-cut film, 400 nm etch, 200 nm slab, 4.7 um BOX,
  1.7 um cladding.
- Not entered: Fig. 3(c) wafer map of median intrinsic linewidths 15-20 MHz on nine fields (the caption says "a
  cladded 4-inch wafer" without the cladding type or anneal state; the values, ~2.3 dB/m equivalent, fit the annealed
  SiCl4 or the LPCVD reference rather than the as-deposited film; ambiguous sample, withheld); estimated film material
  loss < 9 dB/m above the LPCVD process at 1550 nm (a film property, no component parameter); index increase 0.01 vs
  thermal SiO2 at 632.8 nm (difference only; Fig. 2(d) ellipsometry curves not read: `refractive_index` is not allowed
  on resonator); < 0.25 nm rms top-surface roughness after 1.8 um (AFM sample not identified as one of the rings; 1.8 vs
  1.85 um); deposition rate, stress, gap fill, FTIR / XRF data (process / film data); Fig. 3(b) typical resonances (no
  printed linewidth); comparison with the uncladded LN devices of ref. [35] (cited).
- Fab `org_epfl` (author contributions name EPFL fabricators of the Si3N4 and LNOI devices, p.6) and facility
  `org_center_of_micronanotechnology` (acknowledgment "samples were fabricated in the EPFL ... CMi", p.6), as in the
  merged EPFL CMi rows. Wafer supplier NanoLN in notes. Deposition tool (Oxford Instruments PlasmaPro 100) is equipment,
  not a row.

## block2014 (0 components / 0 metrics)

Materials paper: sputtered YIG seed layers (7.5-45 nm, RTA) and Bi:YIG / Ce:YIG films on Si and MgO characterized by
XRD, EBSD, AFM, VSM, Faraday rotation (Bi:YIG 1700 deg/cm, Ce:YIG 3700 deg/cm at 1550 nm, 2400 Oe) and ellipsometric
absorption (7.5 % at 1250 nm, "7.9 dB/mm" in the YIG-Ce:YIG bilayer). No waveguide, isolator or other integrated
component is fabricated or measured; film absorption is a material property (the `absorption_loss_db_per_cm`
definition excludes film / bulk absorption coefficients) and Faraday rotation has no parameter. Nothing entered.
Facilities named (not needed without rows): University of Minnesota Characterization Facility and Minnesota
Nanofabrication Center (acknowledgment, p.8).

## luo2019a (4 components / 23 metrics)

- `cmp_lit_luo2019a_tio2_ln_shg_l2p35mm` `frequency_converter.shg`, `lnoi_loaded_oxide`: 36.0 %/W on-chip (1546.10 nm
  pump, derived: fit of own data, referred to the chip by the authors), 650 %/W/cm2 (derived), theoretical 2900
  %/W/cm2 and eta L^2 = 160 %/W (simulated), ~73.5 %/W with losses (author_estimate: assumed SH loss), phase-matched pump
  1546.10 nm and SH 773.05 nm (measured), 12.5 dB fiber-to-fiber (measured), A_eff 2.24 um2 (simulated), geometry
  (L ~2.35 mm, top width ~1020 nm, 300 nm LN, 200 nm etch, 100 nm slab, 75 deg, 2 um BOX; design).
- `cmp_lit_luo2019a_tio2_ln_ring_r100` `resonator.ring`: Q0 1.3e5 and 3.2 dB/cm (author_estimate: single-resonance fit,
  regime not shown), FSR 1.59 nm (measured), R 100 um.
- `cmp_lit_luo2019a_cleaved_facet_lensed_fiber` `fiber_chip_coupler.edge`: 5.9 dB per facet (derived from 12.5 dB and
  the ring-derived 3.2 dB/cm).
- `cmp_lit_luo2019a_mono_ln_shg_design` `frequency_converter.shg`, `row_kind: design`: monolithic LN comparison, 43
  %/W/cm2 (simulated), phase-matched width ~960 nm.
- Not entered: assumed SH loss ~12.8 dB/cm (an assumption); mode overlap factor 0.66 (simulated, no parameter);
  d33 = 27 pm/V (material constant); TiO2 film index 2.137 / 2.186 at 1550 / 775 nm (authors' measurement; in
  core_material only, `refractive_index` not allowed on frequency_converter / resonator); TiO2 thickness 220 nm
  (`layer2_thickness_nm` not allowed on frequency_converter; in core_material); thin-film PPLN / RPE PPLN curves of
  Fig. 2(e) (cited refs. [28], [38]).
- Fab `org_university_of_rochester` ("we performed device fabrication", p.5; all authors at Rochester); facilities
  `org_cornell_nanoscale_facility`, `org_cornell_center_for_materials_research` ("performed in part at", p.7). Wafer
  NANOLN in notes.

## kuo2006 (3 components / 11 metrics)

Same group, rib design and wording as the merged rong2006 rows (the authors' 10 Gb/s paper, ref. [25]); rows built in
the same pattern.

- `cmp_lit_kuo2006_fwm_l8cm` `frequency_converter.other`, `soi_rib`: CE -8.6 dB at 450 mW coupled pump and -25 V ->
  13.8 % (derived, best); open circuit -11.5 dB -> 7.08 % and 0 V -10.3 dB -> 9.33 % (derived from the printed 2.9 / 1.7
  dB improvements); length 8 cm.
- `cmp_lit_kuo2006_pin_rib_wg_w1p5` `waveguide_platform.straight`: 0.4 dB/cm (Fabry-Perot, measured, C band inferred),
  W 1.5 um, H 1.55 um, etch 0.7 um, slab 0.85 um (derived), bend radius 400 um.
- `cmp_lit_kuo2006_lensed_fiber_facet` `fiber_chip_coupler.edge`: 4 dB per facet (measured, C band inferred).
- Not entered: 40 Gb/s conversion with open eyes (`data_rate_gbps` not allowed on frequency_converter; notes);
  carrier-to-sideband ratio ~22 dB; CE-vs-pump slope ~2 / ~1.4 (no parameter); conversion bandwidth ~7 nm (estimated
  from the earlier 4.8 cm measurement of ref. [25], cited); intensity "28 W/cm2" (unit as printed is implausible, not
  entered).
- Fab empty: passive "are fabricated" (p.3); the acknowledgment thanks four named people for assistance in device
  fabrication without naming an org; all authors at Intel (same handling as rong2006). No facility.

## Judgment calls for the auditor

1. qiu2023 losses and kappa_0 `author_estimate` (single-Lorentzian intrinsic linewidths, coupling regime not shown;
   the OVNA measures phase but the paper does not say the regime was fixed from it). Figure reads of the smoothed fit
   curves are `extracted_from_figure` with that caveat in notes. Alternative: `measured` if the auditor accepts the OVNA
   as fixing the regime.
2. qiu2023 as-deposited and annealed data on one row per cladding process (anneal state as a condition) rather than
   separate rows; the paper does not say whether the annealed Si3N4 data are the same chip (the LN sample is the same).
3. qiu2023 Fig. 3(c) wafer map withheld as ambiguous sample identity (see above).
4. qiu2023 LPCVD reference wafer entered as this paper's own measurement (plotted as data in Fig. 3(d), (e); process
   cited to ref. [32]); fab EPFL as for the other Si3N4 rows (the contributions name the Si3N4 device fabricators).
5. luo2019a platform `lnoi_loaded_oxide` for TiO2 on an etched x-cut LN rib (precedent: Ta2O5-loaded LN rows); the
   alternatives are `lnoi_rib` or `other`.
6. luo2019a 36.0 %/W `derived` (on-chip referencing by the authors) rather than `measured` (fit of own data); 5.9 dB per
   facet `derived` although its 0.75 dB propagation term comes from the author-estimate ring loss (alternative:
   `author_estimate`).
7. luo2019a monolithic-LN comparison entered as a `design` row (simulated 43 %/W/cm2); could be dropped as a
   comparison baseline rather than a proposed component.
8. kuo2006 0.4 dB/cm kept although rong2006 prints the identical value for the same rib design: kuo2006 does not cite
   it for the value and presents it as its own measurement (no figure or caption credits the earlier paper).
9. kimble2008 and block2014: 0 rows (review with cited values; films only).

## Registry gaps

- Line rate on frequency converters: kuo2006 40 Gb/s converted data (p.5, Fig. 4). Proposal: allow `data_rate_gbps`
  on `frequency_converter` ("line rate of data converted with an open eye / stated BER").
- Faraday rotation: block2014 Bi:YIG 1700 deg/cm and Ce:YIG 3700 deg/cm at 1550 nm (p.7-8) are film values with no
  component; proposal only if a magneto-optic film / waveguide table is wanted (`faraday_rotation_deg_per_cm` on
  `nonreciprocal` for waveguide-measured values).
- `refractive_index` on resonator / frequency_converter: luo2019a TiO2 2.137 / 2.186 (p.4), qiu2023 Fig. 2(d) film
  indices. Proposal: allow on any class carrying a deposited film of the component (material and method in condition).
- `layer2_thickness_nm` on frequency_converter: luo2019a TiO2 220 nm (p.3 Fig. 2).
- Mode overlap factor for nonlinear converters (luo2019a zeta = 0.66, p.4): low priority.

## Missing orgs

None for entered rows (EPFL, CMi, University of Rochester, Cornell NanoScale Facility, Cornell Center for Materials
Research are in the registry). Not needed (0-row paper): "Characterization Facility, University of Minnesota" (block2014
p.8, facility role; not in the registry) and "Minnesota Nanofabrication Center" (likely alias of
`org_university_of_minnesota_nanofabrication_center`).
