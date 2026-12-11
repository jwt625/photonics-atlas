# Batch lit_557 report

Distilled 2026-12-10. Papers: su2020a, emmons1992, huang2016f, liu2015, dai2015. Totals: 22 components, 132 metric
rows, 0 attribute rows (no modulators). Validation: `merge_component_staging.py data/_staging/components/lit_557
--dry-run` -> +22 components, +132 metrics, errors 0, no warnings on batch rows. Page-1 titles of all five cached texts
match their source rows; no correction / erratum; no garbled text layer. All five papers are design / simulation
papers: every row is `row_kind: design`, no fab or facility org applies (nothing was fabricated), test_structure false.
Notes contain no internal references (scanned).

## su2020a (arXiv preprint 1910.04829v2 of the listed Applied Physics Reviews paper; kept, said so in the component notes)

- Components 1 / metrics 8.
  - `cmp_lit_su2020a_demux_1400_1550_a2` (wdm.other, soi): Device A2, the fabrication-constrained discrete 1400 / 1550
    nm demultiplexer (p.8-9). IL 0.76 dB at 1400 nm and 0.46 dB at 1550 nm (`derived` from the simulated 84 % / 90 %
    transmission; printed "84% dB"), crosstalk suppression > 20 dB (one value for both channels, band unspecified,
    piggott2015 layout), feature-size rule 100 nm, 400 nm waveguides, 220 nm Si, 1 input / 2 outputs.
- Not entered: Device A1 (continuous permittivity; 95 % at both wavelengths, > 19 dB) and Device B (continuous, phase
  objective; 91 % / 90 %, about 19 dB): continuous-permittivity structures are not binary physical designs (judgment
  call (a)); 297-run local-minimum statistics (80-90 % for most, one at about 60 %; Fig. 7) and the 2D design-area
  study (Fig. 9): ensembles, not one design; footprint (2.5 x 2.5 um is the continuous-stage area, the discrete stage
  uses an enlarged area of unprinted size); run times / hardware.
- Fab / facility: none (simulation only). Missing orgs: none.

## emmons1992

- Components 6 / metrics 20. Theory paper (Bloch-wave and approximate analysis, 1.3 um, buried-oxide SOI, air cover).
  The paper's "cover / substrate coupling efficiency" is the power into the cover (or substrate) m = -1 order over the
  total power radiated into all substrate and cover orders (Eq. 33-34, p.5), so it is entered as `directionality_pct`
  with the side in condition. Class `fiber_chip_coupler.grating` (no fiber in the analysis; free-space beam noted),
  design beam angle as `fiber_angle_deg` with "no fiber" in condition.
  - `soi_gc_20deg` (Fig. 1 structure, curve (A)): directionality 60 % best TE0 (text "as high as 60%", peaks of
    Fig. 5(b)), ~62 % TM0 read off Fig. 4(b) (`simulated`, +/- 2 points); period 350 nm, grating depth 20 nm, Si 560 nm,
    BOX 0.69 um, 20 deg.
  - `soi_gc_60deg` (curve (C), tb 0.840 / tf 0.576 um): ~57 % TE0 (Fig. 3(b)) and ~70 % TM0 (Fig. 4(b), steep curve,
    +/- 5 points), both `simulated` figure readings; 60 deg.
  - `soi_gc_sin_matching_layer`: > 90 % (polarization not stated with the value: unspecified, context noted).
  - `soi_gc_substrate`: substrate directionality 95 % best TE0 (Fig. 6), BOX 0.69 um and period 350 nm of the Fig. 1
    geometry.
  - `soi_gc_half_wave_box`: ~20 % TE0 (absentee SiO2 thickness, Fig. 5(b) minima).
  - `soi_gc_tm_brewster`: > 80 % TM0 at the 74 deg Brewster design angle.
- Not entered: coupling lengths L_T (1/e power decay length including leakage; only curves, no printed design value);
  numerical accuracy statements; the 40 % glass-waveguide comparison (other system, cited context); nitride index 1.997
  (cited, ref. 30); periods of the 60 deg design (arrow only) and film / oxide thicknesses at the Fig. 5 / Fig. 6
  extrema (not printed).
