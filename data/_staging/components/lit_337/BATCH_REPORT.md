# lit_337 batch report

Papers: lit:cheng2018a, lit:dahlem2010, lit:bogaerts2004, lit:liao2005, lit:vos2007 (all Optics Express, open access).
Page-1 titles match the source rows; no correction / erratum files; no garbled text layers.
Result: 13 components, 70 metric rows. `merge_component_staging.py data/_staging/components/lit_337 --dry-run`:
+13 components, +70 metrics, 0 errors (the two WARN lines refer to merged rows of other papers).
verified_on 2026-11-29.

| paper | components | metric rows |
|---|---|---|
| cheng2018a | 0 | 0 |
| dahlem2010 | 4 | 36 |
| bogaerts2004 | 7 | 26 |
| liao2005 | 1 | 1 |
| vos2007 | 1 | 7 |

## cheng2018a (Photonic switching in high performance datacenters, invited review)

- 0 rows. Every device value in the text (MEMS, LCoS, SOA, InP / Si MZI and MRR switch fabrics, Si MEMS switch, Table 1)
  carries a reference, including the authors' own works ([55], [61], [67], [68], [70], [76], [81]); rule 3.
- The proposed hybrid III-V/Si switch fabric (Sec. 6, Fig. 11-12) is a concept with no quantitative device value.
- Fig. 5 (port-to-port power penalty) is "Reprinted from [68]" (D259a); Figs. 1-4, 6, 8 are reprinted from cited works.
- No fab / facility orgs.

## dahlem2010 (Reconfigurable second-order Si microring filterbanks)

Components: `dual_filterbank` (wdm.mrr, 20 rows), `counterprop_filterbank` (wdm.mrr, 6), `ring` (resonator.ring, 7),
`ti_microheater` (phase_shifter.thermo_optic, 3). One row per class for the ring / heater (D396, cross-notes).

- Fab org_mit: first-person "We fabricated" (p.11) and "We report the fabrication" (abstract), all authors at MIT RLE
  (D80b / D72). NSF MRSEC at MIT is only in the funding sentence: program acknowledgement, not a facility (D80c).
- Journal extension of the authors' CLEO 2010 paper ([14]); values kept (D408).
- Basis calls: adjacent-channel crosstalk ~45 dB `author_estimate` (below the noise floor, extrapolated from a CMT fit;
  D435); same for the counter-propagating 45 dB at +/-124 GHz (caption does not repeat the fit statement; the p.6 text
  says this level is below the noise floor). Tuning powers 7.4 / 16 / 8 mW `author_estimate` (computed from tracked
  frequency shifts x 27 uW/GHz; delivered power not measured directly, p.7). Q_i ~250k / ~130k and losses 2-2.5 /
  4.5 dB/cm `author_estimate` (extraction method and group index not stated; D403, D76). Design FSR 16 nm and power
  coupling 3.8 / 0.044 % `author_estimate` (D82a). Heater resistance 1-2 kOhm stored in ohm, `derived` (D256).
- Tuning efficiencies converted from GHz/mW to pm/mW with lambda^2 / c at ~1550 nm (sun2013b / fahrenkopf2019
  precedent): effective 37.4 GHz/mW -> ~300 pm/mW (dual filterbank row), direct 30.0 / 27.6 GHz/mW -> ~240 / ~221
  pm/mW (heater row). Kept `author_estimate`: heater powers in the Fig. 10 test are printed as "about 1.5 / 2.1 mW"
  while the paper says delivered power is not measured directly (D256a).
- Bandwidth "20 GHz" has no stated level: `bw_3db_ghz` under the unqualified-bandwidth convention (xu2008 / dumon2004),
  alternative `bw_fwhm_ghz`.
- Fig. 4 geometry (radius 6.735 um, ring 600 x 105 nm, bus 495 x 105 nm, gaps 344 / 703 nm labelled, 3 um BOX, 1 um
  HSQ) entered on the dual filterbank row; radius / width / thickness also on the ring row. Not entered on the
  counter-propagating row (the paper does not tie Fig. 4 to that chip).
- Not entered: thermal-crosstalk matrix elements 11.9 / 5.3 GHz/mW (no parameter; see gaps); design target > 30 dB at
  +/-80 GHz (design requirement); 28 uW/GHz single-ring value and 16.2 / 40 GHz/nm mode-solver sensitivities (cite
  refs. [4] / [12]); ~3.6 um heater misalignment and inter-ring frequency mismatches up to 133 GHz / 476 GHz (Table 2,
  fabrication spread of individual rings, no registry parameter; misalignment in notes only); 180 mW total
  tuning power (in the condition of the 16 mW mean row).
