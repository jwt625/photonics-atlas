# lit_358 batch report

Distilled 2026-11-30. Papers: roelkens2022, kim2018a, siddharth2022, chu2009, li2017c. Totals: 20 components, 119 metric rows.
Validation: `merge_component_staging.py data/_staging/components/lit_358 --dry-run` -> +20 components, +119 metrics, 0 errors
(the 2 warnings are on merged rows of other batches). Page-1 titles match the source rows (kim2018a arXiv title adds "mode"
to the journal title; same work).

## lit:li2017c (Optica 2017, Microresonator Brillouin gyroscope)

- Components 2 / metrics 3: `wedge_disk` (resonator.disk: q_loaded 1.26e8, radius 9000 um derived from 18 mm diameter),
  `brillouin_laser` (laser.other: pump threshold ~0.25 mW). One disk in two classes (D396), cross-noted.
- Not entered: Stokes 2-3 beat 10.872 GHz and white beat frequency noise ~0.6 Hz/rtHz (two-laser beat, no laser parameter
  fits; in notes); sub-Hz beat linewidth (cited refs. 11, 12); gyro sensitivity 15 deg/h/rtHz, 22 deg/h minimum rate,
  > 1 kHz bandwidth (system metrics); FSR (designed as 1/3 of the Brillouin shift, no value printed).
- Wavelength: not stated for the device; C band inferred (`wavelength_inferred`) from "pumping near 1.55 um" (p.1,
  general silica statement) and the 10.872 GHz Brillouin beat.
- Orgs: fab empty (process cited, ref. 10). Kavli Nanoscience Institute appears only in the Funding list (p.3): not a
  facility (D83e).

## lit:chu2009 (Optics Express 2009, Si double-ring tunable laser)

- Components 3 / metrics 25: `tunable_laser` (laser.tunable, platform other: 38 nm span, 26 mW and 23 mW heater spans,
  SMSR > 30 dB, threshold 30 mA, 1.6 mW fiber-coupled at 100 mA, ~2.3 mW figure-read best), `double_ring`
  (resonator.ring, both rings in one row as boller2019: FSR 610 / 680 GHz author_estimate, perimeters, DC gap / length,
  stack, external-resonator footprint 315000 um2 derived), `si_wire` (waveguide_platform.straight: ~0.8 dB/mm -> 8 dB/cm
  derived, TE, cl_band inferred; geometry).
- Not entered: C-band tuning span (only read off Fig. 5(a), not printed); SSC (SiON 1.5 x 1.4 um core, 100 nm tip, 200 um
  taper), 1x2 MMI, 80 nm terminations: geometry only, no performance.
- Orgs: fab empty. Fabrication passive (p.4); acknowledgment thanks five persons "for help in device manufacture
  processing" (p.6) without naming their org; authors at NEC + OITDA (dual). `org_nec` exists; not set (D80b).

## lit:siddharth2022 (arXiv v3 of APL Photonics 2022, near-UV Si3N4 SIL lasers)

- Components 8 / metrics 42: `ring_r200` (resonator.ring, sin: Q_L 2.8e5 and linewidth 2329 MHz at 461 nm, kappa0 1690 MHz
  / Q_i 4e5 / ~3 dB/cm author_estimate (D403), Q_L 1.27e6 and 371.7278 MHz at 635 nm, FSR ~107.08 GHz author_estimate,
  confinement ~14.5 % simulated, geometry), `ld_chip_coupling` (chip_chip_coupler.butt: ~7.5 dB diode-PIC-lensed-fiber,
  scope device_total, derived), `ld_410_parc` (custom AlGaInN FP LD: threshold ~70 mA, > 100 mW, ridge 1.5 um, ~1 mm),
  `ld_blue_exalos` / `ld_green_exalos` (purchased LDs: 457-464 / 517-523 nm, ~18 / ~38 mA, specification), `sil_410`,
  `sil_461`, `sil_518` (laser.sil: wavelength, SMSR, fiber-coupled power, LD voltage; 461 nm Lorentzian / Gaussian /
  beta-line linewidths, MHz -> Hz derived).
- Not entered: frequency-noise suppression >= 20 dB (no parameter); locking range (Supp. Fig. 4, no printed value);
  nominal 3.5 mW of the 410 nm diode at SIL (plane not stated, note); loop-mirror adiabatic three-taper splitter (FDTD
  inset only).
