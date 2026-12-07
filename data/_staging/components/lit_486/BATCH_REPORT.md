# lit_486 batch report (distill, 2026-12-06)

Papers: lit:morsyosman2018, lit:benedikovic2019a, lit:mak2018a, lit:barwicz2014a, lit:zou2015a. Page-1 titles of all five
cached texts match their source rows. No `garbled_text_layer`; benedikovic2019a pages 3-9 have a fragmented text layer
(figure-heavy), so all values there were read from the page renders `figures/page_03.png` - `page_09.png`; mak2018a has
no cached page renders, so pages 2, 4, 6-8 and a Fig. 4(a) crop were rendered from `source.pdf` into the scratch folder;
barwicz2014a (IEEE copy, institutional stamp) numbers checked against `page_02.png`; zou2015a Fig. 3 / Fig. 6 checked on
`page_04.png` / `page_06.png`. Benedikovic Fig. 6 read from a 400-dpi crop of page 8.

Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_486 --dry-run` ->
+17 components, +195 metrics, 0 errors (the three warnings name rows of other papers already merged).

| paper | components | metrics |
|---|---|---|
| morsyosman2018 | 0 | 0 |
| benedikovic2019a | 11 | 133 |
| mak2018a | 3 | 36 |
| barwicz2014a | 2 | 7 |
| zou2015a | 1 | 19 |

## morsyosman2018 (Optics Express 2018, DSP-free coherent-lite transceiver) - 0 rows

System-level proof-of-concept (50 Gbaud DP-16QAM, 400 Gb/s over 10 km, C band) built from purchased, unnamed lab parts
plus a power-consumption estimate. Nothing is fabricated or characterized as a component.

Not entered and why:
- Commercial InP DP-IQM, "3dB bandwidth of 35 GHz", Vpi "close to 2 V" (p.8, p.13): setup transmitter of an unnamed
  vendor, values are specification-type statements, not measured by the paper; treated as setup equipment (judgment
  call (a)).
- Tunable chirped-FBG dispersion compensator (TDCM): ~80 GHz bandwidth at 170 ps/nm, ~5 dB IL (p.8): lab stand-in for
  the DSP CD compensation (the proposed system runs in the O band without it); setup equipment.
- ECL (< 100 kHz, 15.5 dBm), DFB lasers (350 kHz), 40 GHz balanced PDs, EDFA, 43 GHz RF amplifiers, RTOs: setup.
- Thermo-optic phase shifter 25 mW (ref. 30), laser threshold / slope / forward voltage (ref. 33 datasheet), DSP power
  model (ref. 31), Table 3 per-unit powers (ref. 36): cited values.
- System BER / reach / power-savings results (95 / 89 / 78 %, 3.75 / 4.4 / 7.2 W): system level, no component parameter.

## benedikovic2019a (Optics Express 2019, L-shaped SWG grating couplers) - 11 design rows / 133 metrics

Simulation-only (2D FDTD + Fourier eigenmode expansion; 3D FDTD for the reference grating); all rows `row_kind design`,
platform `soi`, fab / facility empty, 1550 nm TE.

| component_id | content |
|---|---|
| cmp_lit_benedikovic2019a_uniform_lgc | reference uniform L-shaped GC: IL 2.1 dB (3D FDTD), directionality 98 %, back-reflection < 8 dB (printed "in excess of 16 % (-8 dB)"), period 710 nm + shared geometry |
| cmp_lit_benedikovic2019a_apod_np{5,10,15}_cd{50,100,150} (9) | Fig. 6 designs: peak IL read off Fig. 6(a)-(c) (approx, +/-0.03 dB) except np10_cd50 = printed 0.25 dB / 95 %; 3-dB BW read off the Fig. 6(d) markers (68/64/60, 65/60/57, 63/57/54 nm); `min_feature_rule_nm` = cd; np10_cd100 also carries the in-plane tolerance +/-10 nm (1-dB penalty, `width_tolerance_nm`, le) |
| cmp_lit_benedikovic2019a_apod_np5_cd80 | printed optimum of the 5-period curve: IL 0.45 dB at 80 nm hole width (`min_feature_nm` 80) |

Shared geometry on every row (design_target unless noted): NP 30 periods, Si 300 nm, etch 300 nm (deep) and 150 nm
(shallow), BOX 0.72 um (derived from 720 nm), grating width 15 um, radiation angle 17 deg as `fiber_angle_deg`, fiber
MFD 10.4 um (`specification`, assumed), lateral SWG period 450 nm (apodized rows).

Not entered and why:
- Coupling strength 0.047 1/um and fiber-grating mode matching 76 % of the reference (p.4-5): no parameter (gap below).
- Etch-depth tolerance +/-15 nm for a 1-dB penalty and ~0.16 dB penalty for +/-20 nm (p.9): no vertical-dimension
  tolerance parameter (gap below); `width_tolerance_nm` is lateral.
- "+/-20 nm variation, the coupling loss drops to 0.91 dB" (p.9-10): wording ambiguous (peak vs 1.55 um vs penalty).
- 1-dB bandwidths 29-40 nm and 3-dB 54-68 nm (p.8), directionality 95-99 % (p.7), > 88 % (p.5), reflectivity
  "typically below -20 dB" at 100 nm (p.8), "down to -37 dB" below 50 nm: family statements over several designs, not
  put on one representative row. 3-dB values per design entered from Fig. 6(d) instead.
- Fig. 5 reflectivity curves: the mapping between the Fig. 5 hole-width axis and the Fig. 6 cd designs is not stated.
- 1-dB thresholds at critical features of about 190 / 150 / 120 nm for 10 / 15 / 20 apodized periods, and the
  1-period design (1 dB above 160 nm) (p.6-7): curve crossings, not designs with stated performance.
- Fig. 2 directionality / grating-strength maps, Fig. 3 metamaterial index vs hole width: design curves.
- Si / SiO2 indices 3.476 / 1.444: textbook simulation inputs (in core_material only).

## mak2018a (Optics Express 2018, 3-layer SiN-on-Si polarization-independent GC) - 3 rows / 36 metrics

| component_id | kind | content |
|---|---|---|
| cmp_lit_mak2018a_pi_gc_apodized | fabricated | measured: eta_PI 4.8 dB at 1306 nm (loopback_half, best of 3, polarization both), 1-dB PDL band >= 100 nm (pdl_db < 1 over 1260-1360 nm), back-reflection >= 22 dB near 1306 nm and ~12 dB near 1340 nm (derived from fringe contrast); simulated: TE 2.3 / TM 2.1 dB at 1306 nm, PDL 0.2 dB, PDL < 1 dB over 1260-1329 nm; geometry: 14 periods, 12 um width, 500 um taper, 740 nm SiN1 waveguide, SiN 450 / 450 nm, BOX 2 um, cladding 1.5 um (Fig. 1(a) labels), SiN index 1.95, MFS 300 nm, optimizer bounds 400 / 300 / 180 nm, polish angle 33.9 deg, SMF-28 MFD 9.2 um; six slab-supermode effective indices (Fig. 1(b)) |
| cmp_lit_mak2018a_pi_gc_uniform | design | Fig. 4(a) peaks read off: TE ~3.25 dB near 1309 nm, TM ~2.35 dB near 1315 nm; period 1729 nm derived (g + w1 of Table 1) |
| cmp_lit_mak2018a_sin2_waveguide | fabricated | SiN2-layer waveguide loss > 100 dB/cm on this wafer (O band inferred, method not stated) |

Fab: "fabricated on 200mm wafers with deep UV lithography at IME A*STAR" (p.6) -> `org_astar_ime` on the apodized GC
and the SiN2 waveguide; process_name as printed with "(ref. 10)".

Not entered and why: Table 2 per-tooth apodization values (in notes only as a pointer); interlayer spacers 200 nm (no
`gap_nm` for fiber_chip_coupler; in notes / condition); fiber offset xs 5 / 6 um (no parameter); Si etch 65 nm / Si
150 nm (role of each in the grating not stated); Figs. 5-7 sensitivity curves (+/-60 nm, no printed values);
C5 / D4 spectra (only the best device E4 has printed values); Table 3 values of other works (cited).

## barwicz2014a (ECTC 2014, assembly of compliant polymer interfaces) - 2 rows / 7 metrics

| component_id | content |
|---|---|
| cmp_lit_barwicz2014a_ribbon_die_adiabatic_coupler (chip_chip_coupler.evanescent, platform other) | residual lateral misalignment < 2 um after +/-10 um purposeful misalignment (12 assemblies, measured); ~0.5 um mean offset at 0 um after rotation subtraction (derived); Si waveguide ~200 x 200 nm |
| cmp_lit_barwicz2014a_ferrule_ribbon_interface (fiber_interface.connector, platform polymer) | core positioning < 1 um (horizontal and vertical, Fig. 4); pitch 250 um measured (printed 250.0); 12 channels |

Not entered and why: 0.2 dB penalty over 200 nm (p.5) is from the authors' ref. 3 (cited); the adiabatic length "should
be 0.5 to 2 mm" is guidance, not this device; residual angle up to ~0.04 deg (Fig. 11(a)) and its 0-0.8 um lateral
contribution (no angular parameter); ferrule ridge dimensions and the Fig. 4 micrograph dimensions other than the pitch
(no parameter; in notes); "structure limited below +/-1.5 um" (estimate, in notes); +/-0.25 um i-line overlay (typical
tool value); +/-0.5 um die-bonder accuracy (tool claim).

Fab: no fabricating org named; authors at IBM T.J. Watson, IBM Research Tokyo, IBM Bromont and Asahi Glass (p.1) ->
fab empty (not one org; no first-person fabrication statement naming an org).

## zou2015a (Optics Express 2015, single-step-etched 2D GC) - 1 row / 19 metrics

cmp_lit_zou2015a_2d_gc_swg_cylinders (fabricated, soi): measured peak loss 6.0 dB at 1535 nm (P input) and 5.8 dB at
1540 nm (S input), loopback_half; center wavelengths; simulated 5.8 / 5.6 dB at 1550 nm, PDL 0.2 dB at 1550 nm and
< 1 dB over 1520-1560 nm; 1250 pm/nm diameter sensitivity (simulated, from +/-4 nm -> -/+5 nm); geometry: hole 150 nm,
etch 150 nm, pitch 650 nm, 12 x 12 um, 10 deg, 220 nm Si / 3 um BOX, 300 um taper, 500 nm waveguide.

Not entered and why: Table 1 etch depth vs hole radius ("our previous experimental results", p.4: the authors' earlier
data); d = 230 nm outer-cylinder spacing (no parameter, in notes); 84 deg output-waveguide angle and ~3 deg mode tilt
(no parameter, in notes); ripple < 0.1 dB (no parameter); ~15 nm blue shift and +10 nm etch error (explanation, in
notes); TE 1D GC fabricated alongside (no values, not a row).

Fab: passive fabrication statements; all authors at WNLO / HUST; acknowledgment thanks CMFC (WNLO) engineers for EBL and
ICP support -> fab `org_huazhong_university_of_science_and_technology` borderline with a note (same handling as merged
zhao2015 / lu2017 rows); facility empty (staff thanks).

## Missing fab / facility orgs

None. Orgs used: `org_astar_ime` (mak2018a, "IME A*STAR", p.6), `org_huazhong_university_of_science_and_technology`
(zou2015a, p.1 / p.6). `org_center_of_micro_fabrication_and_characterization` exists but was not entered (staff thanks).

## Judgment calls for the auditor

- (a) morsyosman2018 0 rows: the commercial InP DP-IQM (35 GHz, Vpi ~2 V) and the TDCM treated as setup equipment, not
  purchased devices under test.
- (b) mak2018a: fabricated GC = the apodized Table 2 design (inferred from Table 3 / p.8 comparison, not stated); the
  uniform design kept as `design` (fabrication not stated); eta_PI scoped loopback_half with polarization `both`.
- (c) mak2018a back-reflections `derived` (authors' conversion of fringe contrast, not shown).
- (d) benedikovic2019a: one row per Fig. 6 design (np x cd); peak IL and 3-dB BW read off Fig. 6 as `simulated` with
  reading uncertainty; cd stored as `min_feature_rule_nm` (design criterion), the 80 nm optimum as `min_feature_nm`.
- (e) benedikovic2019a directionality 98 % entered with the printed (up / substrate) definition quoted in condition.
- (f) benedikovic2019a radiation angle 17 deg stored as `fiber_angle_deg` (angle in the SiO2 cladding; the paper names
  no fiber tilt).
- (g) barwicz2014a: ribbon-to-die coupler classed `chip_chip_coupler.evanescent` (barwicz2014 design-paper precedent),
  ferrule side `fiber_interface.connector`; only assembly-accuracy metrics (no optical value of its own).
- (h) zou2015a fab HUST kept borderline (staff thanks for fabrication support, passive fabrication wording).

## Registry gaps (skipped value, locator, proposed definition)

- `etch_depth_tolerance_nm` (fiber_chip_coupler and others): benedikovic2019a +/-15 nm etch-depth window for a 1-dB
  penalty (p.9). Def: deviation window of an etch depth / layer thickness within which the stated criterion holds.
- `mode_overlap_pct` (fiber_chip_coupler): benedikovic2019a fiber-grating mode-matching efficiency 76 % (p.5). Def:
  overlap of the radiated grating field with the fiber mode, linear %.
- `grating_strength_per_um` (fiber_chip_coupler, free_space_emitter): benedikovic2019a 0.047 1/um (p.4). Def: grating
  coupling strength alpha as printed (field vs power convention in condition).
- `pdl_bw_nm` (fiber_chip_coupler): mak2018a 1-dB PDL bandwidth 69 nm (sim.) / >= 100 nm (meas.) (p.6, p.8); entered as
  `pdl_db` < 1 with a wavelength range instead.
- `gap_nm` for fiber_chip_coupler: mak2018a 200 nm interlayer spacers (Fig. 1(a)).
- `pitch_um` / `n_channels` for chip_chip_coupler: barwicz2014a 50 um pitch, 12 waveguides at the die (p.2).
- `angular_placement_error_deg`: barwicz2014a residual angle up to ~0.04 deg (Fig. 11(a)).
- Source metadata: `lit:barwicz2014a` venue reads "2022 IEEE 72nd Electronic Components and Technology Conference
  (ECTC)"; the paper is the 2014 ECTC (p.1 footer "2014 Electronic Components & Technology Conference", DOI
  10.1109/ectc.2014.6897286).
