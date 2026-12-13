# lit_595 batch report

Distilled 2026-12-12. Papers: lit:barclay2005, lit:sauvan2005, lit:sakamaki2007, lit:fontaine2017. Result: 30
component rows, 156 metric rows, 0 attribute rows. Page-1 titles match the source rows for all four (the registry
title of barclay2005 has the typo "micresonators"; the PDF prints "microresonators"); none is a correction or erratum.
No garbled or low_text flags. Figure values were read from source.pdf re-rendered at 360-500 dpi (crops and pixel
scans in the scratch folder). `merge_component_staging.py --dry-run`: 0 errors (the 5 warnings concern merged rows of
other papers).

## lit:barclay2005 (Optics Express 2005, fiber-taper-coupled Si PhC cavity, nonlinear response)

Components: 2 (fabricated). Metric rows: 16.

- `cmp_lit_barclay2005_phc_cavity_a02`, `resonator.photonic_crystal`, platform soi (SOI wafers stated p.18). 11 rows:
  resonance ~1589.7 nm (measured), Q_T 3.8e4 (measured, linewidth fit), linewidth 41.5 pm (Fig. 4(b) label),
  Q_i+P 4.7e4 (`q_intrinsic`, author_estimate), dip depth 3.98 dB (derived from R_o = 0.40), V_TPA 4.90 and V_FCA
  3.56 (lambda/n)^3 (simulated, Table 1, definitions in condition), lattice constant ~430 nm, 340 nm Si, 9 / 18
  periods.
- `cmp_lit_barclay2005_fiber_taper_pcwg_coupler`, `fiber_chip_coupler.other`, platform soi. 5 rows: taper-to-PCWG
  efficiency ~73 % per_coupler and fiber-to-cavity ~44 % device_total (both author_estimate), Lambda_z ~550 nm,
  Lambda_x ~430 nm, 340 nm Si.

Values not entered and why:
- Intrinsic Q 4e4, V_eff 0.9 (lambda/n)^3, 97 % taper-PCWG efficiency over ~15 nm, direct-taper K = 0.018 / I ~ 0.035
  / 7 % depth / Q_T 2.2e4: the authors' earlier work (refs. [3], [21]); cited values.
- eta_out 13 % and eta_0 18 % (collection efficiency for a hypothetical internal emitter), projected 58 % / 18 %:
  calculations / projections, not device results.
- Coupling parameter K = 0.225, ideality I ~ 1: no registry parameter.
- Optical bistability onset: 250 uW fiber input, 100 uW dropped, ~3 fJ stored, Delta lambda 35 pm (p.16, p.20): no
  registry parameter for a bistability threshold. Proposed `bistability_threshold_uw` (unit uW, classes resonator;
  input or dropped power at which the response becomes bistable; reference plane in condition).
- Effective cavity thermal resistance 27 K/mW (fit range 15-35 K/mW, p.18 / Fig. 7): `thermal_resistance_k_per_w` is
  laser-only. Proposed: allow it for `resonator` (effective, from a nonlinear-response fit; method in notes).
- Effective free-carrier lifetime ~0.5 ns at high carrier density and the fit tau^-1 = 0.0067 + 1.4e-7 N^0.94 (p.19,
  Fig. 8): no parameter. Proposed `free_carrier_lifetime_ns` (resonator, waveguide_platform, modulator; carrier
  density and method in condition).
- Confinement factors Gamma_TPA 0.982 / Gamma_FCA 0.997 (Table 1): n^4 E^4 / n^6 E^6 weighted fractions, not the
  power / energy fraction `confinement_factor_pct` defines.
- Lateral mode half-width 480 nm from taper scans (Fig. 3(b)), mesa height ~10 um, taper diameter / height: no
  parameter or setup conditions (the latter are in conditions).
- Material constants in Table 1 (n_Si, sigma, zeta, n2, beta, dn/dT): cited literature values.

Missing fab / facility orgs: none. Fabrication is "as described in Ref. [42]" (p.11) with no org; all authors Caltech;
the acknowledgment names foundations only.

Judgment calls:
1. Q_i+P (4.7e4) entered as `q_intrinsic` author_estimate: it comes from Q_T and R_o with the undercoupled branch
   chosen (Eq. 4); the paper shows no data fixing the regime, and the value includes parasitic loading (note).
2. The 44 % fiber-to-cavity efficiency sits on the coupler row (scope device_total, includes the cavity drop) because
   `coupling_efficiency_pct` is not allowed for resonators.
3. Lattice constants printed with "~" in an SEM caption: design_target + approx (not stated as measured).

## lit:sauvan2005 (Optics Express 2005, modal reflectivity of photonic-crystal mirrors, theory)

