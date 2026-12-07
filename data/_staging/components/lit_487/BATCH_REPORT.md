# Batch lit_487 report

Distilled 2026-12-06. Papers: lit:sun2025b, lit:yao2019, lit:hosseinnia2015, lit:jahani2018, lit:feilchenfeld2015.
Totals: 22 components, 109 metric rows, 18 attributes (feilchenfeld2015 modulator rows). `merge_component_staging.py
--dry-run`: 0 errors (3 duplicate warnings, all in other merged batches). Page-1 titles match the source rows for all
five papers. No corrections / errata. Supplements are not in any cached file.

## lit:sun2025b (Nature Communications 2025, edge-guided inverse-designed digital-metamaterial mode MUXs)

- 3 components / 33 metric rows.
  - `cmp_lit_sun2025b_mux_4mode` (mode_converter.mdm_mux, soi): back-to-back circuit IL per channel at 1550 nm
    (0.94 / 2.04 / 2.08 / 2.48 dB, de_embedded, author_estimate, loss_breakdown) and crosstalk (20.09 / 19.21 /
    18.02 / 18.25 dB, measured) (p.5); single-MUX IL 1.24 dB (Table 1, p.8); MFS 120 nm, footprint 36 um2 (derived,
    6 x 6), multimode width 1800 nm (derived from 1.8 um), 4 inputs.
  - `cmp_lit_sun2025b_mux_5mode`: back-to-back IL (2.96 / 3.62 / 2.43 / 3.94 / 3.10 dB) and crosstalk (21.73 / 20.72
    / 21.91 / 23.43 / 24.51 dB) at 1550 nm (p.5); single-MUX IL 1.97 dB (Table 1); simulated loss < 1.96 dB and
    crosstalk < -15.81 dB over the C band (p.3); MFS 120 nm, footprint 60 um2 (derived, 10 x 6), widths 3000 nm
    (multimode) and 500 nm (single-mode input), 5 inputs.
  - `cmp_lit_sun2025b_gc` (fiber_chip_coupler.grating): ~5.7 dB/facet at the (unprinted) peak wavelength,
    author_estimate (origin not stated), C band inferred; pitch 127 um.
- Not entered: Table 1 crosstalk -18 / -20 dB for this work (rounded worst back-to-back channel; text values entered);
  Table 1 rows of other works; six-mode MUX and two-mode designs (results only in the supplement, not cached); link
  results (108 GBaud PAM-8, 324 Gb/s per mode, 1.62 Tb/s per wavelength, 38.2 / 40.8 Tb/s NDR / AIR over 5 x 88
  channels, power penalties 0.35-1.1 dB) - system results with no mode_converter parameter; MDF (paper-defined metric);
  simulated per-mode conversion efficiencies of Fig. 2(c) (figure labels not read); setup instruments (TFLN MZM, EDFAs,
  WSS, PD) - rule 13.
- Fab / facility: fabricated "at the ShanghaiTech Quantum Device Lab of ShanghaiTech University" (p.9 Methods); author
  contributions name A.S. and R.S. (Fudan University / Zhangjiang Laboratory) for fabrication. Facility
  `org_shanghaitech_quantum_device_lab`; fab left empty, matching the merged lit:sun2025 rows of the same group and lab
  (no author at ShanghaiTech).
- Judgment calls: (1) fab empty vs. D448 reading ("stated place of processing is fab"), which would give
  `org_shanghaitech_university` as fab; kept consistent with lit:sun2025 - coordinator may want one rule for both.
  (2) The single-MUX 1.24 / 1.97 dB rows are `author_estimate` (halving of a de-embedded value that rests on the
  unexplained GC term, D256a-style), wavelength 1550 nm inferred because each equals half of the highest 1550 nm
  back-to-back channel loss (Table 1 prints no wavelength). (3) Back-to-back circuit rows are on the single-MUX
  component (as in lit:sun2025), with includes = MUX + multimode waveguide + deMUX.

## lit:yao2019 (Optics Express 2019, polarimetry fiber optic gyroscope)

