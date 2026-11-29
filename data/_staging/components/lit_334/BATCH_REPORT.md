# Batch lit_334 report

Papers: lit:chen2012b, lit:jiang2018b, lit:chen2014a, lit:wu2018b. Verified 2026-11-29.
Totals: 12 components, 64 metric rows. `merge_component_staging.py data/_staging/components/lit_334 --dry-run`:
+12 components, +64 metrics, 0 errors (the two warnings printed concern merged rows of other sources).

Page-1 checks: each cached text is the paper of its source row; none is a correction or erratum. chen2012b (Optics
Express 20, 22819), jiang2018b (Optics Express 26, 17680) and chen2014a (Optica 1, 112) are the journal PDFs. wu2018b
is the arXiv v1 preprint 1806.00099 of the Optics Letters paper; its page-1 title is "Lithium niobate micro-disk
resonators of quality factors above 10^7" (same title, same authors), journal fields still "XX Month XXXX"; values
were entered only from the preprint. No component rows existed for any of the four sources.

## lit:wu2018b (LN microdisk, Q above 10^7, arXiv preprint) - 3 components / 10 metrics

- `cmp_lit_wu2018b_ln_microdisk_d140` (resonator.disk, suspended_lnoi per D812): Q 1.46 x 10^7 at 773.49 nm
  (q_loaded, Lorentz fit, measured), FSR 0.45 nm (772.8-773.9 nm), notch about 2.1 dB (extracted_from_figure, Fig.
  3(b), dip about 0.62 of the normalized transmission), radius 70 um (derived from the 140 um diameter), film 900 nm
  and SiO2 2 um (design_target, D402), wedge angle 9.5 deg (SEM, measured).
- `cmp_lit_wu2018b_ln_microdisk_shg` (frequency_converter.shg): 2.3 %/W (printed 2.3 x 10^-5 /mW, derived unit
  conversion, D256), pump 1561.2 nm quasi-TM, SH 780.6 nm quasi-TE, reference plane not stated.
- `cmp_lit_wu2018b_ln_microdisk_raman` (laser.other, wang2021 precedent): thresholds 0.85 / 1.33 uW of SH power for
  Raman lines S1 / S2 (derived uW -> mW). D396 cross-notes on all three rows.
- Not entered: Raman conversion efficiencies 0.28 % / 0.22 % (no parameter, see registry gaps); Raman shifts 152 /
  239 cm-1 (material constants, ref. 21); Q 3 x 10^6 at 976 nm and 10^7 near 1.5 um (ref. 10, cited); earlier SHG disk
  with Q 10^5 (ref. 20, cited); setup instruments (tunable lasers, EYDFA, spectrometer).
- Fab / facility: fab empty (first-person fabrication, but authors at SIOM (CAS), East China Normal University,
  Zhejiang University and UCAS; gao2021 precedent); no facility (funding list only). Wafer supplier "NANOLN, Jinan
  Jingzheng Electronics Co., Ltd" in notes (maps to org_jinan_jingzheng_electronics if ever needed; supplier only).
- Judgment calls: (1) Raman lines as laser.other although the paper says "Raman scattering" (it reports thresholds and
  linear above-threshold slopes; wang2021 / ding2026 class). (2) Wedge angle stored as sidewall_angle_deg 9.5 (angle to
  the disk plane, gao2021 / lee2012 convention). (3) Notch depth read off Fig. 3(b) (luo2017 precedent).

## lit:chen2014a (hybrid Si / LiNbO3 EO ring modulator) - 1 component / 13 metrics

- `cmp_lit_chen2014a_si_ln_ring_r15` (resonator.ring, lnoi_loaded_si): loaded Q 14,000 (measured), FWHM 13.7 GHz
  (linewidth_mhz 13700, derived GHz -> MHz), group index 4.0 (author_estimate: origin not stated, xu2007a precedent),
  resonance tuning 3.3 pm/V (derived 66 pm / 20 V, D80a; EO-atlas candidate, guarino2007 precedent), notch about 10.5
  dB at 0 V (extracted_from_figure, Fig. 4), geometry R 15 um, ring / bus width 500 nm, slab 45 nm, etch depth 205 nm
  (printed "rib height"), Si 250 nm, BOX 1 um, gap 200 nm (design_target). Wavelength of the Q / FWHM / ng / tuning
  rows: the single Fig. 4 resonance read off the axis (about 1551.8 nm), marked inferred; polarization TE.
