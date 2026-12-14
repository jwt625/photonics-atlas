# lit_604 batch report

Distilled 2026-12-13. Papers: lit:li2019b, lit:lee2012b, lit:wang2019f. Validation: `merge_component_staging.py
data/_staging/components/lit_604 --dry-run` -> +12 components, +52 metrics, +0 attributes, 0 errors (the 5 warnings are
existing rows of other papers). No modulator rows, so no `component_attributes.csv`. Page-1 titles match the source rows
for all three papers. No values from comparison tables or cited works were entered.

## lit:li2019b (arXiv 1901.07742 v1, preprint of Science 2019; 33 pages incl. supplement)

Components 6 (1 fabricated, 5 design) / metrics 20.

- `cmp_lit_li2019b_slm_3l3p` (micro_optics.metalens, platform other, fabricated): 10 metrics. Measured -1-order
  deflection efficiency 36 % best case at 663 nm (p.13; abstract ">35%"); +1-order peak about 26 % near 661 nm at 12 V
  read from Fig. 4(c) (extracted_from_figure); simulated ~48 % at about 665 nm (Fig. 2(c), p.13) and Table S1 3L3P
  53.7 % at 662.5 nm, simulated total transmission 0.834 -> IL 0.79 dB (simulated, converted); nanodisk diameter 270 nm,
  height 205 nm, pixel pitch 1.14 um (design_target); device region 120 x 100 um -> 12000 um2 (derived); TiO2 film AFM
  roughness about 1.0 nm rms (measured).
- `cmp_lit_li2019b_slm_design_3l{1,2,5,7,9}p` (row_kind design): Table S1 sibling designs (n nanoantennas per pixel),
  each with simulated -1-order efficiency and simulated total transmission converted to IL (2 metrics each).
