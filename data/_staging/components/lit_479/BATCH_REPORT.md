# lit_479 batch report (2026-12-06)

Papers: lit:absil2017, lit:eltes2019, lit:nedeljkovic2013, lit:yanikgonul2018. Totals: 36 components, 199 metric rows,
37 attribute rows (modulator rows only; `component_attributes.csv` written as for the earlier lit batches with modulator
rows). `merge_component_staging.py --dry-run`: 0 errors, no warnings on this batch. Page-1 titles match the source rows.
absil2017 is the IEEE copy (institutional stamp, footer only); eltes2019 is the arXiv version of the JLT paper.

## absil2017 (IEDM 2017, imec 50 Gb/s SiPh platform): 13 components / 62 metrics / 17 attributes

Rows: 3 straight waveguides (shallow 70 nm / deep 150 nm / full 220 nm etch), O-band and C-band Si/poly-Si grating
couplers, inverted-taper edge coupler, W heater without and with substrate undercut, Si depletion MZM (1.5 mm), Si
depletion MRM (R 5 um), GeSi EAM, Ge VPIN and SLPIN photodetectors.

- Fab `org_imec` on all rows: acknowledgment thanks imec p-line for the silicon photonics fabrication; all authors at
  imec or Ghent University-imec (bogaerts2004 p-line precedent). `process_name` "imec 50Gb/s SiPh platform" as printed
  (with the UCUT / GeSi SEG options named on the heater-with-undercut and EAM rows). No facility.
- Not entered: 100 Gb/s GeSi EAM eye (cited, ref. 8); process-control statistics (Si thickness 1-sigma 1.2 nm, within
  wafer about 0.7 nm, width and 180 nm DC-gap variability, Fig. 2: no registry parameter); Fig. 6 VpiL-loss trade-off
  per dose option (plot of design options, no tie to one device); Ge PD dark-current activation energy 0.43 eV; HTOL
  stress dark currents at -2 V / 175 C (Fig. 20); electromigration results (Black-model Ea, n-factor, sigma, 10-year
  line temperature 200 C Si / 160 C W, Imax 2.7 / 7 mA; Figs. 23-24) and the Si / W heater EM test-line dimensions
  (not tied to the Fig. 16 heaters); Si MZM HTOL leakage (qualitative); SiON guided edge-coupler option (no values).
- Judgment calls: (1) MZM row merges the Fig. 7 "14 nm FSR imbalanced 1.5 mm MZM" and the Fig. 8 1.5 mm, 27.5 GHz
  device (one sentence, same length and phase shifter; the paper does not say whether they are the same chip); FSR 14 nm
  `author_estimate` (device descriptor, origin not stated). (2) GC "typical ~2.5 dB fiber-to-waveguide" entered per
  coupler on each band's design, `method unspecified` (Fig. 17 shows loopback spectra; isolation not stated); GC center
  wavelengths read off Fig. 17. (3) Edge coupler kept as one design for both bands ("the inverted taper edge coupler");
  printed bounds plus TE / TM range readings from Fig. 18. (4) Heater P_pi / V_pi / ~2.3 pi and ~2.0 pi figure
  annotations entered `measured` (printed labels, akiyama2005 precedent); wavelength inferred from the Fig. 16 axis
  (1540-1570 nm). (5) PD absorber dimensions are those of the HTOL-tested detectors (condition says so). (6) Modulator
  integration `foundry_native` for the Si MZM / MRM and the GeSi EAM option (GeSi precedents elsewhere use
  `monolithic`; auditor may prefer that). (7) MZM / MRM bandwidth wavelength inferred C-band; MRM `drive`
  `not_applicable`; MZM drive not stated (no attribute).
- Registry gaps: dark-current activation energy (0.43 eV, p.2 Sec. IV.A / Fig. 19; proposed `dark_current_activation_energy_ev`,
  photodetector, "Arrhenius activation energy of the dark current over the stated temperature range"); wafer-level
  thickness / width variability (1.2 nm 1-sigma, p.1 Sec. II.A / Fig. 2; proposed `thickness_variation_nm`,
  waveguide_platform, sigma and scope in condition); heater electromigration lifetime (Fig. 24; reliability parameters,
  deferred).
- Missing orgs: none ("imec p-line" maps to `org_imec`).

## eltes2019 (JLT 2019, BTO modulator in the BEOL of a 200 mm PIC wafer): 5 components / 24 metrics / 20 attributes