- EO-atlas candidates, not entered (rule 2; the EO atlas has no row for this DOI): VpiL 9.1 V cm, EO 3-dB bandwidth
  about 5 GHz, 5.2 dB intensity swing at 1551.856 nm for -5 to 5 V, eye ER 4.7 / 4.5 / 4 / 3 dB at 1 / 4.5 / 5 / 9 Gb/s,
  4.4 pJ/bit (0.4 / 1.8 / 2.2 pJ/bit from CJ / CP / COX), total fiber-to-fiber IL 4.3 dB, RC model from S11 (Fig. 5(b)).
- Not entered: cantilever-coupler 3 dB and waveguide 1.3 dB split of the 4.3 dB (the sentence cites refs. 18, 20, 21,
  D80i: cited unless clearly own; no coupler row created); simulated n_eff 2.66, 11 % LN power fraction (no parameter);
  LN film surface roughness 6 nm (no parameter); r13 / r33 bulk coefficients (cited).
- Fab / facility: fab empty (passive process description, all authors at The Ohio State University, D80b); no facility
  (ARO funding only).
- Judgment calls: (1) Platform lnoi_loaded_si as the EO atlas files Si waveguides under a bonded LN film (tan2024-a,
  weigel2018-a), although 89 % of the mode is in the Si rib; soi_rib with the LN film in `cladding` is the alternative.
  (2) "205 nm rib height" on a 45 nm slab of a 250 nm layer entered as etch_depth_nm with the printed wording in notes.

## lit:chen2012b (variational design of adiabatic waveguide connections) - 3 components / 8 metrics

- `cmp_lit_chen2012b_adiabatic_sbend` (waveguide_platform.bend, silica): insertion loss about 0.05 dB per S-bend
  (intercept of the Eq. (19) OBR backscatter-ratio fit, measured, method ofdr, scope per_component), surface-scattering
  loss 1.8 dB/m -> 0.018 dB/cm (author_estimate: model of ref. 5 with cited AFM roughness data), narrowest width 10 um
  and length about 1 cm (derived unit rescale).
- `cmp_lit_chen2012b_clothoid_sbend` (waveguide_platform.bend, silica): about 2.5 dB (OBR step across the bend,
  tapered-fiber coupled to the interior arc).
- `cmp_lit_chen2012b_spiral_7m` (waveguide_platform.straight, silica): about 0.35 dB/m -> 0.0035 dB/cm (fit slope,
  derived unit conversion), width 170 um, physical length 7 m.
- Wavelength: none stated for the Fig. 4 / Fig. 6 measurements; band cl_band marked inferred from the stated
  1536-1598 nm spectral test and "telecommunication band" (rule 8).
- Not entered: Fig. 5 per-wavelength intercepts of the 1 m spiral (about -0.17 to +0.13 dB with about +/- 0.1 dB error
  bars; unphysical negative values, the paper reads them only as "weak variation"); 0.08 dB/m over 27 m and other
  ultra-low-loss figures (refs. 4-6, cited); design-curve coefficients (no metric).
- Fab / facility: fab empty ("fabricated via procedures outlined in Ref. [5]", passive, no org). Kavli Nanoscience
  Institute at Caltech is named in the acknowledgment list next to DARPA and IQIM / NSF funding: not entered as a
  facility (D611 yang2018a precedent, D83e).
- Judgment calls: (1) The 1.8 dB/m scattering estimate is computed for this S connection from a cited model and cited
  AFM data: entered as author_estimate (rule 4) rather than dropped under rule 3; the auditor may rule otherwise.
  (2) OBR (Luna OBR 4400, ref. 30 OFDR) filed as method ofdr.

## lit:jiang2018b (low-loss, low-crosstalk multimode Euler bend on Si) - 5 components / 33 metrics