- Platform `soi` (strip cross-section only in the Fig. 4(b) schematic; etch not stated in text).

## bogaerts2004 (Basic structures for PICs in SOI)

Components: `wire_w500_si_etch` (4 rows), `wire_w500_deep_etch` (3), `wire_w600_deep_etch` (3) (waveguide_platform.straight,
soi_strip), `racetrack` (wdm.mrr, 2), `phc_w1_si_etch` (waveguide_platform.slow_light, 2), `gc_50nm`
(fiber_chip_coupler.grating, 9), `interference_taper` (waveguide_platform.other, 3).

- Fab org_imec on all rows: "we used the advanced CMOS research environment of IMEC, Belgium" with its 248 nm stepper
  (p.2) and acknowledgment "thanks to the people of the P-Line for the processing" (p.9) (stated place, D448;
  bogaerts2007a precedent). process_name "248 nm deep UV lithography (ASML PAS5500/750 stepper) + dry etch, 200 mm
  SOI" (printed elements; same style as bogaerts2007a). SOITEC Unibond wafers: note only.
- Not entered (cited, rule 3 / D408): 450 nm and 400 nm wire losses 0.74 / 3.4 dB/mm ([7, 4]); deeply etched W1 loss
  21 dB/mm ([4]); racetrack geometry R 5 um / 3 um straight section (sentence cites [7]; kept in label and notes only).
- Judgment call: racetrack Q = 3000 and drop efficiency > 80 % entered (sentence without citation, Fig. 5 shown here),
  but ref. [7] is the group's PTL (lit:dumon2004), whose merged racetrack row prints the same Q > 3000; same for the
  500 nm wire 0.24 dB/mm (method sentence cites [7]). Coordinator may remove as overlap (D408 applied as written keeps
  them).
- Class: racetrack `wdm.mrr` as cmp_lit_dumon2004_racetrack_adddrop (same printed device geometry); W1 PhC
  `waveguide_platform.slow_light` (mcnab2003 / xiao2022 precedent); interference taper `waveguide_platform.other`
  (single-layer width converter, dumon2004 taper precedent).
- Basis: all dB/mm losses converted to dB/cm `derived` (D82d); GC 21 % / 6.8 dB / 60 nm `derived` loopback_half
  (bogaerts2007a precedent; extraction from the fiber-to-fiber transmission, subtraction of taper / wire loss not
  stated); simulated 31 % / 5.1 dB from the Fig. 9(b) curve labels `simulated`; taper > 70 % and 1.5 dB `derived`
  (3 dB below the reference for two tapers, halved; 1.5 dB computed here).
- Wavelengths: 0.24 dB/mm at the Fig. 4(a) axis 1550-1550.5 nm (inferred); deep-etch losses at the setup laser range
  1500-1640 nm (inferred, p.4); racetrack Q at the Fig. 5 axis 1500-1640 nm (inferred); W1 "around 1525 nm" (stated,
  D393); GC peaks 1546 nm (measured) / 1550 nm (simulated) from Fig. 9(b) labels; taper 1525-1575 nm (stated range).
- Not entered: 33 % e-beam grating (different, unspecified design; no wavelength / method); > 70 % multi-layer stack
  grating (theoretical, other design); "calculated transmissions over 90 %" for the segmented-taper technique (not tied
  to the fabricated 10-section design); 50 um linear taper (no printed value); W1 lattice 500 nm / holes 320 nm (no
  parameter for waveguide_platform, in label); lithography bias 50 nm (process data, not a component metric).
- Conflict noted: segmented taper narrow end 550 nm (text, Fig. 11(a) label) vs 500 nm (Fig. 10 / 11 captions); length
  15 um (text) vs 15.4 um (Fig. 11(b) label).

## liao2005 (High speed silicon Mach-Zehnder modulator, Intel)

Component: `lensed_fiber_facet` (fiber_chip_coupler.edge, 1 row), as the lit:liu2004 precedent of the same group.

- 4.5 dB `loopback_half`, `author_estimate`, method loss_breakdown: printed total coupling loss 9 dB (two facets) inside the
  19 dB IL; split origin not stated; halved assuming equal facets. Wavelength 1550 nm inferred (eye diagrams at 1.55 um).
