# lit_483 batch report

Distilled 2026-12-06. Papers: lit:savanier2016, lit:chen2022i, lit:nakamura2016a, lit:leuthold2001, lit:vanackere2020.
Totals: 12 components, 84 metric rows, 7 attribute rows (modulator). `merge_component_staging.py --dry-run`: 0 errors
(the 3 warnings are on rows of other batches already merged).

Page-1 titles match the source rows for all five papers. No paper had a garbled-text flag; leuthold2001 (IEEE copy)
lost its equation constants and figure axes in the text layer, so Eqs. (5)-(7) and Fig. 3 were read from
`figures/page_04.png`; vanackere2020 (IEEE copy) numbers were checked against `page_02.png` / `page_03.png` and match the
text. All needed page renders were cached; none rendered from the PDF.

## lit:savanier2016 (5 components, 27 metrics)

- `cmp_lit_savanier2016_ring_r20_h220`, `_ring_r20_h340`, `_ring_r10_h220` (resonator.ring, soi_rib): loaded Q
  (measured, p.7 / Table 1 p.12), intrinsic-Q upper bounds 9.2e5 / 5.6e5 (author_estimate, qualifier le: computed from
  test-waveguide loss with the coupler assumed lossless, p.7), power coupling |kappa|^2 0.018 / 0.005 entered as 1.8 /
  0.5 % (author_estimate: rests on assumed coupler loss and simulated ng, p.7 and p.12), geometry (650 nm rib, 220 /
  340 nm height, 70 nm slab, 200 nm gap for R = 20 um, 3 um BOX).
- `cmp_lit_savanier2016_wg_rib_h220`, `_wg_rib_h340` (waveguide_platform.straight, paperclip test waveguides):
  cutback loss 0.74 / 1.23 dB/cm at 1550 nm (printed negative), calculated GVD from Table 1 (+1.33 / +0.14 ps2/m ->
  1330 / 140 ps2/km, simulated; text gives the same as D = -1040 / -110 ps/nm-km).
- Fab: `org_astar_ime` ("Our devices were fabricated at IME (Singapore)", p.4; acknowledgment thanks A*STAR IME staff
  for device fabrication, p.16). No process name printed. No facility.
