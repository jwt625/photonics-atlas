# lit_335 batch report

Distilled 2026-11-29. Papers: lit:li2017b, lit:hosseini2009, lit:cheben2006 (Optica open-access journal PDFs).
Result: 14 component rows, 99 metric rows. `merge_component_staging.py --dry-run`: +14 components, +99 metrics,
0 errors, no warnings for this batch. Page-1 titles match the source rows for all three; none is a correction /
erratum; `garbled_text_layer` false for all. Only what each paper reports itself was entered (rules 1 and 3); no
value was taken from the citing papers' benchmark tables.

## lit:li2017b (Optica 2017, octave-spanning soliton combs in Si3N4 microrings)

Components 5, metric rows 18.

- `cmp_lit_li2017b_ring_w1760` resonator.ring (Fig. 3 device, 1760 x 603 nm): q_intrinsic about 1e6 and q_external
  about 6e5 (p.7, "estimated from the linear transmission measurement"; author_estimate, D403), fsr_ghz 1000 (p.2
  design statement, author_estimate), radius 23 um outer (design_target), width 1760 nm / thickness 603 nm (measured:
  SEM / ellipsometry, 1 sigma 10 / 2 nm), thermal_time_constant_us about 3.4 (simulated: FEM, p.3 / p.7).
- `cmp_lit_li2017b_ring_w1750` resonator.ring (Fig. 7 device, 1750 x 623 nm): Fig. 8(a) labels TE1 Qi 2e6 / Qc 5e5
  and TM1 Qi 2e6 / Qc 1.2e5 (author_estimate, D403), fsr_ghz, radius, width, thickness.
- `cmp_lit_li2017b_comb_multisoliton`, `cmp_lit_li2017b_comb_single_soliton` laser.comb (D396 cross-notes to the
  rings): channel_spacing_ghz about 1000 (line spacing given as the 1 THz ring FSR; chang2020a precedent).
- `cmp_lit_li2017b_facet_lensed_fiber` fiber_chip_coupler.edge: insertion_loss_db about 6 per facet (measured, D167;
  band c_band inferred from the pump near 1554.9 nm on the Fig. 3(a) axis).

Values not entered and why:
- D2/2pi = 25 +/- 2 MHz (p.4, Fig. 3(b) inset) and 53 +/- 2 MHz (p.8, Fig. 7(b) inset): dispersion is not a registry
  parameter (D81, D250).
- Octave span, dispersive waves near 1.06 / 2.06 um (p.4) and 2.27 um (p.8), soliton-access pump powers 40 +/- 5 mW,
  80 +/- 10 mW, 120 +/- 15 mW on chip: no registry parameter (comb span rejected D81); pump powers are in comb notes /
  conditions. They are operating points, not thresholds, so not pump_threshold_mw.
- Thermal triangles about 120 pm (80 mW) and of the order of 100 pm; maximum nonlinear shifts 25 pm / 35 pm
  (simulated); K_eff 0.6 / 0.06 / 3.6 / 3.8 (model parameters): no parameter / not component metrics.
- Beat-note linewidths "a few megahertz", limited by the pump and reference lasers (p.4): not a device property.
- Design statements (thickness around 600 nm, widths 1750-1800 nm, Fig. 2(a) computed dispersion): not entered.
- Supplement 1 (thermal model, thermal decay rate details) is not in the cached text.

Missing fab / facility orgs: none. No fabrication statement; the acknowledgment names only the layout software
(Nanolithography Toolbox, NIST CNST, p.10); fab and facility left empty (D80b).

Judgment calls:
- Radius 23 um and FSR 1 THz are stated for the paper's microrings generally (p.2-p.3), not per device; entered on
  both ring rows (and the comb line spacing on both comb rows) with notes. A coordinator may prefer them on the Fig. 3
  ring only.
- Fig. 8(a) Q labels and the p.7 Q estimates kept author_estimate (D403): fit model and coupling regime not shown;
  the text calls the TM1 mode "severely overcoupled" (p.8) without saying how this was determined.
- Polarization of the Fig. 3 ring Qs not stated (left empty). Fig. 8(a) wavelengths entered as the axis span
  1555.24-1555.34 nm (inferred).

Registry gaps: dispersion D2/2pi (MHz) for resonator / laser.comb (two values above; D81 / D250 deferred it, no new
proposal beyond the record); comb span (rejected D81).

## lit:hosseini2009 (Optics Express 2009, visible Si3N4 microdisks)

Components 2, metric rows 24.

- `cmp_lit_hosseini2009_disk_r20` resonator.disk: q_intrinsic 6.1e5 for TE2,328 (doublet fit, measured; D403 /
  D455 stanfield2019 precedent: Qext is a fit parameter), Qs 6.2e5 and Qext 8.6e5 (Fig. 2(b) labels,
  extracted_from_figure), Table 1 q_intrinsic TE1 5.1e5 / TE3 2.0e5 / TE4 1.1e5 (measured, 652-660 nm scan), Table 1
  FSR 1.64-1.69 nm per radial family (simulated, see below), geometry: radius 20 um, Si3N4 203 nm, pedestal 50 nm,
  sidewall 85 deg (SEM, measured), gap 190 nm, waveguide 380 nm, BOX 6 um.
- `cmp_lit_hosseini2009_disk_r100` resonator.disk: q_intrinsic about 3.4e6 (author_estimate, see below), radius
  100 um and the geometry the paper states is the same as the R 20 um disk.