- Not entered, EO-modulator scope (rule 2, EO-atlas candidate, DOI 10.1364/opex.13.003129): VpiLpi 3.3 V-cm (vs 7.8 for
  the first design), ER 4.5 dB at 6 Gbps / 3.8 dB at 10 Gbps, rise / fall 57 / 54 ps and 55 / 56 ps, RC cutoff ~10 GHz
  (10.2 GHz in Fig. 4 caption), 2.4 pF / 6.5 ohm per 315 um section and 26.4 pF per 3.45 mm RF shifter, on-chip loss
  ~10 dB (3.5 dB RF, 2.5 dB bias sections, ~4 dB other), total IL 19 dB, phase-shifter waveguide losses 10 dB/cm
  (high-speed) and 2.5 dB/cm (low-speed). Coordinator question 1 below on the per-length losses.
- Not entered: driver IC data (electronics), modelled 0.68 V-cm / 2 dB projections (cited [20] / projection).
- Fab empty: no fabrication statement naming an org; acknowledgment thanks named persons for "assistance during device
  fabrication" and "backend processing" without their org; all authors at Intel (D80b; D84b needs the thanked staff to
  be of a named org). Coordinator question 2.

## vos2007 (SOI microring resonator biosensor)

Component: `racetrack_sensor` (resonator.ring, 7 rows: 3 performance, 4 geometry).

- Q > 20,000, FSR 15 nm and ~75 pm 3-dB width are printed as "easily achievable with standard CMOS processes and
  optimized design" for 500 x 220 nm, R 5 um (p.3), the device's own dimensions; entered `author_estimate`
  (D82a). The 75 pm width is consistent with the p.4 statement that 5 pm is one fifteenth of the peak width.
  Coordinator question 3 (D159 reading).
- Width stored in `linewidth_pm` (printed in pm as a 3-dB width; avoids a pm -> nm conversion of an estimate).
- Not entered (no registry parameter): bulk refractive-index sensitivity 70 nm/RIU (measured, Lorentzian fits, three
  repeats, Fig. 2), minimal detectable shift 5 pm, detection limit 1e-5 RIU, 10 ng/ml avidin, 0.7 fg / 1 fg mass
  (theory). Measured resonance near 1545.6 nm (Fig. 1(b)) not entered.
- Fab empty: fabrication "with standard CMOS processing, in particular deep ultraviolet lithography", process cited to
  refs. [11] / [12]; no org named (D80b, D433). Platform `soi` (etch depth not stated).
- Grating couplers used for coupling are cited to [11] (no values).

## Missing fab / facility orgs

None. org_imec, org_mit exist; Intel (org_intel) not used (no fab statement).

## Registry gaps (skipped value + locator + proposed definition)

1. `bulk_sensitivity_nm_per_riu` (resonator, wdm): vos2007 70 nm/RIU, p.4 Sec. 4, Fig. 2. "Resonance wavelength shift
   per refractive-index unit of the surrounding medium (bulk), as reported; analyte in condition."
2. `thermal_crosstalk_ghz_per_mw` (phase_shifter, resonator): dahlem2010 11.9 / 5.3 GHz/mW, p.10 Eq. (2). "Resonance
   shift of a neighbouring (non-target) resonator per mW of heater power (which heater / ring in condition)."
3. Possible: `tuning_efficiency_ghz_per_mw` (resonator, wdm, phase_shifter) to keep frequency-domain tuning
   efficiencies without a lambda^2 / c conversion (dahlem2010 37.4 / 30.0 / 27.6 GHz/mW, p.10-11).
4. Possible: `detection_limit_riu` (resonator): vos2007 1e-5 RIU, p.4 Sec. 4 (sensor figure of merit; may be out of
   component scope).

## Coordinator questions

1. liao2005 phase-shifter waveguide losses 10 / 2.5 dB/cm (p.4): treated as EO-modulator scope (loss of the doped MOS
   phase-shifting sections, no EO-atlas host row). Recommendation: keep out, list as EO-atlas candidate; alternative a
   `waveguide_platform.straight` row per section.
2. liao2005 fab: empty (no org stated). Recommendation: keep empty; org_intel only if the coordinator reads the
   fabrication-assistance thanks as Intel staff (D84b).
3. vos2007 Q / FSR / width: entered `author_estimate`. Recommendation: keep (dimensions match the device); delete under
   D159 if the "easily achievable ... optimized design" sentence is read as generic.
4. bogaerts2004 racetrack Q / drop efficiency and 0.24 dB/mm: kept (no citation in the value sentence) despite overlap
   with lit:dumon2004 (ref. [7]). Recommendation: keep per D408 as written.
