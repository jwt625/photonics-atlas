# lit_566 batch report

Distilled 2026-12-11 (verified_on 2026-12-11). Papers: lit:galiev2020, lit:galiev2018, lit:inoue2019, lit:itoh2022.
Totals: 7 components, 49 metric rows, 0 attributes. `merge_component_staging.py data/_staging/components/lit_566 --dry-run`:
+7 components, +49 metrics, 0 errors (the 5 warnings printed are pre-existing duplicates in other papers' merged rows).
Page-1 titles checked: each cached text is its source row's paper. No existing rows for these four sources in
`data/components/`.

## lit:galiev2020 (Phys. Rev. Applied 2020, arXiv v1 text): 0 components, 0 metrics

- Theory paper (self-injection-locking optimization model). Its only experimental numbers (unloaded Q about 6e9, loaded Q
  about 6e8, about 100 kHz mode splitting, eta 0.91, beta 0.27; p.9 Sec. IV.A) are taken from ref. [13] (Liang et al.,
  not these authors' galiev2018) and are cited values (rule 3). The resonator considered is a prism-coupled bulk WGM
  resonator (D411) in any case. Parameter ranges of the table on p.4 are model ranges, not device values.
- No values shared with galiev2018 (D259 / D408 not triggered: galiev2020 does not reproduce galiev2018 data).

## lit:galiev2018 (Opt. Express 2018): 2 components, 8 metrics

- `cmp_lit_galiev2018_fp_diode_l2500` (laser.other, 5 rows): commercial multi-frequency FP diode, 2.5 mm chip.
  center_wavelength 1535 nm (author_estimate, stated characteristic); output 200 mW at 350 mA (specification: p.4
  "maximum specified power"); output 100 mW (measured: highest power with stable locking, typical 200 mA); fsr_ghz 17.68
  (author_estimate, see judgment call 2); length 2500 um (derived, mm -> um).
- `cmp_lit_galiev2018_fp_diode_l1500` (laser.other, 3 rows): second diode of the Allan / Hadamard measurement, 1.5 mm
  chip: fsr_ghz 31.7, output 200 mW (author_estimate, origin not stated), length 1500 um.
- Not entered:
  - Bulk crystalline MgF2 disk (5 mm diameter, rim curvature radius 500 um, FSR about 14 GHz, intrinsic Q about 1e9,
    prism coupled) and the self-injection-locked laser on it (Lorentzian 0.3 kHz / Gaussian 1.7 kHz Voigt components,
    0.4 kHz effective integral linewidth, 50 mW single-frequency, 35 dB suppression of other modes, about 95-96 % energy
    concentration, feedback about 1e-4, multi-line locking regimes of Fig. 4): D411, D937 pavlov2018 precedent (SIL
    laser out with the bulk MgF2 cavity; the commercial FP pump diode kept as its own row). Values listed in the
    l2500 component notes.
  - "Mutual coherence of adjacent lines about 1 MHz" (p.2): not defined as a beat-note width (pavlov2018 printed an
    FWHM of the beat note, entered there as rf_linewidth_hz); left out.
  - Spectrum width about 10 nm, about 50 lines: not a 3-dB width / no parameter.
  - Table 1 "doc" facet values Ro 0.54 / Re 0.9 and round-trip time 0.05 ns: Eq. (5) uses Ro as an amplitude
    coefficient (Qd = 2 pi nu tau Ro / (1 - Ro^2)) and Eq. (9) as a power reflectivity (ln 1/(Ro Re)); reflectivity_pct
    would need power. Left out with a note. Alpha factor 4 (documentation / literature) and fitted model parameters
    (theta, D, beta, Gth, Ng, Delta lambda): model inputs, not device measurements.
  - Eq. (4) linewidth estimate of 0.1 kHz: rests on cited inputs and belongs to the out-of-scope SIL laser.
- Judgment calls:
  1. D259 / D408 against pavlov2018 (ref. [25], same group, Nat. Photon. 2018): the diode (1535 nm, 2.5 mm chip,
     17.68 GHz, 200 mW) matches the merged `cmp_lit_pavlov2018_seminex_fp_diode_1535`, and galiev2018 says it provides
     models "to support recent experimental work [24,25]". The value sentences (p.2, p.4, p.6) cite no earlier paper and
     present the measurements as "our experiments", so D408 keeps them. Coordinator may prefer to drop them as a
     reproduction of pavlov2018 (weak point on record).
  2. fsr_ghz 17.68: p.2 prints "~17.6 GHz" as c/2Ln with L = 2.5 mm and n = 3.154, which actually gives about 19.0 GHz;
     p.6 prints 17.68 GHz. Entered 17.68 as author_estimate with the conflict in notes (D417 style).
  3. Fab empty: vendor not named (pavlov2018 named Seminex; not carried over, rule 1). Platform empty (material not
     stated, D422).
- Missing orgs: none needed (no fab / facility statement). Funding: Russian Science Foundation (grant, not a facility).

## lit:inoue2019 (Opt. Express 2019): 4 components, 21 metrics

Text layer is interleaved two-column for p.2-6 (no garbled flag); all values read from the page renders.

- `cmp_lit_inoue2019_grating_diamond` (free_space_emitter.grating_emitter, 9 rows): period 620 nm (derived), fill
  factor 0.5 (design_target, duty cycle), FDTD emission efficiency 35 % (simulated, coupling_efficiency_pct per_component),
  emission angle 45 deg (measured, p.8 + Fig. 10(b)), far-field FWHM 10.9 deg (x) and 11.6 deg (z) read off Fig. 10
  (+/- 0.5 deg), array pitch 16 um (derived from p = 0.016 mm), Si 220 nm (Fig. 3 label), BOX 3 um.
- `cmp_lit_inoue2019_grating_original` (free_space_emitter.grating_emitter, 7 rows): same pitch / duty cycle, 35 %
  simulated at area ratio 1.0 (Fig. 6(b)), emission peak about 43 deg and x FWHM about 10.1 deg read off Fig. 10, Si
  220 nm, BOX 3 um.
- `cmp_lit_inoue2019_ring_switch_array` (switch_fabric.other, 3 rows): response time 0.3 us (measured, definition not
  stated; entered as rise_time_us with the wording in condition), footprint 1.3 mm x 0.3 mm of one scanner device
  (derived), Ta heater thickness 0.3 um (Fig. 3 label).
- `cmp_lit_inoue2019_switch_ring` (resonator.ring, 2 rows): "bandwidth of the ring resonators" 0.3 nm as linewidth_pm
  300 (author_estimate: no spectrum, origin not stated), Si 220 nm.
- Not entered:
  - Scanner resolution / scanning angle 0.3 / 6 deg (f = 3 mm) and 0.23 / 4.6 deg (f = 4 mm), design 0.3 / 6.1 deg: set
    by the off-chip lens (D411 / D558 / D804, li2019a precedent); in the diamond-grating notes.
  - Grating size "14 um" (p.4): which dimension of the diamond is not stated (li2019a precedent).
  - Original-grating z FWHM: the dashed curve is hidden under the solid curve near half maximum.
  - Spot-size converter (tapered waveguide + silicon oxide waveguide): no value. 2D feasibility chip (18 um lattice,
    directional-coupler taps, Fig. 12-13): far-field images only. Near-field patterns (Fig. 9): images only.
  - Number of switch outputs / gratings: not printed (ldev / p = 20 is a design ratio, not a stated count).
  - SiOx single-mode width 3 um (p.9): a proposal for a future waveguide material, not a fabricated part.
- Judgment calls:
  1. Ring switch: D396 two rows for one physical ring set (switch element for the response time, resonator.ring for the
     resonance width), since switch_fabric has no linewidth parameter; "ring resonator multiplexer" is a 1xN switch, not
     a WDM filter (D400), so not wdm.mrr.
  2. Response time 0.3 us entered as rise_time_us (no definition printed) rather than thermal_time_constant_us.
  3. Platform soi: Fig. 4(a) / 5(a) label the grating "SiOx grating" over Si while p.3 says the gratings are formed in
     the SOI layer; both recorded in core_material.
  4. Emission angle 45 deg on the diamond row (the scanner's grating); "45 degrees to the plane of the grating" equals
     45 deg from the normal; Fig. 10(b) axis is labelled "Angle of z direction".
  5. Far-field measurement wavelength not printed for Sec. 4.1; 1551 nm (the scanner test wavelength, p.6) entered with
     wavelength_inferred.
  6. test_structure left empty on the grating rows (the paper does not say whether the measured gratings sat on the
     scanner chip or on separate test structures).
- Missing orgs: Toyota Central Research and Development Labs, Inc. (Toyota Central R&D Labs), fab role on all 4
  inoue2019 rows: "We fabricated and demonstrated ... an optical scanner" (p.1 Abstract), "We fabricated an optical
  scanner" (p.1 Sec. 1, p.10 Sec. 6); all four authors at this org (p.1 header). Not in `organizations.csv` /
  `org_aliases.csv` (only `org_toyota_technological_institute`, a different body). fab_org_ids left empty until the
  org round adds it.

## lit:itoh2022 (Opt. Express 2022): 1 component, 20 metrics

- `cmp_lit_itoh2022_pcsel_double_lattice` (laser.pcsel, platform inp): CW 25 C threshold 320 mA, output > 100 mW
  (chip), slope 0.20 W/A and differential resistance 0.69 ohm at 400-600 mA, SMSR 54 dB (400 mA) and 56 dB (800 mA)
  from the Fig. 3(b) labels, lasing peaks about 1332.2 / 1333.5 nm (Fig. 3(b) reads, +/- 0.1 nm), thermal resistance
  about 19 K/W (author_estimate: the wavelength-temperature coefficient is not printed), kappa1D / kappa2D+ / kappa2D-
  417 / 135 / 65 cm-1 (derived, model extraction from the measured band structure; itoh2024 precedent), divergence
  < 1.2 deg (1/e2, measured), FWHM 0.60-0.71 deg (Fig. 6 read), pulsed 1.0 deg (statistic best, "as narrow as"), pulsed
  threshold about 220 mA (Fig. 2(a) read), lattice constant 412 nm, air-hole depths 1060 / 670 nm (SEM, measured),
  200 um isolation mesa as current_aperture_diameter_um.
- Not entered:
  - Single-lattice reference PCSEL (circular holes): only relative results (slope efficiency 25 times lower, doughnut
    far field, I-L in a.u.); no row (D49).
  - "Over 50 dB" SMSR summary (abstract, conclusion): covered by the two specific Fig. 3(b) values (note).
  - Forward voltage: shown only as the Fig. 3(a) I-V curve, no printed value; not read off.
  - Photonic-crystal area 300 um diameter, InP spacer < 100 nm, air-hole aspect ratio > 6: no matching parameter (notes).
  - Earlier InP PCSEL results of ref. [17] (few mW, doughnut beam): cited (rule 3).
- Judgment calls:
  1. Fab empty: first-person process sentence ("we have optimized the dry-etching conditions", p.2) but authors at two
     orgs (Sumitomo Electric Industries Transmission Devices Laboratory, Kyoto University; four dual-affiliated) and no
     org named for fabrication (D80b, itoh2024 / itoh2024a precedent). process_name empty (no named process).
  2. Isolation mesa (contact-layer removal) entered as current_aperture_diameter_um with the confinement type in the
     condition; the coordinator may prefer notes only if the parameter is meant for oxide / implant apertures.
  3. temperature_k 298.15 on all 25 C rows; kappa rows carry "room temperature, pulsed" in condition only.
- Missing orgs: none (no fab / facility named). Funding: CSTI and JST CREST (grants, not facilities).

## Registry gaps

- None blocking. Possible candidates seen: grating emitter emission efficiency as its own parameter (entered as
  coupling_efficiency_pct per_component, zhang2022f precedent); a "switch response time" parameter with unstated
  definition (entered as rise_time_us); PCSEL photonic-crystal area diameter (itoh2022 300 um, p.2; in
  notes).
