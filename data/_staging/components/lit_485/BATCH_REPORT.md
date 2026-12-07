# Batch lit_485 report

Papers: lit:oskooi2009, lit:heismann1994, lit:hauffe2001, lit:kasaya1993, lit:moller2001. Verified 2026-12-06.
Totals: 6 components, 31 metric rows. Dry run (`merge_component_staging.py data/_staging/components/lit_485 --dry-run`):
+6 components, +31 metrics, 0 errors (the 3 warnings are pre-existing rows of other batches).

Page-1 titles checked against the source rows: all five cached texts are the listed works. Numbers of the IEEE scans
were checked against the page renders (kasaya1993 p.2-3, hauffe2001 p.2-3 and p.6, heismann1994 p.2 and p.8,
moller2001 p.3); kasaya1993 p.1 has no render but its text layer is clean.

## lit:oskooi2009 (Meep FDTD software paper): 0 components, 0 metrics

- The paper reports numerical-method results only: relative errors versus resolution or simulation time for test
  structures (2D photonic-crystal eigenfrequencies, scattering from a bump on an eps = 12 waveguide, a missing-rod
  photonic-crystal cavity with "Q ~ 10^6", a ring resonator with eps = 11.56, a point source in vacuum).
- Not entered: the missing-rod cavity Q (p.18 Fig. 9 / Sec. 5.2) is a dimensionless 2D test geometry (rods r = 0.2a,
  eps = 12, no length scale or wavelength) and its Q is printed only as an order of magnitude to benchmark the
  harmonic-inversion method, not as a device result; Q values of 10^8 or more are cited from the authors' earlier work.
  No defined physical device with a component result.

## lit:heismann1994 (reset-free LiNbO3 polarization controller, analysis): 1 component, 2 metrics

- `cmp_lit_heismann1994_ti_linbo3_reset_free_controller` (polarization.compensator, design, platform other):
  extinction_bw_nm 30 nm (cross-polarized power at or below -20 dB) and 90 nm (-15 dB) at lambda_0 = 1.5 um,
  `simulated` (analytic estimate P_x/P_0 <= |delta lambda|/lambda_0), p.8 Sec. VI.