Rows: BTO/Si unbalanced MZM 2 mm (dc VpiL, VpiL-alpha, r_eff, P_pi, static ER), BTO/Si MZM 1 mm travelling-wave (EO
bandwidth, 10 / 20 / 25 Gb/s eyes), BTO/Si ring modulator R 10 um (bandwidth, Q), passive BTO/Si ring R 30 um (Q,
loss), front-end Ge photodiode (dark current read off Fig. 5, 25 Gb/s detection).

- Fab empty on all rows: first-person fabrication by authors at IBM Research - Zurich, IHP, EMPA and UT Austin (not one
  org); the PIC wafer flow is only referenced (ref. 20, IHP photonic BiCMOS paper), no fabricating org named in the text.
  Platform `bto_on_si` (eltes2020 precedent).
- Not entered: abstract "VpiL 0.2 Vcm" (rounded; text 0.23 entered); projected VpiL-alpha < 0.7 V dB and > 50 Gb/s
  (projections); r42 = 923 pm/V and BTO permittivity values (cited); 38 % optical overlap with BTO (simulated;
  `confinement_factor_pct` not allowed for modulator); leakage < 100 nA and ~100 nW static power at 2 V (no modulator
  parameter; P_pi < 100 nW entered as `tuning_power_mw`); drive "Vp ~2 V" (peak vs peak-to-peak not stated); wafer-scale
  BTO homogeneity (XRD lattice parameter, rocking curve, thickness, Fig. 2b; material data); Fig. 6(c) dip shift per
  bias (not computed).
- Judgment calls: (1) dc VpiL put on the 2 mm row (text: MZMs with 1-2 mm phase shifters; Fig. 6 is the 2 mm device).
  (2) VpiL-alpha 1.3 V dB and r_eff 380 pm/V `author_estimate` (alpha from ring Q with unstated inputs; r_eff assumes a
  homogeneous field and the simulated overlap). (3) Ring-extracted 5.8 dB/cm `author_estimate` (group index not stated).
  (4) Static ER about 18 dB read off Fig. 6(c) and attached to the 2 mm row (caption of (c) does not name the length).
  (5) Ge PD as `photodetector.other` (waveguide coupling not stated in the text). (6) Integration `bonded_heterogeneous`
  although the title says "monolithically integrated" (the BTO film is transferred by direct wafer bonding).
- Registry gaps: none new.
- Missing orgs: none needed (no fab statement names an org).

## nedeljkovic2013 (OME 2013, mid-IR Si devices): 11 components / 53 metrics

Rows: 400 x 1350 nm rib waveguide (1.46 dB/cm at 3.77 um), rib-slot transitions with 100 / 130 nm interface gap, slot
waveguide (9-10 dB/cm), poly-Si-on-SOI rib (7.5 dB/cm at 3.76 um), suspended rib (simulated design), 1x2 MMI on 400 nm
SOI (0.10 dB), poly-Si MMI (0.37 dB), asymmetric MZI pair on 400 / 500 nm SOI (family row), slot-waveguide asymmetric
MZI (figure readings), 3-channel angled MMI demux.

- Fab: `org_university_of_southampton` only where the paper uses first person for the fabrication (rib waveguides, "Our
  rib waveguide patterns were written", p.4; asymmetric MZIs, "We have fabricated", p.7-8) and all authors are at the
  University of Southampton; passive-voice devices (slot, rib-slot transitions, MMIs, AMMI, slot MZI) left empty with a
  note. Poly-Si waveguide: fab `org_imec`, `process_name` "imecAP process" ("fabricated using the imecAP process", ref.
  21) - judgment: imec is named only through the process name; the poly-Si MMI has no fabrication statement (fab
  empty). No facility named (Southampton Nanofabrication Centre not mentioned).
- Not entered: all review values from other groups and the authors' earlier papers (SOS losses, porous Si, SON, 0.6-0.7
  dB/cm 2 um rib, 3-5 dB/cm strip, 3 dB/cm suspended, near-IR AMMI < 2 dB / -20 dB, 5.3 dB/cm poly-Si); simulated MMI
  loss 0.075 dB (stated once for the 400 and 500 nm designs together); 500 nm SOI MMI (design dimensions only, no
  separate measured value: no row); MIR grating couplers 20 x 50 um (no performance); fabrication tolerance +/- 10 nm (no
  matching parameter); 20x field enhancement of slot waveguides (generic).