- 0 components / 0 metric rows.
- The device is a gyroscope system built from bulk / free-space optics (non-polarizing beam splitter, Wollaston PBS,
  four-faceted wedge polarimeter with polarizer chips and PD chips in a 24.5 x 17.5 x 9 mm3 optics module), a 585 m
  PM-fiber coil and a 1310 nm SLED. Reported values are gyroscope metrics (bias instability 0.09 deg/h, ARW, scale
  factor 0.0144, rotation range 1000 deg/s, temperature-chamber bias drift) and the comparison I-FOG with a LiNbO3 IOC
  (commercial, no IOC values). No integrated or fiber-passive component with a registry parameter; bulk parts out of
  scope (D411); light source and detectors are setup parts (rule 13); coil geometry alone is not a row (rule 9).
- No fab / facility orgs; no registry gaps proposed (gyroscope system metrics are outside the component atlas).

## lit:hosseinnia2015 (Optics Express 2015, Si-on-SiN bonded platform with adiabatic interlayer coupler)

- 4 components / 24 metric rows.
  - `cmp_lit_hosseinnia2015_coherent_coupler_30um` (waveguide_platform.transition, si_sin_multilayer):
    < 0.03 dB per transition over 1530-1565 nm and 0.02 dB at 1550 nm (best; abstract / p.3 / p.11), both `derived`
    (28 couplers isolated from a 30-coupler cascade with a replica, method reference_structure, p.9); simulated
    < 0.02 dB over 1450-1585 nm (p.8); taper length 30 um, Si tip 160 nm, SiN taper end 1400 nm, widths 450 / 1000 nm,
    Si 220 nm, SiN 400 nm, interface oxide 60 nm, 5 um bottom oxide.
  - `cmp_lit_hosseinnia2015_compact_coupler_10um`: < 0.45 dB over 1530-1565 nm (p.9); length 10 um; Si tip 50 nm
    (Fig. 6(b) label, extracted_from_figure); stack thicknesses.
  - `cmp_lit_hosseinnia2015_sin_ring_son` (resonator.ring, sin): Qint ~3e6 (best, TE, ~1535.4 nm inset),
    author_estimate (D403: extraction / coupling regime not stated); outer radius 60 um, width 4 um (derived 60 - 56),
    gap ~500 nm.
  - `cmp_lit_hosseinnia2015_sin_ring_inspection` (resonator.ring, sin, inspection chip): average Qint ~3e6 (~1506.6 nm
    inset), author_estimate; radius 60 um.
- Not entered: AFM surface roughness of the bonding oxides (Ra 0.239 / 0.383 / 0.745 nm; the registry takes rms only);
  blade-crack depths (bonding strength, no parameter); simulated 1-dB bandwidth "more than an octave in frequency" (no
  number); the inverse-taper comparison curve of Fig. 4(c) (geometry of ref. [34], cited); access grating couplers (no
  values); intro values of refs. [14], [26], [29]-[34] (cited).
- Fab: "we fabricate ... / we fabricated a prototype device", all authors at Georgia Tech (one also currently at MIT):
  `org_georgia_institute_of_technology`. No facility named. SOITEC SOI wafer in notes (supplier).
- Judgment calls: (1) The 0.02 dB at 1550 nm (abstract) is kept next to the < 0.03 dB band value; both derived.
  (2) The 1.4 um "SiN taper end" is entered as `lower_tip_width_nm` with the coherent-taper description in the
  condition: in this scheme the SiN end is the wide one, so a layout must not draw it as a narrow tip.
  (3) Inspection-ring Q: text says average, caption says highest; entered as mean with both wordings in notes.
  (4) Compact-coupler loss assumed measured with the same cascade / replica method (the text describes the method
  before presenting both coupler types); basis derived.

## lit:jahani2018 (Nature Communications 2018, e-skid waveguides with all-dielectric metamaterial cladding)