- Not entered (cited from the author's own earlier papers, refs. [12], [13]): control speed up to 4900 rad/s and
  "of the order of 5000 rad/s", synthesizer step resolution 0.05-0.1 rad, tuning range about 100 nm (single-mode
  bandwidth of the waveguide). The Fig. 2 device is the one "previously demonstrated in [12]". Dither frequency
  (typ. 100 kHz) is a control-circuit setting. r22 = 3.4e-12 m/V is a material constant (with ref. [14]).
- Fab / facility: none (no fabrication; single author at AT&T Bell Laboratories).

## lit:hauffe2001 (passive fiber-chip coupling with Si V-grooves): 3 components, 13 metrics

- `cmp_lit_hauffe2001_polymer_vgroove_single_chip` (fiber_interface.v_groove, polymer): about 5 dB best
  fiber-to-fiber IL (measured, 2 cm sample); 0.7 dB per face misalignment excess loss (`author_estimate`, loss
  breakdown with a material loss of unstated origin and a calculated mismatch); 0.3 dB per face mode mismatch
  (`simulated`); displacement < 1 um (`author_estimate`). All p.6 Sec. VII, 1.55 um stated.
- `cmp_lit_hauffe2001_bcb_rib_waveguide` (waveguide_platform.straight, polymer): BCB loss about 1.5 dB/cm
  (`author_estimate`, origin not stated) and rib geometry H 9 um / h 4.5 um / w 8.1 um (`derived` from the printed
  ratios).
- `cmp_lit_hauffe2001_soi_rib_vgroove_flip_chip` (fiber_interface.v_groove, soi_rib): 0.8 dB best excess loss due to
  fiber displacement (scope unspecified), positioning accuracy about 1 um (`author_estimate`), SOI rib H 4 / h 2 /
  w 3 um.
- Not entered: Sec. II / Fig. 5 coupling-loss map (0.22 dB optimum, about 0.3 dB at the single-mode condition) is a
  generic design study not tied to either fabricated guide (the SOI guide H = 4 um lies outside the Fig. 5 axes);
  Fig. 7 rib widening vs misorientation angle and the about 1 um groove-width error for +/-0.5 deg (process tolerance,
  no component parameter); saw-channel dimensions (in core_material only); fiber mode diameter about 8 um (condition).
- Fab empty on all 3 rows: first-person process development ("we developed"), authors at TU Berlin, Virtual Photonics
  Inc., Infineon Technologies and Siemens AG (not one org). If the nearly-all-authors rule is adopted, 3 of 6 authors
  are at TU Berlin (`org_tu_berlin`), so it would still not apply. Acknowledgment thanks three people by name for
  sample preparation (no org). "Supported in part by Dow Chemical" is funding (p.1 footnote), not entered.

## lit:kasaya1993 (laterally tapered InGaAsP/InP spot-size converter): 2 components, 16 metrics

- `cmp_lit_kasaya1993_lateral_taper_ssc` (fiber_chip_coupler.edge, inp, fabricated, test_structure true): coupling
  loss 0.9 dB per facet (`author_estimate`: extraction uses a calculated facet reflectivity R = 0.28), sample IL 5.2 dB
  fiber to fiber (measured), 2.6 dB per half device (`derived`, half of 5.2 dB; printed in the abstract), taper excess
  loss about 0.3 dB (`author_estimate`), 1-dB tolerance +/-2.5 um lateral and vertical (two rows, measured),
  facet MFD about 6 um (`derived` from the printed radius about 3 um), design-fiber MFD 9 um (`derived` from radius
  4.5 um), geometry (tip 450 nm, start width 1500 nm, core 340 nm, taper 750 um, InP over-cladding 6 um).
- `cmp_lit_kasaya1993_interface_core_design` (design): FDM coupling loss < 0.5 dB for a 0.4 x 0.3 um core
  (`simulated`), core width / thickness.
- Not entered: alpha = 2.2 dB (propagation loss of the whole 3.9 mm double-tapered sample incl. both tapers; the class
  has no propagation-loss parameter and the length mixes taper and straight sections; in notes as the about 1.1 dB per
  half device), residual reflection loss 1.2 dB / 0.6 dB (Fabry-Perot artefact of the uncoated sample),
  R = 0.28 / 0.27 / 0.34 (calculated reflectivities), near-field radii at the conventional end (1.5 um lateral,
  < 1 um vertical; not the coupler facet, in notes), Fig. 2 parametric curves (normalized frequency 0.7-1.0 optimum,
  in the design-row notes).
- Fab: `org_ntt` ("we fabricated", all five authors at NTT Opto-electronics Laboratories; the registry alias
  "NTT Opto-electronics Laboratories" maps to `org_ntt`).

## lit:moller2001 (WDM polarization controller in PLC technology, proposal): 0 components, 0 metrics

- Design proposal only, no fabrication or calculation of device performance. The only number, a minimum insertion
  loss "around 5 dB" for six AWGs (p.3 Sec. III), is computed from the 0.8 dB AWG of the cited ref. [4], so it is a
  value derived from cited work and not entered. Six AWGs / five Mux-DeMux pairs are design counts without any
  performance metric (geometry-only, no row).

## Judgment calls for the auditor

1. heismann1994: entered as a `design` row (the paper analyses the scheme; the realized chip belongs to the author's
   earlier papers). The 30 / 90 nm bandwidth is the paper's own calculation, so kept as `simulated` under
   `extinction_bw_nm` (cross-polarized power <= -20 / -15 dB read as a polarization extinction of >= 20 / 15 dB).
   Alternative: 0 rows if the bandwidth is judged a property of the earlier device.
2. hauffe2001 double-chip 0.8 dB: `measured` with method `reference_structure`, following Sec. VII's description of
   the procedure (insertion loss of the self-aligned device compared with the optimal actively aligned case). The
   single-chip 0.7 dB is `author_estimate` because the text shows it as a loss budget with an unstated material loss.
   If the auditor reads "the same measurements" as the same budget method, the 0.8 dB should become `author_estimate`.
3. hauffe2001 BCB 1.5 dB/cm entered as a waveguide row (`author_estimate`, origin not stated, printed as "material
   losses"); it could also be dropped as a likely cited material value.
4. kasaya1993 coupling loss 0.9 dB `author_estimate` (calculated R = 0.28 is an input to the extraction); scope
   per_facet with the < 0.1 dB air-gap loss included. Wavelength 1550 nm inferred for the loss rows (the loss setup
   wavelength is not printed; near field stated at 1.55 um TE). Polarization of the loss measurement not stated
   (left empty).
5. kasaya1993 tip width 450 nm from the text (fabrication section and conclusion); the Fig. 1 caption says 0.4 um.
6. kasaya1993 2.6 dB per half device `derived` (exactly half of the printed 5.2 dB) with scope `loopback_half`.

## Registry gaps

- None with a skipped value. (kasaya1993 alpha = 2.2 dB is a device-length total for a mixed taper / straight path,
  not a per-length quantity; no parameter proposed.)

## Missing orgs

- None needed for fab / facility fields (no fab or facility is set from them). For the header batches only:
  "Virtual Photonics Incorporated" and "Fiber Optics Department, Infineon Technologies" (hauffe2001 p.1 footnote)
  have no registry id (only `org_infineon_technologies_austria` exists); "Siemens AG" maps to `org_siemens`.
