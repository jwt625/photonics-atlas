# lit_575 batch report

Papers: lit:hammond2022a, lit:zhang2017h, lit:khan2020, lit:shin2018. verified_on 2026-12-11. Dry run
(`merge_component_staging.py data/_staging/components/lit_575 --dry-run`): +18 components, +108 metrics, +0 attributes,
0 errors (the five warnings are on rows of other batches).

Page-1 titles match the source rows for all four papers. khan2020 is the arXiv v1 preprint (2020-01-21) of the listed
APL Photonics paper; distilled as cached, noted on every khan2020 component row. zhang2017h page 1 carries the
journal's "Corrected: 22 Aug 2017" stamp (the corrected article itself, not an erratum). shin2018 pages 3-6 have an
interleaved two-column text layer: all values were read from the page renders (page_03-06.png); page 7 text is clean.

## lit:shin2018 (1 component, 17 metric rows)

`cmp_lit_shin2018_dfb_laser` (laser.heterogeneous, platform other as for the merged heterogeneous III-V/Si DFB rows,
fabricated, fab `org_samsung_electronics` borderline).

- Measured (text): 7 mW front-side on-chip power and 8 % WPE at 70 C, about 50 mA (p.5, p.7); SMSR > 45 dB over
  20-180 mA at 25 C (p.5, p.7).
- Derived: dlambda/dP 9.5147 pm/mW and dlambda/dT 107.5 pm/K (printed Fig. 4 fit slopes, unit conversions); thermal
  resistance 88.5 K/W = ratio of the two printed slopes (merged precedent: ratio of two own measured slopes is derived).
- Figure reads (extracted_from_figure): lasing peak 1330.3-1336.4 nm (Fig. 3(b)); threshold about 18 mA (Fig. 2(a));
  maximum power about 34 / 19 / 12.5 mW at 25 / 55 / 70 C (Fig. 2(a)); peak WPE about 12.1 / 10.8 % at 25 / 55 C
  (Fig. 2(b)).
- Simulated: MQW and rib confinement factors about 5 % and 55 % (design, O band inferred).
- Geometry: active length 210 um, SPE Si layer 350 nm (design_target).

Not entered: the printed length-normalized thermal impedance 2.03 (K/W)*cm and the simulated 1.14 (K/W)*cm of a
100 um-thinned substrate (no parameter; registry gap 1); Fig. 4(c) model Pmax / WPEmax at 70 C for SOI, SOI + thermal
shunt, bulk-Si and thinned bulk-Si, and the "52 % (1.8 dB) higher Pmax, 13 % higher WPEmax than SOI" model comparison
(hypothetical platform variants from a semi-heuristic model whose material parameters come partly from literature;
relative values only); grating couplers (no loss value printed; "most conservative coupler loss" applied but not
stated); 10 um mode converter (geometry only, not a row); waveguide / grating coupler / modulator / photodiode of the
platform cited from the authors' earlier work (refs. 2-4, 26, 27).

Judgment calls: output power and WPE `measured` at ref_plane `on_chip`: the coupler correction comes from a stated
dedicated test-structure measurement (value not printed, noted). The 88.5 K/W check: 2.03 / 88.5 = 0.0229 cm matches
210 um + 2 x 10 um mode converters; the paper does not state its normalization length (noted). Fab: "formed by our
proprietary solid phase epitaxy (SPE) process" (p.3) is a first-person own-process statement for the Si layer, all
authors at Samsung Electronics; bonding / III-V processing site not stated, marked borderline in notes. No facility.

## lit:khan2020 (4 components, 29 metric rows)