- Judgment calls: (1) asymmetric MZIs on 400 / 500 nm SOI kept as one family row (`n_samples` 2) because IL 1.6-2.4 dB,
  max ER 27-34 dB, FSR ~10 nm and n_g 4.19 are printed jointly; conclusion prints 25-30 dB (noted). (2) Rib-slot
  transitions as `mode_converter.converter` (strip-to-slot precedent), `soi_slot`, wavelength inferred mid-IR 3.8 um.
  (3) Slot MZI FSR (~12.7 nm) and ER (~25 dB) read off Fig. 8 despite the QCL mode-hop caveat (noted). (4) Poly-Si rib
  platform `other` (poly-Si / c-Si hybrid rib). (5) AMMI insertion loss scope `unspecified` (normalization reference not
  stated); crosstalk type not stated -> `crosstalk_db`; tilt angle 26.4 deg only in notes (no parameter for this class).
  (6) MMI and MZI platform `soi` (etch depth not stated for those devices).
- Registry gaps: I/O waveguide tilt angle of an angled MMI (26.4 deg, p.9 Sec. 5; proposed `port_angle_deg`, wdm /
  splitter, "angle of the access waveguides to the multimode-section axis"); output-port separation of an MMI (4.18 um,
  p.7 Sec. 3; would fit a `port_separation_um` geometry parameter, earlier rejected in D49 - listed only).
- Missing orgs: none.

## yanikgonul2018 (OE 2018, simulated Si waveguide SPAD at 640 nm): 7 components / 60 metrics

Rows (all `row_kind design`, no fab): SPAD with nominal doping at W 900 / 750 / 600 / 450 nm, SPAD W 900 nm with n+ 8e18 /
p 8e16 and n+ 4e18 / p 4e16 doping, and the Si3N4-to-Si end-fire transition (3D FDTD).

- PDE entered as `quantum_efficiency_pct` (photon detection efficiency in condition; the paper's PDE is the avalanche
  success fraction per absorbed photon, input absorption not folded in - noted). Printed values: max PDE 0.45 (W 750 /
  900), Vbr ~12.4 V (nominal), ~40.6 V (n+ 4e18), FWHM 5.4 ps / FWTM 10.0 ps (W 900, 19 V, Fig. 5(a) annotation);
  other PDE, jitter and the n+ 8e18 breakdown (~20.5 V) are `simulated` plot readings (Figs. 4(a), 6(b), 7) with
  uncertainty in notes.
- Not entered: "typical FWHM jitter < 8 ps" (stated once for the whole family); absorption > 99 % over 16 um (generic to
  the design, note only); median time to detection threshold t_ava (Figs. 6(a), 7(b); no registry parameter); avalanche
  success probability ~0.7 map (Fig. 4(c)); median t_init ~5 ps, diffusion times ~10 ps, dead space ~0.05 W; commercial
  SPAD comparison values (PDE ~0.7, jitter ~35 ps: other devices); Table 1 model inputs (cited constants).
- Judgment calls: (1) one design row per width and per doping variant (sibling designs). (2) Rib height 125 nm entered
  as `etch_depth_nm` with the printed wording in condition (250 nm Si). (3) End-fire SiN-Si coupler as
  `waveguide_platform.transition` (inter-material, same layer) with platform `si_sin_multilayer`; "< 25 dB" excitation
  of other modes entered as `intermode_crosstalk_db` >= 25 (sign convention noted). (4) bias_v on the PDE rows from the
  Fig. 4(a) saturation point (about 19-21 V reverse).
- Registry gaps: median time to detection threshold / avalanche build-up time (t_ava 9-17 ps, Figs. 6(a), 7(b);
  proposed `avalanche_buildup_time_ps`, photodetector, "median time from photon absorption to the detection-current
  threshold, simulated or measured, threshold in condition").
- Missing orgs: none (design paper).

## Notes for the auditor

- Numbers read off plots: absil2017 Figs. 17, 18; eltes2019 Figs. 5, 6(c); nedeljkovic2013 Figs. 4, 8, 10 (axis span
  only); yanikgonul2018 Figs. 4(a), 6(b), 7. The yanikgonul2018 vector figures were rendered from the cached PDF at
  150 dpi for reading (no page renders cached for pages 11-14).
- Temperatures printed in C (absil2017 25 C) converted to K in `temperature_k`.