Components: 9 (all `row_kind` design, simulated). Metric rows: 49.

- `airbridge_mirror_periodic` (340 x 500 nm bridge, a 420, d 230): R ~96.2 % at 1500 nm, 92.9-99.8 % over the
  1390-1840 nm gap, stopband 450 nm, 4 geometry rows.
- `airbridge_mirror_taper_hand` / `_taper_annealed` (two-segment tapers): R ~99.97 % / ~99.98 % at 1500 nm (L ~3e-4 /
  ~2e-4 off the log scale of Fig. 7), R > 99.9 % windows ~1420-1660 nm / ~1400-1590 nm, segment lengths and hole
  diameters (4 rows each).
- `2d_w1_mirror_s0` / `_s018` (Si membrane, triangular lattice, W1 termination): R1 at 1540 nm ~97.6 % / ~99.5 %
  (Fig. 5(c)), ranges over 1500-1585 nm (Fig. 5(e)), printed R1 ~0.998 at ~1.58 um for s = 0.18a; period 420 nm,
  hole diameter 243.6 nm and slab 252 nm derived from 0.29a / 0.6a.
- `airbridge_w16a_s0` / `_s018` (comparison air-bridge, w = 1.6a): R2 at 1540 nm ~96.1 % / ~99.1 % (Fig. 5(d)),
  ranges (Fig. 5(f)), geometry derived from a-fractions.
- `micropillar_dbr_periodic` / `_taper` (GaAs / AlOx, 800 nm): printed 95.7 % / 98.3 % at 0.95 um, 420 nm band gap on
  the periodic row, period 228 nm, diameter 800 nm.

Values not entered and why:
- W1 group velocities c/4.5, c/5.4, c/30 (p.7): introduced with citations [28, 31-32]; not entered.
- Q above 45,000 (p.9): cited experiment (ref. [14]).
- "Loss reduction by a factor larger than 200 at the design wavelength": stated for the two tapers together; not
  assignable to one row (Fig. 7 suggests the annealed one); kept in notes.
- Fig. 4 overlap (1 - eta) and Bloch effective-index curves of single segments: design-tool curves, not components.
- Fig. 5(d) maximum near s = 0.22a (~0.995): no design is fixed at that shift; note only.
- Micropillar layer thicknesses (78 / 150 nm; first-layer 95 / 50 nm): no layer-thickness parameter for reflectors;
  in core_material.

Missing fab / facility orgs: none (theory paper).

Judgment calls:
1. Platform empty on the air-bridge rows (only an index of 3.48 / 3.42 is given) and on the 2D membrane rows (Si slab
   stated, no SOI / buried oxide). Micropillar rows platform gaas (GaAs / AlOx stack; margaria2025 micropillar
   precedent).
2. Hole-based 1D and 2D mirrors as `reflector.phc_mirror`; the micropillar layer stack as `reflector.bragg`.
3. Loss L read off Fig. 7 stored as reflectivity R = 1 - L, basis simulated (arithmetic on simulated values kept
   simulated, formula in notes); stopband 450 nm = printed band edges 1.84 - 1.39 um also kept simulated.
4. Hole diameters / thicknesses / widths printed as fractions of a = 420 nm entered as derived.

## lit:sakamaki2007 (JLT 2007, wavefront-matching design of silica PLC lenses, Y-branches, crossings)

Components: 18 (fabricated, platform silica). Metric rows: 83.

- Waveguide lens pairs (`micro_optics.integrated_lens`): solid pattern 100 / 200 / 500 um and mosaic-like 100 / 200 /
  500 um (6 rows): Fig. 7 excess loss per polarization (extracted_from_figure) and BPM values (simulated), all
  scope device_total at 1550 nm; Fig. 8 fiber-to-fiber ranges 1520-1620 nm for the 500 um designs (1.6-2.1 / 5.0-5.45
  dB); PDL < 0.3 dB (solid 500 um); lengths, 6 um core.
- Reference tapered pair (2 mm, 25 um) and constant-width pair (`micro_optics.other`): Fig. 8 fiber-to-fiber ranges
  2.4-2.9 / 8.45-9.15 dB.
- Y-branches (`splitter.y_branch`): WFM 0.2 dB excess (measured, per_component vs straight waveguide), PDL < 0.1 dB,
  330 um, 7 um, 3 um minimum gap (min_feature_rule_nm), 6 um core; reference tapered Y-branch ~1.2 dB (derived from
  "about 1 dB lower").
- Crossings (`crossing.other`): WFM and reference at 5 / 10 / 15 / 20 deg; 5 deg from the text (0.35 / 0.7 dB,
  35 / 15 dB), 10-20 deg from Fig. 13 per polarization; crossing angles, 230 / 110 um design lengths, 7 um widths.