- `cmp_lit_khan2020_capped_fiber_fork_coupler` and `cmp_lit_khan2020_capped_fiber_taper_coupler`
  (fiber_chip_coupler.other: tapered-fiber interface; platform sin; fab NIST borderline).
  - Fork: 1.1 dB best per coupler and 90 nm 3-dB bandwidth (scope `loopback_half`, method loopback, `derived`: the
    paper halves the propagation-corrected two-coupler transmission); packaged 1.3 dB (scope unspecified, measured);
    Fig. 6 mean loss at 30 / 45 / 60 / 120 s SU8 exposure 2.93 / 1.49 / 1.84 / 4.59 dB (extracted, std in notes).
  - Taper: 1.4 dB best per coupler (loopback_half, derived); 1-dB bandwidth > 100 nm (derived); 3-dB bandwidth
    > 250 nm (`author_estimate`: extrapolated beyond the measurement range); Fig. 6 means 3.29 / 1.67 / 1.76 / 3.48 dB;
    EME-simulated coupling efficiency about 99 % at the optimum 100 um SU8 cap (Fig. 1(d), simulated); simulation
    taper geometry 300 nm tip, 1.5 um end, 300 um length (design_target, noted as simulation geometry).
  - Both: SiN 220 nm, 1.7 um BOx trench (design_target).
- `cmp_lit_khan2020_sin_waveguide` (waveguide_platform.straight, sin): cutback minimum about 4.1 dB/cm near 1567 nm
  and 4.1-7.9 dB/cm over 1510-1640 nm (Fig. 5(a) reads of dB per 1.8 mm / 0.18 cm); ring-derived about 5.6 dB/cm
  (`author_estimate`: Q and ng not printed).
- `cmp_lit_khan2020_sin_ring_r250` (resonator.ring, test structure): extinction > 30 dB as printed, FSR about
  0.815 nm (Fig. 5(b) peak spacing), R 250 um.

Not entered: 4 K test (about 5 dB loss increase from lateral misalignment on most trials, p.6; no offset value);
Fig. 5(c) Lorentzian (no Q printed); Fig. 6 standard deviations as separate rows (kept in notes); 97 % suspended-
waveguide coupling (cited, ref. 10); grating-coupler values in the introduction (cited).

Judgment calls: (1) wavelength of the 1.1 / 1.4 dB minima read at the Fig. 5(d) corrected-curve peaks (1570 / 1565
nm, `wavelength_inferred`); the text says the setup was normalized for 1460-1510 nm while Fig. 5 spans 1510-1640 nm
(conflict noted). (2) The ring's "> 30 dB extinction" does not match Fig. 5(b) (thru port flat near -13 dB, drop-port
peaks about 19 dB above the floor); entered as printed with the conflict in notes; the auditor may prefer to drop it.
(3) Fab NIST on the two coupler rows only: "In this work we extend this fabrication to include a sub-wavelength polymer
cladding" (p.3) is first-person, all authors at NIST; SiN waveguide / ring rows have only a passive deposition
sentence (fab empty). IARPA SuperCables is a funding program, not a facility. No facility.

## lit:zhang2017h (7 components, 41 metric rows)

Simulation-only paper (Lumerical FDTD); all rows `design`, platform soi (220 nm Si on 2 um silica, p.4), polarization
te (p.7), fab empty.

- `cmp_lit_zhang2017h_flat_lens_10um` (micro_optics.metalens): 89.7 % transmission at 1550 nm, focal length 16 um,
  focus width about 2 um (simulated); 10 um waveguide, 0.5 um lens thickness.
- Lens-assisted tapers (waveguide_platform.other, lens-taper precedent acoleyen2011b), 10 um -> 0.5 um, one row per
  design: rectangular slits L 21.5 um (87.3 % at 1550; 86.5-88.5 % over 1520-1580 nm from Fig. 9), no-lens reference
  L 21.5 um (about 70 %), circular holes L 21.5 um (about 94 %; 92.5-94.2 % over the band; hole diameters 10-460 nm
  from Fig. 10(a)), triangular (89.5-92.5 %) and rhombic (85.5-88.8 %) slits L 21.5 um (Fig. 9 only), and L 22.5 um
  (95.4 % best of the length sweep; > 90 % over 1520-1580 nm from the summary).

Not entered: two-focus lens (field map only, Fig. 5; no value, not a row); lens focal length in the taper about 12 um
+/- 2 um over the band (Fig. 8; focal_length_um not allowed for waveguide_platform, registry gap 4); lens cell period
500 nm (no period parameter for micro_optics, registry gap 5); filling factors / effective indices / phase per cell
(Fig. 3); Fig. 6 focal-position and transmission vs lens thickness (described in notes, no single value); length-sweep
statements "> 93 % for 21.5-25.5 um" and "> 90 % within about 6 um of the optimum" (several sibling lengths; in
notes); comparison values of refs. 19-25 (cited).