- Not entered: pair generation rate, CAR, average pump power, generation probability per gate (Table 1 p.12, Fig. 4-6;
  no registry parameter); intensity enhancement factor 173 (p.10, no parameter); calculated TPA loss 0.02 dB/cm at
  -10 dBm (p.10; nonlinear, intensity-dependent); AFM rms sidewall roughness 2.6 nm (p.7: "test waveguides similar to
  those used to form the microring", not tied to the 220 or 340 nm cross-section, sample identity ambiguous -> notes);
  fiber-to-waveguide insertion loss "-3 dB" from a separate calibration (p.10: coupler type never stated, setup
  calibration; judgment call, see below); off-chip filter losses and SPAD efficiency (setup); PGR model predictions
  (364 / 33 / 268 / 20 MHz, p.11-12, model outputs); Table 1 rows of other works (cited).

## lit:chen2022i (1 component, 23 metrics)

- `cmp_lit_chen2022i_tc_mops_1x2_5mode` (splitter.other, soi_strip): measured over 1520-1600 nm (Fig. 9, p.10; abstract):
  excess loss 0.089-1.50 dB (printed as "insertion loss", defined as -10 log((P_O1 + P_O2)/P_in), Eq. 11 -> loss below
  the ideal split, so excess_loss_db, scope per_component, reference = cascaded pair of mode (de)multiplexers
  subtracted), mode crosstalk 14.12-23.96 dB, power uniformity 0.041-0.88 dB (imbalance_db). Simulated summary (FDTD,
  nominal widths, 1500-1600 nm): excess loss < 0.46, crosstalk > 23.16, imbalance < 0.0036 dB. Geometry: 220 nm Si,
  150 nm gap, five bus widths (converted um -> nm, derived), nine stage coupling lengths, total length 120 um (Table 4).
- Fab: `org_astar_ime` ("fabricated on an 8-inch SOI wafer at Institute of Microelectronics, Singapore", p.9). No
  process name. No facility.
- Not entered: per-mode simulated values and the width-deviation / temperature tolerance tables (Tables 2-3, p.8-9;
  the summary row covers the nominal design; the +/- 20 nm statement "IL < 1.10 dB" is a performance-under-deviation
  bound, not a width window for a fixed criterion); segment widths (Table 1, p.6); stage-level FoM curves (Fig. 3-4);
  the five-channel mode (de)multiplexer on the chip (authors' earlier design, ref. 16, no values in this paper); Table 4
  rows of other works.

## lit:nakamura2016a (2 components, 7 metrics)

- Simulation-only design paper (3D FDTD); both rows `row_kind design`.
- `cmp_lit_nakamura2016a_l3_round8_design` (resonator.photonic_crystal): Qdesign 5,020,000 as q_intrinsic (simulated,
  precedent asano2006 / asano2017 rows), mode volume about 0.75 (lambda/n)^3 read off Fig. 3 (simulated, +/- 0.01),
  lattice constant 410 nm, hole diameter 216 nm (derived from r = 108 nm), slab 220 nm.
- `cmp_lit_nakamura2016a_h0_round3_design` (resonator.photonic_crystal): Qdesign 1,670,000, mode volume about 0.33
  (lambda/n)^3 read off Fig. 6. Geometry only in units of a (r = 0.26a, t = 0.6a; a not stated) -> not entered.
- Fab / facility: none (no fabrication; acknowledgment is program funding only).
- Not entered: intermediate-round Q values (in component notes: L3 5,600 / 139,000 / 254,000; H0 173,000 / 284,000 /
  976,000), hole shifts per round (Fig. 2, Fig. 5), cited Q values (refs. 30, 35).

## lit:leuthold2001 (2 components, 11 metrics)

- `cmp_lit_leuthold2001_tunable_mmi_2x2` (splitter.mmi, inp, fabricated): excess loss 0.2 dB vs straight waveguides of
  the same length (measured, p.5); measured split ratio tuning read off Fig. 3(c): cross port 42-59.5 %, bar port 41-55 %
  (extracted_from_figure, +/- 1 %; the extreme centre-bias points at 30 mA sit on the plot border); geometry 200 x 11.3
  um MMI, 260 nm Q1.3 core, 1.5 um InP top cladding.
- `cmp_lit_leuthold2001_tunable_mmi_2x2_50um_pads_design` (splitter.mmi, design): simulated minimum off ratios 18 dB
  (bar output, edge bias) and 20 dB (cross output, centre bias) as extinction_db (p.5, Fig. 3(b)); the simulated
  design uses 50 um pads while the fabricated MMIs use 25 um pads (p.4), so it is a separate design row.
- Fab: empty (no fabrication statement; "have been realized"; both authors Bell Labs, Lucent). No facility.
- Not entered: measured free-carrier loss constant a = 7.0 /(mA cm) (Eq. 5, p.4), fitted index-change coefficient
  b = -1.8e-4 per mA (Eq. 6), calculated confinement factor 0.37 (p.4) -- no splitter parameter (see registry gaps);
  BPM example of Fig. 1 (50:50 -> 20:80 / 80:20 for a 0.15 % index change; pad geometry only drawn); asymmetric 28:72,
  15:85, 0:100, 1x3 and butterfly MMIs (Sec. V-VI: simulation only, geometry given only symbolically, the untuned
  ratios cited from refs. 8, 20); the 14 dB ON-OFF improvement in the authors' wavelength converter (ref. 4, cited).
  No wavelength is stated anywhere in the paper (band unspecified with a note).

## lit:vanackere2020 (2 components, 16 metrics, 7 attributes)

- `cmp_lit_vanackere2020_ln_coupon_on_sin` (waveguide_platform.transition, lnoi_loaded_sin): loss of one printed coupon
  (two transitions + 1 mm hybrid section) about 4 dB (author_estimate, method indirect: computed from the 12.0 dB MZI
  extinction with the couponless arm assumed lossless, p.2), FDTD transition loss about 2.0 dB per facet (simulated),
  geometry (SiN 300 nm x 1.4 um, LN 300 nm, BCB about 100 nm as gap_nm, 3.3 um BOX, 1 mm coupon).
- `cmp_lit_vanackere2020_mod` (modulator.mzm, lnoi_loaded_sin): VpiL 5.5 V cm (measured: linear fit inside the
  -40..+40 V data at 1550 nm; paper says "we estimate"), simulated 6.0 V cm, insertion loss about 7 dB at 1550 nm
  (author_estimate, scope unspecified: "estimated", method and reference plane not stated), electrode length 900 um,
  gap 6.5 um, thickness 0.5 um, LN 300 nm, BOX 3.3 um. Attributes: eo_material, eo_effect, integration, drive
  single_ended, vpi_convention mzm_single_arm (derived), waveguide_orientation, substrate. Crystal cut not stated (not
  entered).
- Fab: empty (no named fabricator; authors at Ghent University-imec and ULB). Wafer / film suppliers in notes: NanoLN
  (LN thin film), LioniX (LPCVD SiN wafer). No facility.
- Not entered: passive MZI FSR about 12 nm and ER 12.0 dB (Fig. 2) -- they belong to the passive test MZI, which the
  paper does not identify with the modulator of Fig. 3 (fringe spacing differs); no class allowance for a passive
  waveguide_platform row, so they are in the coupon row's notes; transfer-printing alignment "< 0.5 um in state-of-the-art
  tools" (generic tool capability, not measured here).

## Judgment calls for the auditor

1. savanier2016 fiber-to-waveguide insertion loss "-3 dB" (p.10) not entered: coupler type and scope never stated; it is
   a calibration input for the PGR correction. Alternative: a `fiber_chip_coupler.other` row, scope unspecified.
2. savanier2016 intrinsic Q entered as `q_intrinsic` with qualifier `le` (paper: "upper-bound"); the |kappa|^2 values as
   `power_coupling_pct` (author_estimate). GVD placed on the waveguide rows (cross-section property), not on the rings.
3. savanier2016 loaded-Q band `c_band` inferred (spectra 1520-1600 nm, loss / GVD at 1550 nm).
4. chen2022i class `splitter.other` (multimode power splitter; not a mode converter). Printed "insertion loss" entered
   as `excess_loss_db` (definition is relative to the summed outputs). Only the nominal simulated summary entered.
5. nakamura2016a platform left empty (slab index 3.46 / 3.4, material not named in the design sections); notomi2004
   precedent used `soi` because that paper names Si. Qdesign as `q_intrinsic` simulated. L3 wavelength 1550 nm
   inferred from "assuming operation in the optical communication band (~1.55 um)"; H0 band unspecified.
6. leuthold2001 tunable MMI kept as `splitter.mmi` (tunable coupler; the paper calls switching a prospect), not
   `switch_fabric.other`. Split-ratio ranges include the two 30 mA centre-bias points drawn on the plot border.
7. vanackere2020 modulator insertion loss scope `unspecified`; coupon loss method `indirect`. Written
   `component_attributes.csv` for the modulator row (the brief listed only components / metrics; the modulator rules
   and recent lit batches with modulators include it).

## Missing fab / facility orgs

None. IME is in the registry as `org_astar_ime` (aliases "IME", "Institute of Microelectronics").

## Registry gaps (skipped value, locator, proposed definition)

- `pair_generation_rate_hz` (resonator / waveguide_platform): savanier2016 470 kHz / 57 kHz / 83 kHz on-chip at 8 / 8 /
  79 uW average pump (Table 1, p.12) -- "on-chip photon-pair generation rate of a SFWM / SPDC source at the stated pump
  power and pump regime (CW / pulsed, peak power) in condition".
- `car` (resonator): savanier2016 CAR 60 / 22 / 65 (Table 1, p.12; Fig. 5(b)) -- "coincidences-to-accidentals ratio of a
  photon-pair source at the stated pump power".
- `intensity_enhancement` (resonator): savanier2016 173 (p.10) -- "ratio of circulating to bus-waveguide intensity on
  resonance".
- splitter tuning coefficients: leuthold2001 free-carrier loss 7.0 /(mA cm) (Eq. 5), index change -1.8e-4 /mA (Eq. 6),
  confinement factor 0.37 (p.4; `confinement_factor_pct` exists but not for class splitter) -- propose widening
  `confinement_factor_pct` to splitter; the two current coefficients are single-paper values (defer).
- extinction / FSR of a passive test MZI on a `waveguide_platform` row: vanackere2020 ER 12.0 dB, FSR about 12 nm (p.2,
  Fig. 2) -- single case, defer.