- 5 components / 27 metric rows.
  - `cmp_lit_jahani2018_eskid_pair` (waveguide_platform.other, soi): crosstalk 32 dB (L = 80 um) and 24 dB
    (L = 200 um) read off Fig. 4(d) (I2/I1, 450 nm cores, 1000 nm centre spacing, oxide top cladding, 1550 nm);
    width 450 nm, height 220 nm, ridge period 120 nm, edge gap 550 nm (derived), BOX 3 um.
  - `cmp_lit_jahani2018_strip_pair` (reference, soi_strip): crosstalk 11 dB at L = 80 um (Fig. 4(d)).
  - `cmp_lit_jahani2018_eskid_bend` (waveguide_platform.bend): 0.56 / 0.23 / 0.06 dB per 90-degree turn at R = 1 / 2 /
    3 um (fit slopes printed in Fig. 6(b), measured, cutback over up to 28 turns), 350 nm core, period 100 nm.
  - `cmp_lit_jahani2018_strip_bend`: 1.18 / 0.30 / 0.14 dB per turn (same figure).
  - `cmp_lit_jahani2018_eskid_wg` (waveguide_platform.straight): mean propagation loss 3.67 dB/cm at 1550 nm (p.6, p.7;
    abstract 3.7 +/- 1.0).
- Not entered: the printed "-30 dB" crosstalk (p.2, Table 1): the main text and Table 1 give it as the e-skid
  cross-talk level, but the Fig. 4 caption prints "-30 dB" as the reduction for the unclad pair of the inset, so the
  structure and meaning are ambiguous (D159 / D156); the figure-read values of the clad pair were entered instead (in
  component notes). Also not entered: abstract ">30 times" / "3 times" improvement ratios; normalized coupling lengths
  of Fig. 4(e) (no parameter for waveguide_platform; normalized to wavelength); Fig. 6(c) loss vs core size 250-500 nm
  (12 figure points with error bars; the printed fit slopes at 350 nm were taken); relaxed-TIR prism experiment
  (bulk prism, material result, D411); simulated effective indices / decay constants (Fig. 3, maps only); Table 1 rows
  of other works; Supplementary Figures 8, 9, 13, 14 (supplement not cached: platform-2 cross-talk, insertion loss,
  propagation-loss details).
- Fab / facility: acknowledgment "Some of the on-chip devices for measuring the cross-talk were fabricated by Richard
  Bojko at the University of Washington Washington Nanofabrication Facility" (p.9) + Methods platform 1 = main-text
  cross-talk devices (JEOL JBX-6300FS, ref. 77): pair rows fab `org_university_washington`, facility
  `org_washington_nanofabrication_facility` (borderline "some of"). Platform 2 (bends, propagation loss): place not
  stated, fab empty. Purdue Birck Nanotechnology Center appears only in an affiliation line, not as a facility.
- Judgment calls: (1) -30 dB withheld as above (a coordinator may prefer entering it as `measured` with the ambiguity
  in condition, since citing papers use it). (2) Bend radii kept as metric conditions on one bend row per waveguide
  type (not three sibling rows). (3) Fig. 6(b) label-to-curve assignment for 0.30 / 0.23 / 0.14 / 0.06: the arrows
  point to the dashed (strip) and solid (e-skid) lines and the slopes match the 28-turn end points; checked on a
  400-dpi crop. (4) Platform `soi` for the e-skid rows (strip core with a Si-ridge metamaterial cladding, not a plain
  strip), `soi_strip` for the references.

## lit:feilchenfeld2015 (IEDM 2015, integrated Si photonics technology for O-band datacom; IEEE copy)