- Fab / facility: none. Missing orgs: none.

## huang2016f

- Components 10 / metrics 57. All `reflector.band_stop`, soi_strip, 3D FDTD, TE. Back-reflection is stored as
  `reflectivity_pct` (back_reflection_db is not allowed for reflector; dB converted `derived`, formula in notes);
  minimum stopband transmission as `extinction_db`; 3-dB stopband widths as `stopband_width_nm` with the level in
  condition.
  - `obsf_a360_d100_n60` (reference): stopband 45 nm (derived from the printed 1.553-1.598 um edges), centre reflection
    3 % (printed 0.03), maximum reflection 6.31 % (derived from -12 dB, unapodized), kappa 9611 /cm (derived from
    0.346 / a), geometry (a, d, N, W1, W2, L2, 220 nm, etch 220 nm), footprint 40 um2 (printed 40 um x 1 um).
  - N sweep: `n20` (Tmin 7.2 dB), `n80` (44.2 dB), each with ~2.51 % centre reflection from the printed "nearly
    constant around -16 dB".
  - d sweep: `d60` (3-dB stopband 22 nm, centre reflection 1.2 % from -19.2 dB), `d160` (84 nm, 9.12 % from -10.4 dB).
  - a sweep: `a300` (centre 1420 nm, 52.2 nm), `a420` (1720 nm, 37.7 nm).
  - `tapered_holes_dd20`: reflection < 1 % (< -20 dB) throughout the stopband.
  - `apodized_n80_a340_g01` (thermal-tuning filter, Fig. 9): Tmin 15 dB, max reflection < 1 %, 3-dB stopband 33 nm,
    centre ~1550 nm, passband loss < 1.0 dB (insertion_loss_db per_component, band unspecified).
  - `cascade_two_units`: 3-dB stopband 37.2-53.5 nm (right unit 0 to +300 K), max reflection < 1 % (printed < 0.01).
- Not entered and why: thermal shift 0.08 nm/K and red shifts 11 / 23 nm at +150 / +300 K (thermal_drift_pm_per_k and
  tuning_range_nm are not allowed for reflector; registry gap below); transmission sidelobe levels -3.3 dB
  (unapodized), -0.5 dB (G = 0.1), -0.1 dB (G = 0.2), > -0.3 dB (Fig. 9 filter) (no parameter; gap below); the G = 0.1 /
  G = 0.2 apodized N = 60 designs (only sidelobe levels are printed per design, and the "-12 dB to -20 dB" maximum
  back-reflection is not tied to one G: no rows); "d > 100 nm gives Tmin < -30 dB" (spans several designs); slope 2.48
  of centre wavelength vs a; filtering efficiencies (restate Tmin); MSB band-structure frequencies (same as the
  stopband row); cited comparison values of other works (p.2).
- Fab / facility: none. Missing orgs: none.

## liu2015

- Components 4 / metrics 35. Single-author design paper, three-mode densely packed waveguide array (DPWA), soi_strip,
  TE, 1.55 um.
  - `dpwa_mux_taper_15um` (mode_converter.mdm_mux): IL <= 0.05 dB and crosstalk >= 20 dB over 1500-1600 nm (Fig. 7
    worst curves reach the printed limits at 1.6 um), width tolerance +/- 20 nm (printed "trivial impact"; Fig. 8
    curves stay within 0.05 dB / -20 dB), widths 500 / 408 / 350 nm, gaps 100 / 400 nm, taper 15 um, 220 nm, 3 inputs /
    1 output.
  - `dpwa_mux_direct_g100`: IL ~1 dB and crosstalk < 10 dB suppression (worst mode, no taper).
  - `dpwa_bend90_r30` (toward the narrower guide) and `dpwa_bend90_r45` (toward the wider guide), waveguide_platform.bend:
    bend_loss_db_per_90 < 0.1 dB, intermode_crosstalk_db > 20 dB, min_bend_radius_um 30 / 45.