Values not entered and why:
- Table 1 simulated normalized mode volumes (352 / 470 / 515 / 670 (lambda/n)^3), Q/V and simulated n_disk: no
  registry parameter (mode volume; earlier registry candidate D430) / simulated effective index.
- Fig. 2(b) Q_beta = 7.2e5 (back-scattering coupling Q): no parameter; not converted to a mode splitting.
- Fig. 6 simulated Qc vs waveguide width and effective-index curves: unlabelled, not entered.
- Critical coupling "demonstrated" (abstract, p.3): no number printed; dip depths in Fig. 2(a) not read (sparse lines).
- Ellipsometric index n about 2.07 at 655 nm (p.6): material property, in core_material only.

Missing fab / facility orgs: none missing. "The LPCVD deposition was done at the LioniX foundry" (p.3): film
supplier, note only (rule 12); in 2009 this is LioniX BV (registry keeps it separate from LioniX International, D422)
if the coordinator wants an org on it. Fab org_georgia_institute_of_technology on both rows (see judgment call).
Acknowledgment: AFOSR contract only.

Judgment calls:
- Fab: first-person "we fabricated and characterized microdisks with a radius of 100 um" (p.6), all authors at
  Georgia Tech; the R 20 um disk is from the same process (Sec. 2, mostly passive, first-person "We expect" on the
  e-beam roughness). Georgia Tech entered on both rows, borderline for the R 20 um row (D80b).
- Table 1 FSR entered as simulated: the caption marks only Q as measured, the text says Table 1 results are
  calculated with FEM (p.5) and Fig. 2 matches the measured spacing to "the FEM simulation data in Table 1".
- R 100 um Qo about 3.4e6 author_estimate: Fig. 3(b) shows a single-Lorentzian fit of a 0.6 dB dip and the paper
  does not say how the intrinsic Q was separated from the loading for this disk (D403). R 20 um Qo kept measured
  because the doublet fit carries Qext explicitly.
- Film thickness 203 nm design_target (LioniX deposition, "200 +/- 3 nm", D402); 203 nm appears in Table 1 and the
  Fig. 1(a) caption without a stated method. Gap 190 nm and waveguide width 380 nm design_target (no measurement
  method stated).
- Wavelengths of the Fig. 2(b) / 3(b) resonances read from the plot axes (653.28 nm, 654.067 nm, inferred); Table 1
  rows carry the 652-660 nm scan range.

Registry gaps: mode volume in (lambda/n)^3 for resonators (Table 1, four simulated values; proposed
`mode_volume_lambda_n3`, unit 1, resonator, already a D430 candidate).

## lit:cheben2006 (Optics Express 2006, subwavelength-grating fiber-chip coupler, 2D FDTD design)

Components 7, metric rows 57. All rows `row_kind: design`, platform soi, basis simulated / design_target / derived;
no fabricated device in the paper.

- Table 1 structures A, B, C, D (+ E), F, G, H as fiber_chip_coupler.edge: coupling_efficiency_pct and
  insertion_loss_db (scope per_coupler, 1550 nm, TE for A-G per the Fig. 2 caption, TM for H per the Fig. 3 caption),
  length_um, subwavelength_period_nm (derived from um), n_periods, fill_factor (duty-ratio chirp 0.1-1, H 0.33-1),
  core_thickness_nm 300 (derived).
- Structure E is the same taper as D with a high-NA fiber input ("Using the same taper", p.6): entered as a second
  operating point on the D row (81.4 %, 0.89 dB), not a separate component (rule 9). D also has back_reflection_db 35
  (return loss -35 dB, 0.03 % reflected), tip_width_nm 30 (w1) and width_nm 300 (w2, derived).
- H: text values 65.2 % / 1.85 dB at 1550 nm and 66.2 % / 1.79 dB at 1570 nm, wdl_db 0.05 over 1550-1570 nm.

Values not entered and why:
- Fiber misalignment penalties for D: +0.07 dB at +/-1 um, +0.47 dB at +/-2 um transverse, +0.24 dB at +/-2 deg
  angular (p.6, abstract): no registry parameter (tol_1db_* is the 1-dB misalignment; D81 / D250 deferred other
  tolerance levels). In the D component notes.
- Excess loss of F over D from the pitch change, 0.03 dB (p.6): a difference between designs, not entered.
- Intermediate taper width w = 150 nm (D, p.6): no registry parameter; in notes. Taper end widths of B, C, F, G not
  stated, not entered.
- Fig. 3(b) labels "0.1 x 0.1 um2" (fiber-end segments of H): the dimension each number refers to is not stated, not
  entered. SiO2 cladding thickness 6 um: not stated whether upper, lower or both claddings; in core_material only.
- Fig. 2 window dimensions (13 um x 40 / 50 um) are simulation-window sizes, not device geometry.

Missing fab / facility orgs: none (design-only paper; authors at NRC Canada IMS; acknowledgment thanks one person
for discussions).

Judgment calls:
- Printed conflict for H (D417): Table 1 65.4 % / 1.8 dB vs text 65.2 % (1.85 dB) at 1550 nm; the text values with
  their stated wavelengths are entered and the conflict is in the component notes.
- Fiber MFD (10.4 um SMF-28, 5.9 um high-NA) entered in `condition` (simulation input), not as mfd_fiber_um.
- Subtype edge (SWG spot-size converter at the chip facet).

Registry gaps: excess coupling loss at a stated misalignment (e.g. `misalignment_penalty_db` with the offset in
condition; three simulated values above). Low priority: D81 / D250 already deferred non-1-dB tolerances.