- 10 components / 25 metric rows / 18 attributes. Page 3 text layer is interleaved; all page-3 values read from the
  page render (checked: Table 2, Optical transmitters, Germanium PIN diode, Polarization management, Fiber to chip
  coupling paragraphs).
  - `cmp_lit_feilchenfeld2015_wg_full_etch` (soi_strip) 2.5 dB/cm mean of 336 structures (3 sigma 1.4 in notes) and
    `..._wg_partial_etch` (soi_rib) 2.6 dB/cm mean of 326 (3 sigma 1.3), automated cutback across 75 wafers / 8 lots
    (p.2 Fig. 4(c)-(d)); O band inferred.
  - `..._pn_ps_nominal` / `..._pn_ps_1p3x` (modulator.phase): PN-junction loss 8.9 / 11.1 dB/cm, VpiL 1.58 / 1.48 V cm,
    FOM 14.0 / 16.4 V dB (derived: loss x VpiL as printed) at -0.5 V (p.3 Table 2).
  - `..._mzm_tx` (modulator.mzm): 25.8 Gb/s eye, ER 4.5 dB, ~3.5 dB optical IL (p.3, Fig. 5).
  - `..._pam4_mzm` (modulator.mzm, two segments): 25 Gbaud / 50 Gb/s PAM-4, ER 6.0 dB (Fig. 6); "up to 56 Gb/s
    (28 Gbaud)" as author_estimate `le`.
  - `..._ge_pd` (photodetector.other): dark current < 2 uA at 125 C / -0.8 V (10 diodes) and < 1 uA for 99.5 % of 992
    diodes at 25 C (both stored in nA, derived by unit conversion); responsivity 0.58-0.71 A/W over 1265-1350 nm, TE and
    TM (4 diodes); PDL < 0.5 dB.
  - `..._psr` (polarization.psr): IL 0.3-1.5 dB (range over implementations), crosstalk > 20 dB.
  - `..._cwdm_mux` / `..._cwdm_demux` (wdm.other): channel spacing 20 nm read off Fig. 3 (+/- 1 nm), 4 channels.
- Not entered: metamaterial SSC -1.3 dB peak and 0.8 dB penalty over 100 nm (stated as "shown in [4]", the authors'
  earlier OFC 2015 paper: cited, D259); V-groove self-alignment +/- 1.3 um (3 sigma) (ref. [3], cited); error-free MZM
  operation to 32 Gb/s (ref. [5], cited); FET parametrics (Table 1, electronics); directional-coupler power ratio vs
  length (Fig. 2, a model-to-hardware curve with no parameter for a length-dependent split); CWDM IL / crosstalk (not
  printed; Fig. 3 clipped at -25 dB); 4x25 Gb/s loopback link error-free at 25 Gb/s PRBS31 (link result); "1 dB/cm
  reduction vs an earlier process" (relative, earlier value not given; in notes); Ge-PD leakage histogram peak
  (about 0.1 uA, figure only); per-wavelength responsivities of Fig. 7(b) (the printed range covers them).
- Fab / facility: no org named as fabricator (passive voice; all authors IBM, some later at GLOBALFOUNDRIES); the
  acknowledgment thanks the IBM Microelectronics PDK Enablement Group, the "IBM Microelectronics Research Laboratory
  and Central Scientific Services" for support (p.4), without saying devices were processed there: fab and facility
  empty. `process_name` "90nm SOI CMOS process with photonic and RF process modules (Foundry PDK)".
- Judgment calls: (1) Fab empty although the paper is IBM's own manufacturing platform (D80b: passive voice and
  all-authors-one-org are not enough); coordinator may decide whether the acknowledgment of the IBM Microelectronics
  Research Laboratory (alias of `org_ibm_watson`) counts as a stated place. (2) Table 2 rows classed
  `modulator.phase` (PN-junction phase-shifter test structures, the caption's wording), vpi_convention
  per_arm_phase_shifter (derived; not stated). (3) PSR family kept as one row with the printed range (D165 family row)
  rather than dropped under D254 (no individual PSR rows exist). (4) PD subtype `other` (waveguide coupling not
  stated, D80h). (5) Bias of the yield histogram entered as -0.8 V (axis prints "0.8V" unsigned). (6) "Up to 56 Gb/s"
  kept as author_estimate (D80i): no data shown and the preceding sentence cites the authors' earlier report.
  (7) CWDM channel spacing from figure peaks only.

## Missing orgs

- None missing from the registry. Printed names checked: ShanghaiTech Quantum Device Lab / ShanghaiTech University,
  Georgia Institute of Technology, SOITEC (`org_soitec`, supplier, notes only), University of Washington / Washington
  Nanofabrication Facility, IBM Microelectronics Research Laboratory (alias of `org_ibm_watson`; not used).

## Registry gaps

- None proposed. Values skipped for lack of a parameter (gyroscope bias instability / ARW, mode-converter link data
  rate, normalized coupling length, Ra roughness) are system or non-standard quantities, listed above.
