# lit_468 batch report

Distilled 2026-12-05. Paper: lit:zhang2026e (arXiv 2611.35571v1, "Ultra-broadband Huygens metasurface-integrated
grating coupler"; MIT / 2Pi Inc. / University of Southampton). Totals: 4 components (all `row_kind: design`), 33 metric
rows, 0 attribute rows. `merge_component_staging.py data/_staging/components/lit_468 --dry-run`: 0 errors (3
pre-existing duplicate warnings on other batches' rows). The page-1 title of the cached text matches the source row; not
a correction or another paper; `garbled_text_layer` false. Table 1 / Table 2 and Fig. 5(b) were checked on the page
renders; Fig. 5(b) peaks and S/C/L shading edges were read by pixel position against the axis ticks (scratch helper
scripts only).

## Components / metrics

- `cmp_lit_zhang2026e_baseline_gc` (fiber_chip_coupler.grating, si_sin_multilayer, design): 15 metrics. Minimum
  coupling loss 1.57 dB, 1-dB bandwidth 95 nm (1493-1588 nm), band-averaged loss 1.90 dB (mean), worst loss across
  S+C+L 4.61 dB (le), all simulated / per_coupler / TE (p.11 Table 1); Eq. (2) analytic 1-dB bandwidth about 88 nm
  (author_estimate); fiber angle 8.25 deg (air-equivalent); SMF-28 MFD 10.4 um (specification); emitted-beam angular
  half-width 6.0 deg air-equivalent at 1504 nm (beam_divergence_deg) and 9.2 um 1/e2 beam width at the metasurface
  plane (mfd_chip_um), both simulated; geometry SiN 456 nm (core_thickness_nm), Si 175 nm (layer2_thickness_nm), etch
  depths 456 / 175 nm (full etch), BOX 2.28 um, sidewall 85 deg.
- `cmp_lit_zhang2026e_ms_integrated_gc` (fiber_chip_coupler.grating, si_sin_multilayer, design): 14 metrics. Minimum
  coupling loss 1.55 dB, 1-dB bandwidth 176 nm (1456-1632 nm), band-averaged 1.92 dB, worst across S+C+L 2.32 dB (p.11
  Table 1); fiber angle 4.25 deg; MFD 10.4 um; same grating geometry (6 rows, Sec. 3.1 / Fig. 4(a) describe this
  device); metasurface lattice pitch a = 854 nm along x and period Y = 1479 nm along y (subwavelength_period_nm,
  derived from the printed um values).
- `cmp_lit_zhang2026e_s10_baseline_gc` (fiber_chip_coupler.grating, platform empty, design): 2 metrics, peak coupling
  1.08 dB and 1-dB bandwidth 77 nm (p.13 Sec. 4.1), simulated, 1550 nm inferred.
- `cmp_lit_zhang2026e_s10_ms_integrated_gc` (fiber_chip_coupler.grating, platform empty, design): 2 metrics, peak
  coupling 1.11 dB and 1-dB bandwidth 120 nm (p.13 Sec. 4.1; p.12 Table 2, Fig. 6), simulated, 1550 nm inferred.

## Values not entered and why

- Supplement-only (Supplementary Information not in the PDF; nothing entered from it): grating period, tooth widths,
  offsets and all other grating parameters (Sec. S1, Table S1); waveguide-type meta-atom thickness analysis (S2);
  lattice / pole-slope study (S3); meta-atom pole pinning (S4); LPA calibration, dispersive-index re-run, fiber angle /
  position selection and focusing-grating details (S5); all-resonant alternative layout "nearly the same level of
  performance" (S6, no number); second non-resonant layer / larger-angle baseline alternatives for a predefined fiber
  angle (S7, S8); the full tolerance study incl. meta-atom size and sidewall-slope limits (S9); S10 stack, foundry, fiber
  angle, polarization and metasurface geometry (S10); comparison conditions (S11, Table S5).
- Table 2 / Fig. 6 entries of other works (Wang, Shang, Shi / TSMC, Sacher, Mak, Zhou and Tsang, Zhou, Vitali): other
  papers' values, never entered. Sacher et al. -1.3 dB / 80 nm and TSMC -1.16 dB / 62 nm (p.1) likewise.
- Metasurface-only loss (average about 0.3 dB over the 1-dB band, about 0.22 dB lost mostly to reflection, 0.06 dB to
  the +/-1 orders along y; p.11): no registry parameter for the loss of a sub-element of a coupler; `insertion_loss_db`
  with scope per_component on the coupler row would read as the coupler loss. In the MS row notes (registry gap 1).
- Fabrication / alignment tolerances (p.12: meta-atom thickness 257-272 nm, grating-to-metasurface gap 0.75-5.00 um,
  overlay +/-100 nm, fiber position within 1.25 um in any direction): the criterion is "S, C and L stay within the 1-dB
  band", not 1 dB excess loss, so `tol_1db_lateral_um` / `misalignment_excess_loss_db` do not fit; no thickness / gap /
  overlay tolerance parameter. In the MS row notes (registry gap 2).
- Metasurface thickness 262 nm and its 2.28 um spacing above the SiN: no third-layer thickness or layer-spacing
  parameter on fiber_chip_coupler (cladding_thickness_um is the cladding above the core, not an embedded layer's
  height); in core_material (registry gap 3). The 398 nm SiN-Si interlayer oxide: `gap_nm` not allowed on
  fiber_chip_coupler (mak2018 precedent: core_material only); in core_material and a layer2 note (registry gap 3).
- Group index about 1.75 of the grating Bloch mode (p.3, derived by the authors from simulated emission angles):
  `group_index` not allowed on fiber_chip_coupler (registry gap 4); in baseline notes.
- Emission / beam angles (baseline 13.4 deg at 1.46 um, 2.5 deg at 1.63 um, -0.061 deg/nm, p.3; Fig. 5(c)-(f) 13.3 ->
  5.2 deg at 1.456 um, 2.7 (text) / 2.6 (Fig. 5(d) label) -> 1.6 deg at about 1.632 um; span 10.6 -> 3.8 deg, p.11):
  `emission_angle_deg` / `steering_efficiency_deg_per_nm` are free_space_emitter only (registry gap 5); in notes, with
  the 2.7 vs 2.6 deg printed conflict.
- Coupling efficiency-bandwidth product 66.3 / 123.1 / 93.0 nm (p.11, Table 2): no parameter (registry gap 6); notes.
  The linear peak efficiencies it implies were not computed.
- Fiber 1-dB angular acceptance about +/-2.6 deg (p.11): a property of the fiber mode, no angular-tolerance parameter;
  notes.
- Meta-atom Q (Qe 27-45, Qo 16-24), required delay gradient 5.6 fs/um / 51 fs, meta-atom library (25 super-ellipses,
  1.380-1.517 um, 5.7 nm apart; 8 disks), 40 sites / 24 resonant / 95 % power: design internals of a sub-element, no
  coupler parameter; Q and delay in MS notes, site layout in core_material.
- Silicon-waveguide comparison (ng about 4.2, about 28 deg spread, about 35 nm Eq. (2) bandwidth, 18 rad, p.3-4):
  hypothetical device, no row.
- Refractive indices 1.444 / 3.475 / 1.998 (p.9): cited material values (refs. [42]-[44]), not entered.
- Fig. 5(h) power ratio, Fig. 2 / Fig. 3 meta-atom curves: no coupler parameter; not read.
- Period / fill factor / n_periods: not in the main text (Table S1).

## Missing fab / facility orgs

None. No fabrication; no acknowledgment section in the preprint; "foundry-compatible" / "following foundry design
rules" names no foundry or process, so `fab_org_ids`, `facility_org_ids` and `process_name` are empty on all rows.

## Judgment calls

(a) Eq. (2) 88 nm entered on the baseline row as `bw_1db_nm` 88, qualifier approx, `author_estimate` (not
`simulated`): an analytic model resting on an assumed matched Gaussian beam, the cited SMF-28 MFD and a group index
taken from simulated angles; the paper ties it to the baseline at 8.25 deg and 1.55 um. Alternative: drop it as a
superseded sanity check (the 95 nm full-wave value is on the same row).
(b) Full-thickness etch entered as `etch_depth_nm` 456 / 175 nm `design_target` (paper states the pattern is etched
through both layers; depth = printed thickness). Alternative: `derived`, or leave etch depth empty.
(c) Minimum-loss wavelengths not printed: 1540 nm (baseline) and 1583 nm (MS) read off Fig. 5(b) by pixel position
(+/- 8 nm), `wavelength_inferred` true (sacher2014b precedent for an unprinted simulated peak).
(d) "Band-averaged loss" window not printed: entered over each device's own 1-dB band (`statistic mean`,
`wavelength_inferred` true), because the paper averages the metasurface loss "over its 1-dB band"; the S+C+L span is the
other reading.
(e) "Worst loss across S+C+L" entered as `insertion_loss_db` qualifier le over 1460-1625 nm; band edges read from the
Fig. 5(b) shading (not printed in the text).
(f) The 6.0 deg angular half-width (p.6) and 9.2 um beam width (p.4) describe the beam leaving the bare grating, so they
sit on the baseline row (beam_divergence_deg, mfd_chip_um at the metasurface plane, not a facet); alternative: notes only.
(g) Metasurface lattice a / Y entered as `subwavelength_period_nm` (a transverse sub-wavelength lattice distinct from
the diffraction-grating period; non-zero orders evanescent in the oxide). `pitch_um` is a channel pitch and was not used.
(h) S10 rows created: the main text prints both designs' peak coupling and 1-dB bandwidth (p.13; Table 2, Fig. 6), so
each has two simulated performance metrics. Stack not stated ("a different foundry stack"), so platform empty; wavelength
1550 nm inferred from the Fig. 6 / Table 2 "near 1550 nm" grouping (bandwidth not rescaled). Polarization not stated.
(i) Grating geometry repeated on the MS row (Sec. 3.1 and Fig. 4(a) describe the MS-integrated device's stack) so the
layout template can draw it; the baseline keeps the same rows.
(j) mfd_fiber_um 10.4 um `specification` (cited SMF-28 value, the fiber the coupling overlap is computed against;
mak2018 precedent), condition says cited.
(k) Metasurface-only losses and tolerances kept in notes, not as per_component insertion_loss_db rows on the coupler
(see registry gaps 1-2).

## Registry gaps (skipped value + locator + proposed definition)

1. Loss of a sub-element of a coupler: metasurface average 0.3 dB, reflection 0.22 dB, diffraction 0.06 dB (p.11 Sec.
   3.2). Proposal: allow `excess_loss_db` on fiber_chip_coupler, "loss added by a named sub-element (metasurface,
   reflector, overlay) relative to the coupler without it, element and loss channel in condition".
2. Criterion tolerance window for thickness / gap / overlay / fiber position: 257-272 nm, 0.75-5.00 um, +/-100 nm,
   1.25 um (p.12 Sec. 4.1). Proposal: `fab_tolerance_window` style parameters (`thickness_tolerance_nm`,
   `overlay_tolerance_nm`, `fiber_position_tolerance_um`) with the criterion in condition, analogous to
   `width_tolerance_nm`.
3. Third-layer thickness and inter-layer spacing on fiber_chip_coupler: metasurface 262 nm, spacing 2.28 um, SiN-Si
   oxide 398 nm (p.8 Sec. 3.1, Fig. 4(a)). Proposal: allow `gap_nm` on fiber_chip_coupler (vertical spacing between
   guiding layers) and add `layer3_thickness_nm` / `element_height_um` (height of an embedded element above the core).
4. `group_index` on fiber_chip_coupler: about 1.75 (p.3 Sec. 2.1).
5. `emission_angle_deg` on fiber_chip_coupler: 13.4 deg at 1.46 um, 2.5 deg at 1.63 um (p.3), 13.3 / 5.2 deg at 1.456 um
   (p.11, Fig. 5(c), (e)); and an angular-dispersion parameter (-0.061 deg/nm, p.3).
6. Coupling efficiency-bandwidth product (nm): 66.3, 123.1, 93.0 (p.11, p.12 Table 2). Proposal: `ce_bw_product_nm`,
   "peak linear coupling efficiency x 1-dB bandwidth as printed".