Values not entered and why:
- BPM curves of Fig. 13(a) and Fig. 11 / Fig. 10 spectra beyond 1550 nm: measured points at the plotted angles are
  entered; the calculated loss curves would duplicate them as design values.
- "Crossing angle larger than 30 deg needed for < 0.1 dB / < -30 dB" (p.6): general statement, no device.
- Index difference 0.75 %: no parameter (in core_material). Y-branch output separation 10 um: centre-to-centre not
  stated, not entered as pitch_um. Design grid (0.2 / 0.5 um), 40 iterations, |Delta W| <= 2 um: in notes.
- Lens Fig. 8 relative statements (6.5 dB and 1 dB lower): covered by the per-row Fig. 8 ranges; in notes.

Missing fab / facility orgs: none missing. org_ntt (alias "NTT Photonics Laboratories") set on the lens, lens-reference
and crossing rows ("We fabricated", "which we fabricated", p.4 / p.6; all authors NTT). Y-branch rows left without fab:
their paragraph says only "were fabricated using silica-based PLC technology" (p.5). process_name empty ("silica-based
PLC technology" names no process).

Judgment calls:
1. Self-citation: Section IV introduces the Y-branches and crossings with the authors' earlier letters (refs. [9],
   [10]) and says it gives "detailed experimental results"; the value sentences and Figs. 10 / 13 cite nothing, so
   the values are kept (journal-extension handling). An auditor may read the section citation as attributing the
   results to those letters; then the Y-branch and crossing rows (10 components, 47 metrics) would go.
2. 5 deg crossings: the printed text values are entered; the Fig. 13 points differ (WFM 0.31 TE / 0.26 TM vs printed
   0.35 dB; reference 1.06 TE / 0.68 TM vs printed 0.7 dB), noted on the rows.
3. Lens excess loss scope device_total with "reference not stated" in the component notes; the lens pair spans a
   500 um slab.
4. Waveguide lens pair class `micro_optics.integrated_lens`; the taper and constant-width references `micro_optics.other`
   (not lenses).
5. Y-branch fab empty although the lens and crossing paragraphs are first person (fab is per component).

## lit:fontaine2017 (ECOC 2017, 45-mode MPLC mode multiplexer design)

Components: 1 (`mode_converter.mdm_mux`, row_kind design, platform empty). Metric rows: 8.

- MDL < 2 dB over ~1480-1635 nm (text "> 100 nm", window read off Fig. 3(c)); MDL minimum ~1.13 dB and IL minimum
  ~1.14 dB near 1555 nm; IL 1.14-2.2 dB over 1450-1650 nm; best crosstalk 19.5 dB (text, 1550 nm inferred); MDL < 2 dB
  for a 10 % plane-spacing error; 45 inputs; 127 um input pitch. All simulated.

Values not entered and why:
- 14 phase planes, 5 um pixel pitch, 512 x 1280 masks, 24 mm plane spacing, w0 30 um: no registry parameter for an
  MPLC; in core_material / notes. Proposed `n_planes` (count, mode_converter, switch_fabric; number of phase planes /
  reflections of a multi-plane light converter).
- 2 mm collimating-lens focal length: `focal_length_um` is not allowed for mode_converter.
- "45-mode device would require 60-90 planes" and the cited 10-mode / 14-plane device: scaling estimate and cited work.

Missing fab / facility orgs: none (design only).

Judgment calls:
1. In scope as a design row: a fiber-coupled passive free-space mode multiplexer (silica-plate MPLC precedent
   labroille2014); the bench SLM exclusion does not apply to a design whose mask technology is not stated. Platform
   empty because the mask realization is not stated.
2. IL as `insertion_loss_db` scope device_total (design-model IL, defined from the overlap-matrix singular values).

## Registry gaps (summary)

| value skipped | locator | proposed definition |
|---|---|---|
| bistability onset 250 uW fiber input / 100 uW dropped | barclay2005 p.16, p.20 | `bistability_threshold_uw` (resonator): power at which the resonator response turns bistable; input vs dropped in condition |
| effective cavity thermal resistance 27 K/mW | barclay2005 p.18 Fig. 7 | allow `thermal_resistance_k_per_w` for resonator (method in notes) |
| free-carrier lifetime ~0.5 ns | barclay2005 p.19 Fig. 8 | `free_carrier_lifetime_ns` (resonator, waveguide_platform, modulator); carrier density and method in condition |
| 14 phase planes | fontaine2017 p.1, p.2 | `n_planes` (mode_converter, switch_fabric): phase planes / reflections of an MPLC |
| 2 mm lens focal length | fontaine2017 p.2 | allow `focal_length_um` for mode_converter |