- `cmp_lit_jiang2018b_euler_sbend` (waveguide_platform.bend, soi_strip): measured excess loss < 0.5 dB, 1520-1610 nm,
  TM0-TM3 (insertion_loss_db per_component, method reference_structure, measured, D441 / D167: no subtracted number
  printed), width 2.36 um, Rmin 25 um, Si 220 nm, BOX 2 um.
- `cmp_lit_jiang2018b_euler90` (waveguide_platform.bend, fabricated as the S-bend building block, D80e): simulated
  excess loss < 0.04 dB over 1500-1600 nm, TM0-TM3; geometry as above.
- `cmp_lit_jiang2018b_arc90_r45` (waveguide_platform.bend): simulated excess loss about 1.5 / 1.5 / 0.3 / 0.3 dB for
  TM0-TM3 (span from the Fig. 5 axis, inferred), R 45 um.
- `cmp_lit_jiang2018b_mux_demux_ref` (mode_converter.mdm_mux, test structure): MUX + straight bus + DEMUX excess loss
  0.2-5 dB and crosstalk about 20 dB (scope de_embedded, grating couplers normalized out; band inferred).
- `cmp_lit_jiang2018b_mdm_link_euler_sbend` (mode_converter.mdm_mux): PIC with the Euler S-bend: crosstalk at 1550 nm
  about 26.1 / 21.4 / 19.2 / 19.2 dB (TM0-TM3), TM0 / TM1 > 20 dB over 1520-1610 nm, TM2 / TM3 worst about 18 dB,
  higher-order-channel excess loss 2-5 dB above 1580 nm.
- Not entered: every crosstalk value of the bends themselves (measured S-bend < -20 dB, p.9 / p.1; simulated Euler
  90-deg bend < -25 dB, p.6; simulated arc bend about -5 / -5 / -10 / -12 dB, p.6): crosstalk_db is not allowed for
  waveguide_platform (registry gap); Rmax 600 um and Reff 45 um (no parameter, in labels / notes); simulated Rmin
  sweep (15 / 20 / 25 / 30 um, Fig. 3) and FDE excitation ratios (Fig. 2) beyond the chosen design; measured arc S-bend
  (Fig. 10: "high excess losses", no number).
- Fab / facility: fab empty ("were fabricated on an SOI wafer", passive; all authors at Zhejiang University, D80b);
  no facility (funding list only).
- Judgment calls: (1) The measured "< 0.5 dB" is stated for the S-bend in the abstract / conclusion and for "the present
  90-deg Euler-bend" on p.9: entered once on the S-bend row with both wordings in notes. (2) The 90-deg Euler bend and
  90-deg arc bend get their own rows (simulated values only), row_kind fabricated because both exist on the chip inside
  the S-bends (D80e). (3) System-level link values kept on a separate mode_converter.mdm_mux row (chang2018c reference
  MDM system precedent) so the bend row carries only the bend's value.

## Missing fab / facility orgs

None: no paper in this batch names a fabricating org or a shared facility as a place of work (the Kavli Nanoscience
Institute in chen2012b appears only in the funding acknowledgment list, p.11).

## Registry gaps (skipped values with locators)

1. `crosstalk_db` for `waveguide_platform` (multimode bends). Skipped: jiang2018b Euler S-bend measured < -20 dB over
   1520-1610 nm, TM0-TM3 (p.9; p.1 Abstract); Euler 90-deg bend simulated < -25 dB over 1500-1600 nm (p.6, Fig. 4);
   arc 90-deg bend R 45 um simulated about -5 / -5 / -10 / -12 dB for TM0-TM3 (p.6, Fig. 5). Proposed definition:
   "inter-mode crosstalk suppression magnitude of a multimode waveguide element (bend, taper), positive dB; launched
   and coupled modes in condition".
2. A percentage conversion / slope efficiency for `laser` (Raman and other optically pumped lasers). Skipped: wu2018b
   Raman S1 0.28 % and S2 0.22 % from the slopes of Raman power vs SH power (p.3, Fig. 4(c, d)). Proposed: widen
   `power_conversion_efficiency_pct` to laser with the definition (slope vs absolute, pump plane) in condition.
3. Geometry only (no value lost from a performance row): a maximum curvature radius / effective radius for Euler bends
   (jiang2018b Rmax 600 um, Reff 45 um, p.4-6) has no parameter; kept in labels and notes.