Judgment calls: Fig. 11 render puts the highest points near 23.5 and 25.5 um (about 95 %), while the text names
22.5 um for 95.4 %; entered as printed with the conflict in notes; the Fig. 11 slit shape is not stated. Figure reads
of simulated curves keep basis simulated with reading uncertainty in notes; the hole-diameter range is a design
dimension read off a plot (`extracted_from_figure`).

## lit:hammond2022a (6 components, 21 metric rows)

Method paper (Meep adjoint topology optimization); all rows `design`, fab empty.

- `cmp_lit_hammond2022a_3way_splitter_mls60` / `_mls90` / `_mls120` / `_mls150` (splitter.other, 2D, platform empty):
  each excess loss <= 0.27 dB (printed <= 6 % insertion loss averaged over 1.5-1.6 um, converted, simulated), minimum
  length-scale constraint (min_feature_rule_nm), 3 x 3 um design region (footprint_um2 9).
- `cmp_lit_hammond2022a_pol_splitter` (polarization.pbs, soi; SOI + polysilicon design layers): IL TE 1.0-1.2 dB, TM
  1.4-1.7 dB, crosstalk TE 21-27.5 dB, TM 20-32 dB over 1.5-1.6 um (Fig. 5(b) reads, simulated); footprint 25 um2.
  process_name records the cited foundry stack (ref. 55), fab empty.
- `cmp_lit_hammond2022a_metalens` (micro_optics.metalens, platform empty: material not stated): transmission
  efficiency 51.6-54.1 % over 1.53-1.58 um (Fig. 7(d)), focal length 30 um, aperture radius 15 um (derived from the
  30 um diameter), thickness 2 um.

Not entered: polarization-splitter return loss (|S11|2 < about -20 dB TE, < about -23 dB TM; back_reflection_db not
allowed for polarization, registry gap 2); metalens Strehl ratio 0.17-0.275 and NA 0.5 (no parameter, registry gap 3);
splitter "<= 2 % variation in splitting ratio" (variation measure not defined); per-port transmission curves of
Fig. 3(b) (covered by the printed bound); computational benchmarks (cores, run times, scaling).

Judgment calls: the 2D splitters get platform empty (no stack stated; "silicon-photonic" only); four rows because the
four designs differ (minimum length scale), each with the bound the paper states for every design. PACE (Georgia Tech
computing) is a compute resource, not a facility.

## Missing fab / facility orgs

None: org_samsung_electronics and org_national_institute_of_standards_and_technology exist in the registry; no
facility is acknowledged in any of the four papers.

## Registry gaps

1. `thermal_impedance_k_cm_per_w` (unit (K/W)*cm, laser): length-normalized thermal impedance Zt x L. shin2018 2.03
   measured-derived (p.6 Sec. 5) and 1.14 simulated for a 100 um-thinned substrate (p.7). Definition: thermal
   impedance multiplied by the device length the paper uses for normalization (length in condition).
2. Widen `back_reflection_db` (or a `return_loss_db`) to polarization: hammond2022a polarization splitter |S11|2
   about -20 dB (TE) / -23 dB (TM) worst over 1.5-1.6 um (p.12 Fig. 5(b)).
3. `strehl_ratio` (unit 1, micro_optics / free_space_emitter) and `numerical_aperture` (unit 1, micro_optics):
   hammond2022a metalens Strehl 0.17-0.275 over 1.53-1.58 um (p.14 Fig. 7(d)), NA 0.5 (p.12 Sec. 4.2).
4. Widen `focal_length_um` to waveguide_platform (lens-assisted tapers): zhang2017h about 12 um +/- 2 um over the band
   (p.8 Fig. 8).
5. Widen `period_nm` or `subwavelength_period_nm` to micro_optics: zhang2017h lens cell period 500 nm (p.5).