- Fab: org_a_star_institute_of_materials_research_and_engineering on the fabricated row (first-person Methods "We start
  with a commercial ITO-coated conductive glass slide", p.25; all six authors at IMRE, p.1). No facility, no process name.
- Not entered (no registry parameter for micro_optics): measured deflection angle 11 deg and field of view 22 deg
  (p.6, p.14), nanodisk lattice period 360 nm (p.10), LC cell thickness 1.5 um, drive voltages 12 V / 13 V (p.12, Fig. 4
  caption), simulated first-order angles of Table S1 (38.07 / 17.94 / 11.80 / 7.05 / 5.04 / 3.92 deg). Simulated unit-cell
  transmittance 60-90 % of the homogeneous arrays (Fig. 2(a), p.9) not entered (unit-cell study, not a device). ITO
  glass transmittance > 87 % and ~100 ohm/sq (substrate, notes). Fig. S4 transmission spectrum: no printed values.
- Preprint caveat: all numbers from arXiv v1; the Science version may differ (noted on every row).

## lit:lee2012b (JLT 2012, 7 pages)

Components 4 / metrics 12.

- `cmp_lit_lee2012b_mcf_7core_gi_mmf` (waveguide_platform.straight, platform other): core-to-core crosstalk > 40 dB
  (printed "below -40 dB", 850 nm, 100 m, measured, p.2 Sec. II.B / Fig. 1); additional cladding-mode crosstalk > 20 dB
  ("still less than -20 dB", origin not stated -> author_estimate).
- `cmp_lit_lee2012b_gi_mmf_26um_dmd_fiber` (waveguide_platform.straight, test_structure): DMD 0.12 ps/m over 300 m
  entered as dgd_ps 36 (derived, 0.12 x 300), near 850 nm.
- `cmp_lit_lee2012b_vcsel_array_hex6` (laser.vcsel, platform empty): n_channels 6, bank output 13 mW at 3 V (measured),
  > 2 mW per VCSEL (author_estimate, "assuming identical performance"), 20 Gb/s open eye after 100 m (measured), 4.6
  pJ/bit and 0.55 W per bank of six (both incl. the driver IC, measured).
- `cmp_lit_lee2012b_pd_array_hex6` (photodetector.vertical, platform empty): diameter 21 um (absorber_width_um),
  n_channels 6, 20 Gb/s with BER 1e-12 and open eyes (PD + commercial TIA, measured).
- Not entered: VCSEL / PD properties credited to ref. [20] and the earlier receiver IC result (ref. [15], 10 Gb/s);
  receiver sensitivities in OMA at BER 1e-12 (-12.3 to -10.8 dBm at 16 Gb/s, -10.5 to -8.8 dBm at 20 Gb/s, p.4 / Fig. 9);
  per-core OMA -3.0 to -0.8 dBm at the fiber output (p.5); timing margins in UI (p.4, p.5); receiver power 650 mW and
  10 pJ/bit full link (receiver / link values, p.5); IBM 130 nm CMOS ICs (electronics). Fiber geometry (26 um cores, 39 um
  pitch, 125 um cladding) is in core_material only (no fiber-geometry parameter).
- Fab: all rows empty. VCSEL / PD arrays "have been designed and fabricated" (passive, no org; two Emcore authors);
  fiber "was made from seven graded-index OFS LaserWave fiber core rods" (no maker named; four OFS authors). The
  transmitter Sec. III is the journal extension of the authors' 2010 conference papers (refs. [14], [15]); its values are
  kept as the paper's own.
- Format of the data signals is not printed (no "NRZ" entered).

## lit:wang2019f (Optica 2019, 6 pages; supplement not in this copy)

Components 2 / metrics 20.

- `cmp_lit_wang2019f_mems_grating_opa_160x160` (free_space_emitter.other, platform other): beam divergence 0.042 /
  0.031 deg measured and 0.040 / 0.027 deg theoretical (simulated), FOV 6.6 / 4.4 deg (measured; Fig. 5(a) spots span it),
  MSSR 17.7 / 14.0 / 12.4 / 10.8 / 14.8 dB at the five Fig. 5(c) angles (slsr_db, measured), optical efficiency 16 % of
  the uncoated gratings (author_estimate, origin not stated), n_channels 25600, pitch 19.1 / 20 um, period 955 nm,
  aperture 3.1 x 3.2 mm -> footprint 9.92e6 um2 (derived).
- `cmp_lit_wang2019f_mems_grating_phase_shifter` (phase_shifter.mems, platform other): v_pi_v 10.5 V (+/-0.5 um measured
  at 10.5 V = +/-pi), mech_resonance_khz 55 (measured, holographic microscope), rise_time_us 5.7 (author_estimate).
- Not entered: abstract's 85 % optical efficiency for 1200-1700 nm (optimized / metal-coated grating design in
  Supplement Fig. S2, not this device; in notes); "Cal" static hologram array 87.7 % optical contrast (no parameter;
  geometry-only otherwise, so no row); projected 26.7 x 24.8 deg FOV of a 3 um pitch OPA at 1260 nm (not built); array
  fill factor 84.7 % (fill_factor is the grating tooth fraction, so notes only); actuation force 0.21 uN; comb / spring
  widths 300 nm (notes); Eq. (1) +/-3.29 / +/-2.22 deg (notes).
- Fab: empty ("has been fabricated using an eight-mask surface-micromachining process", no org named). BSAC appears only
  under Funding (grant, not a facility). No process_name (the printed "eight-mask surface-micromachining process" names
  no foundry flow; in core_material).

## Judgment calls for the auditor

1. li2019b class: `micro_optics.metalens` following the merged zhang2021i reconfigurable Huygens-metasurface deflector
   (deflection efficiency as coupling_efficiency_pct, per_component, direct). Alternative `modulator.free_space` with
   eo_effect orientational: rejected because the paper reports no Vpi, ER, bandwidth or other modulator parameter, so the
   row would carry no performance metric. Scope D411 / D424: lithographic chip-scale metasurface on ITO glass (shalaginov2021,
   lai2025 precedent), unlike the mcmanamon1996 bulk LC phased arrays.