- Orgs: Si3N4 fab empty ("subtractive process [26]", no fabricator). Missing orgs:
  - "Palo Alto Research Center" / "PARC" (affiliation 2; p.6 acknowledgment thanks two PARC staff "for their
    contributions in laser fabrication") - borderline fab (D84b) of `ld_410_parc`; not in registry.
  - "Exalos AG" (p.2 "provided by Exalos AG") - vendor fab of `ld_blue_exalos` / `ld_green_exalos`; not in registry.

## lit:kim2018a (arXiv v1 of Light Sci. Appl. 2018, extreme mode converter)

- Components 4 / metrics 23: `emc_g` (free_space_emitter.grating_emitter: converter loss 4.5 dB author_estimate, measured
  w0 168 (x) / 161 (y) um, design 141.4 um, ODE 142 um, far-field FWHM 0.214 / 0.225 deg, simulated 2.2 deg emission and 68 %
  Gaussian-port coupling, stack and 300 x 300 um grating), `emc_gm40` / `emc_gp40` (gap-profile -/+40 nm siblings: measured
  158 / 179 um, ODE 121 / 164 um), `edge_coupler` (fiber_chip_coupler.edge: 3 dB typical, loopback_half, measured, D167).
- Not entered: grating-mirror-grating mode-mismatch loss 2.5 +/- 1.0 dB (link quantity resting on the author_estimate
  converter loss; no fitting parameter), modal overlap > 90 % (upper bound), Fig. 7(c) angle points, simulated upward
  coupling 67 / 35 %, substrate 26 %, simulated FWHM ~103 um, wavefront error, aperture-clipped 50 um FWHMs.
- Orgs: fab `org_center_for_nanoscale_science_and_technology` ("we have fabricated", p.5; all authors carry the CNST
  affiliation). No facility named.

## lit:roelkens2022 (IEEE JSTQE 2022, invited review on micro-transfer printing)

- Components 3 / metrics 26: `dfb_booster` (laser.soa_dfb: threshold 75 mA, 1540 nm, 25 mW waveguide-coupled and WPE ~4 %
  author_estimate, SMSR 28 dB, grating / coupon / rib geometry; fab org_imec), `tx_wtl` (laser.tunable on iSiPP50G:
  > 40 nm tuning, threshold ~100 mA at 1553 nm, 2 mW and 0.7 % author_estimate, 6.5 ohm, ring radii, cavity ~3.4 mm; fab
  org_imec + org_ev_group), `sin_mll` (laser.comb: 3 GHz repetition rate, ~1585 nm; fab empty).
- Not entered (D259 / D259a / D408; attributed to the authors' earlier papers): Sec. III-D WTL (Fig. 8 reproduced from
  Soltanian et al. OE 2022 = lit:soltanian2022: 60 mA, 10 ohm, 13 mW, 4.2 %, 120 nm), Sec. III-E UTC PD ("we demonstrated
  ... [28]": 0.3 A/W, < 10 nA, > 4 mA, 155 GHz at -1 V (Fig. 9 caption prints 153 GHz), 135 GHz at 0 V), Sec. III-F LN on SiN
  ([34]; also EO metrics, rule 2: 5.8 V cm, 4 dB per coupon estimate, ~2 dB per facet simulated), Sec. III-G Si PD on SiN
  ([35], Fig. 11 reproduced: 0.19 A/W, 30 %, 107 pA, 6 GHz, GBP 68 GHz), Sec. III-H VCSEL / PIN PD ([36], [37], Fig. 12
  reproduced: sub-mA threshold, > 110 uW, 48 dB SMSR over 5 nm, 2.4 %, 0.3 A/W / 45 % at 850 nm), Sec. III-I GaAs nanobeam
  ([45]: 3 dB over 120 um, 750 nm 3 sigma), the earlier DFB 7 mW ([21]); alignment accuracy +/-0.5 um 3 sigma ([16]); Sec. II
  III-V/Si taper "over 1 um lateral alignment tolerance" (design statement without a loss criterion, geometry only);
  MZI modulator and 28 / 40 Gb/s eyes (rule 2).
- Orgs: imec (`org_imec`) and EV Group (`org_ev_group`) in registry. No missing org.

## Judgment calls for the auditor

1. roelkens2022 Sec. III-C mode-locked laser: entered under D408 (value sentences and Fig. 7 carry no attribution), but the
   section ends "More details ... can be found in the references [25], [26]" (authors' earlier MLL papers). Under a
   section-level reading (D858) the row would be deleted.
2. roelkens2022 Sec. III-A DFB + booster is the device of the later lit:zhang2023d (PTL 2023, not cited here); entered as
   this paper's own unattributed report with a cross-note. Waveguide-coupled powers and WPEs (both lasers) set
   author_estimate (calibration term not printed / not described).
3. roelkens2022 `tx_wtl` fab adds `org_ev_group` for "spray-coated ... at EV Group" (one process step at a named org,
   D448 analogy); borderline.
4. kim2018a `emc_g` keeps the rot0-rot4 grating-rotation siblings in one row with the device named per metric (only the
   loss is tied to rot4 and the divergence to rot0; the Fig. 4 device rotation is not stated). Converter loss 4.5 dB set
   author_estimate because it rests on the assumed typical 3 dB edge coupling (own loop-back measurement, so `derived` is
   the alternative).
5. kim2018a fab = CNST from "we have fabricated" with every author at CNST (some dual-affiliated with UMD / Texas Tech).
6. chu2009 FSR pairing: "perimeters 114.8 and 126.8 um, respectively" and "FSRs 610 and 680 GHz, respectively" pair the
   shorter ring with the smaller FSR, which contradicts c / (n_g L); FSRs entered on the double-ring row without a ring
   (D159).
7. siddharth2022 Exalos LD wavelength ranges / thresholds entered as `specification` (no method printed); `author_estimate`
   is the alternative. `ld_chip_coupling` scope `device_total` for the diode-PIC-lensed-fiber total.
8. li2017c C band inferred for the Q (pump wavelength never stated for this device).

## Registry gaps

- `grating_length_um` for laser (roelkens2022 Bragg grating 600 um stored as `length_um` with condition, zhang2023d
  precedent).
- `min_feature_rule_nm` for free_space_emitter (kim2018a duty-cycle floor 0.05, ~20 nm fabrication limit, p.4 / p.6).
- A two-line beat-note frequency / frequency-noise parameter for co-lasing lasers (li2017c 10.872 GHz, 0.6 Hz/rtHz, p.2-3).