- Not entered: effective DPWA width 1.458 um (sum of design widths; kept in core_material text) and 2.058 um for
  g = 400 nm (no row for that variant); neff curves of Fig. 2; the Fig. 9(a) demultiplex-bend-multiplex footprint
  (about 25 x 25 um, rests on an assumed 2 um bend radius from ref. 22).
- Fab / facility: none. Missing orgs: none.

## dai2015

- Components 1 / metrics 12.
  - `cmp_lit_dai2015_dual_layer_vertical_gc` (fiber_chip_coupler.grating, soi): CE ~70 % peak at 1550 nm
    (per_coupler, simulated, best), > 50 % over 1530-1565 nm, back-reflection > 20 dB over 1500-1600 nm (`derived` from
    the simulated "< 1%"), period 565 nm, fill factor 0.77 (paper's duty cycle = unetched fraction), 22 periods per
    layer, Si bus 300 nm, upper layer 150 nm, etch 150 nm per layer, BOX 2.0 um, top oxide 0.25 um, fiber angle 0.
- Not entered: "directionality" > 78 % up / < 10 % into the BOX (the paper normalizes to the total input power in the
  bus waveguide, which the directionality definition excludes); fabrication-tolerance statements at 1550 nm (period
  +/- 10 nm -> about -5 %, duty cycle 0.018 negligible, < 6.5 nm layer misalignment -> no more than -10 %; the window
  bounds are a cited mask / lithography spec, and no width_tolerance parameter fits a period or a layer shift);
  inter-layer lateral shift 150 nm (no parameter; gap below); fiber model (9 um core, NA 0.13) kept in condition.
- Fab / facility: none (simulation only; acknowledgments are grants only). Missing orgs: none.

## Registry gaps (skipped value, locator, proposed definition)

1. `thermal_drift_pm_per_k` and `tuning_range_nm` on `reflector`: huang2016f 0.08 nm/K (80 pm/K) stopband shift and
   11 / 23 nm red shift at +150 / +300 K (p.10 Sec. 6). Proposal: allow both parameters for reflector (stopband /
   Bragg-wavelength drift per kelvin; stopband shift range for the stated actuator).
2. `sidelobe_level_db` (bandstop / filter transmission sidelobe or passband ripple next to the stopband, magnitude in
   dB below the passband level): huang2016f -3.3 / -0.5 / -0.1 dB (p.9 Sec. 5) and > -0.3 dB (p.10 Sec. 6).
3. `layer_offset_nm` (lateral offset between two stacked grating or waveguide layers of one component): dai2015 s =
   150 nm (p.5 Sec. 3).
4. `min_curvature_radius_rule_nm` (minimum radius of curvature imposed on an inverse-designed layout): su2020a > 50 nm
   (p.8 Sec. 4.4).

## Judgment calls

(a) su2020a: only the binary Device A2 is a row; the continuous-permittivity Devices A1 and B are not entered.
(b) emmons1992: the paper's cover / substrate coupling efficiency (fraction of radiated power) is entered as
    `directionality_pct`; free-space-beam couplers classed `fiber_chip_coupler.grating` with the design beam angle in
    `fiber_angle_deg`; six design rows including three figure readings (TM0 20 deg ~62 %, 60 deg TE0 ~57 % / TM0 ~70 %);
    1300 nm treated as stated (Sec. III: all couplers are Fig. 1 variants at 1.3 um).
(c) huang2016f: printed sweep end points are separate design rows (10 rows); the "nearly constant around -16 dB"
    centre back-reflection is entered on the N = 20 / N = 80 rows; the base design of the tapered-hole and cascade rows
    is taken from section context; 1575 nm (stopband middle) is an inferred wavelength for centre-reflection rows.
(d) liu2015: limits printed as "-0.05 dB" / "-20 dB" are bounds (le / ge) because the Fig. 7 curves reach them only at
    the band edge; width_tolerance_nm 20 uses the Fig. 8 curves as the criterion for the printed "trivial impact".
(e) dai2015: the simulated back-reflection "< 1%" is converted to > 20 dB (`derived`, hammond2021 / dai2012d style).