2. li2019b 36 % condition: the text names 12 V as the optimum of the left configuration, but in Fig. 4(c)-(d) the -1 order
   reaches ~0.36 only in panel (d) (13 V, reverse configuration); the condition says "optimum voltage of the
   configuration" and the note explains. The Fig. 4(c) +1-order 26 % reading is optional.
3. li2019b pitch_um 1.14 for the SLM pixel pitch (electrode + gap): pitch_um is defined as channel pitch; an SLM pixel is
   an addressable channel. Dimensions kept design_target although the paper says they were "verified" by SEM (no SEM
   numbers printed).
4. li2019b fab IMRE from first-person Methods + single-institute author list (rule 12 first-person clause); borderline.
5. li2019b Table S1 design rows (5) added as sibling designs with simulated values; total transmission converted to IL
   (simulated, D1186). Table S1 (53.7 %) and text (~48 %) disagree for the same design; both entered as simulated with
   notes rather than choosing.
6. lee2012b DMD as dgd_ps 36 ps (0.12 ps/m x 300 m, derived) on a separate single-core test-fiber row; alternative: notes
   only (registry gap below).
7. lee2012b energy 4.6 pJ/bit and 0.55 W on the VCSEL row include the driver IC (condition says so); the receiver 650 mW
   was not put on the PD row because it is dominated by the commercial TIA chips.
8. wang2019f MEMS OPA in scope (lithographic MEMS chip, sayyah2015 OPA / D424 logic) as free_space_emitter.other plus a
   phase_shifter.mems element row (D396, abediasl2015 precedent). v_pi_v 10.5 V `measured` although the phase is computed
   from the measured displacement; rise time 5.7 us `author_estimate` (the main text says "corresponding to" the 55 kHz
   resonance; the abstract lists it next to measured values; supplement absent). FOV 6.6 x 4.4 deg `measured` though it
   equals 2x the Eq. (1) theory.
9. wang2019f 16 % optical efficiency `author_estimate` (origin not stated).

## Registry gaps (skipped value + locator + proposed definition)

- micro_optics deflection angle: li2019b 11 deg measured (p.6, p.14), Table S1 simulated angles. Proposal: widen
  `emission_angle_deg` (or a new `deflection_angle_deg`: angle of the deflected order from the normal) to micro_optics.
- micro_optics field of view / steering range: li2019b 22 deg (p.6). Proposal: widen `steering_range_deg` to
  micro_optics.
- micro_optics lattice period: li2019b 360 nm (p.10). Proposal: widen `period_nm` to micro_optics (metasurface lattice).
- Tunable-metasurface drive voltage: li2019b 12 V / 13 V for optimum deflection (p.12, Fig. 4 caption). Proposal:
  `drive_voltage_v` (dc voltage at the stated operating point) for micro_optics / free_space_emitter.
- Receiver sensitivity: lee2012b OMA at BER 1e-12, -12.3 to -10.8 dBm (16 Gb/s), -10.5 to -8.8 dBm (20 Gb/s) (p.4,
  Fig. 9). Proposal: photodetector `sensitivity_oma_dbm` (OMA at the stated BER, rate and amplifier in condition).
- OMA of a directly modulated laser: lee2012b -3.0 to -0.8 dBm per core at the fiber output (p.5). Proposal: widen
  `oma_dbm` to laser.
- Differential mode delay per length: lee2012b 0.12 ps/m (p.2). Proposal: `dmd_ps_per_m` on waveguide_platform (radial
  mask width in condition), if dgd_ps is not accepted for DMD.
- Hologram optical contrast: wang2019f 87.7 % (p.2). Proposal: free_space_emitter `pattern_contrast_pct` (fraction of
  diffracted power inside the target pattern).

## Missing orgs

None. IMRE is `org_a_star_institute_of_materials_research_and_engineering`. Named but not fab / facility (notes only):
Latech Scientific Supply (ITO glass supplier, li2019b p.25), Merck (E7), OFS (fiber core rods, lee2012b p.2), IPtronics
(commercial TIA chips, lee2012b p.4).
