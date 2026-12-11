# lit_555 batch report

Distilled 2026-12-10. Papers: warner2025, donzella2015, ma2015a. Page-1 titles match the source rows. warner2025 is
the arXiv v3 preprint (2310.16155, 2025-01-03) of the listed Nature Physics 2025 paper (same title and authors); kept,
and said so in both component notes. None is a correction or erratum; no `garbled_text_layer` flag. Two-column /
figure values were read from the embedded figure images (donzella2015 img_p08-p12, upscaled x2) and page renders
(ma2015a page_09). warner2025 has no render of Extended Data Fig. 2, so its grating-coupler values come from the text.

Validation: `merge_component_staging.py data/_staging/components/lit_555 --dry-run` -> +14 components, +109 metrics,
+0 attributes, 0 errors (the 5 WARN lines belong to other, already merged batches). Notes grepped for component ids,
decision ids, rule numbers and e-mail addresses: none.

| paper | components | metrics |
|---|---|---|
| warner2025 | 2 | 20 |
| donzella2015 | 9 | 66 |
| ma2015a | 3 | 23 |
| total | 14 | 109 |

No modulator rows, so no `component_attributes.csv`.

## warner2025 (TFLN cavity electro-optic transducer driving a superconducting qubit; arXiv preprint of Nat. Phys. 2025)

- `cmp_lit_warner2025_tfln_paperclip_racetracks` (`resonator.coupled_rings`, `lnoi_rib`, 12 rows): linewidth_mhz 80
  (kappa_o/2pi, p.3), 70 (red mode) and 90 (blue mode) at the operating point (p.5), all `measured` with "extraction
  method not described"; kappa_intrinsic_mhz 25 and kappa_ext_mhz 48.5 `author_estimate` (coupling regime not shown
  from the data); mode_splitting_ghz 3.5 approx `measured` (Fig. 2(d)); geometry: film 600 nm, etch 325 nm, widths
  1000 / 3000 nm (coupling / straight sections), BOX 4.7 um, cladding 1.4 um (`design_target`). Kappa rows carry
  1530 nm `wavelength_inferred` (laser "operated around 1530 nm", p.15; Fig. 2(c) 1529-1531 nm) although p.4 prints
  the red mode at about 193 THz (about 1553 nm): conflict noted on the component.
- `cmp_lit_warner2025_tfln_gc` (`fiber_chip_coupler.grating`, `lnoi_rib`, 8 rows): ~4.5 dB/facet at peak (1560 nm)
  and ~10 dB/facet at the transducer mode pair (1530 nm), `loopback_half` / `loopback` / `derived` (Extended Data
  Fig. 2(c) is "loss per grating measured through our device"); center 1560 nm and 3-dB bandwidth 30 nm `measured`;
  period 750 nm, 15 x 15 um pad, 8 deg angle `design_target`.
- Not entered (no registry parameter, all p.5-9): peak on-chip conversion efficiency about 1.18 % at 44.2 uW
  (-13.8 dBm) on-chip pump, about 0.05 %/uW in the linear regime, g_eo/2pi about 945 Hz, cooperativity up to 1.16 %,
  bidirectional 3 dB transduction bandwidth up to 30 MHz, added noise below 0.118 +/- 0.002 photons up to 33.88 uW
  CW, simulated 40 % (1.4x) g_eo gain of the plateau electrode geometry (p.3, Extended Data Fig. 1). Microwave LC
  resonator (3.71 GHz, Q about 760), qubit, link-loss and Rabi results: not photonic components. Designed 4 GHz
  (31 pm) FSR difference from a 191 um length mismatch and the stated 5 nm Vernier period: no parameter (FSR
  difference / Vernier period), in notes. Grating "separation" 562 nm: feature not defined, no fill factor.
- Fab / facility: `org_harvard_university` (author contributions p.10: four Harvard authors fabricated the transducer)
  and facility `org_center_for_nanoscale_systems` ("fabrication of these chips was performed in part at the Center for
  Nanoscale Systems", p.9). Two MIT authors helped with Nb superconductor growth: MIT not set on these optical rows
  (judgment call (a)). Film vendor NanoLN in notes. No missing orgs.

## donzella2015 (SOI sub-wavelength-grating ring resonators without upper cladding, Opt. Express 2015)

- Eight `resonator.ring` rows (`soi_strip`), one per design: duty cycle 0.7 and 0.8 x R = 10, 20, 30, 40 um
  (period 250 nm, 500 x 220 nm blocks, air top). Per row: `q_loaded` and `extinction_db` from the Fig. 5 mean lines
  (`extracted_from_figure`, statistic mean, n_samples 2 = the Q1 / Q2 chip-quarter copies, reading uncertainty in
  notes), radius / width 500 nm / Si 220 nm (`design_target`). R = 10 and 20 um rows also: measured mean group index
  (Fig. 7(b), figure read) and 3D-FDTD simulated Q (Fig. 6(b), `simulated`). The duty-0.8 R = 20 um row also has the
  printed per-copy mean Q 1.2k (RR1 / Q1) and 1.7k (RR2 / Q2) and FSR 4.92 / 4.96 nm (`measured`, p.8).
- `cmp_lit_donzella2015_swg_ring_sensing_model` (`resonator.ring`, `row_kind: design`, 14 rows): simulated ring bulk
  sensitivity (abstract 383 nm/RIU water at duty 0.6 and 270 nm/RIU air at duty 0.7, both `gt` "exceeding"; five
  more Fig. 8(b) reads) and the Table 1 equivalent-strip effective indices (7 rows, `simulated`).
- Not entered: printed ER "~20 dB for RR1 versus ~10 dB for RR2" (p.8): conflicts with Fig. 4(a) (Q2 dips deeper
  than Q1) and Fig. 5(d) (R = 20 um: Q1 about 5 dB, Q2 about 32 dB), copy identity ambiguous, left out (D159; noted
  here only). Per-copy Fig. 5 markers (only the mean lines entered). Fig. 7(a) per-copy FSR markers (group index
  carries the same data). "Q factors of around 6k" for larger duty-0.7 rings and the overall ranges Q ~1000-6000 / ER
  ~5-35 dB (family statements, D254). Simulated FSR / MODE group index (Fig. 7). Penetration depth 199 / 162 nm and
  "more than 30 % of the field intensity" in the cladding (no parameter). S_wg (Fig. 8(a), dimensionless waveguide
  sensitivity, no parameter). Table 2 water Q 3.9k, 400 nm/RIU, iLOD and the "Q of ~4000" in water: reproduced from
  the authors' refs [30, 31] (D259 / D408). Grating couplers, SWG directional coupler, strip-SWG tapers: no
  performance values (Fig. 2(c) 200 nm gap is a simulation example; fabricated gap not stated).
- Fab / facility: `org_university_washington` fab; facility both printed names, `org_washington_nanofabrication_facility`
  (p.13 "fabricated ... at the University of Washington Nanofabrication Facility (WNF)") and
  `org_microfabrication_facility_of_the_university_of_washington` (p.7 "fabrication was carried out at ... (MFF)"),
  judgment call (d). UBC Centre for High-Throughput Phenogenomics (SEM imaging assistance, p.13): measurement support,
  not a facility. SOI wafers from Soitec in notes. No missing orgs.

## ma2015a (Ge-As-Se chalcogenide racetrack resonators at 5.2 um, Opt. Express 2015)

- `cmp_lit_ma2015a_gease_racetrack` (`resonator.ring`, platform `other`, 12 rows): loaded Q 58,000 at 5193.3 nm
  (`measured`, best; Fig. 8(b) label 58351), -3 dB width 0.089 nm, intrinsic Q 1.45e5 `derived` (coupling side
  established from the other devices' data before the ring-model fit), ring loss 0.84 dB/cm best and 0.84-1.03 dB/cm
  range `author_estimate` (an expected, simulated 0.06 dB junction loss is subtracted), FSR ~5.28 nm `measured`, group
  index 2.77 `derived` / 2.765 `simulated`, extinction ~31 dB (Fig. 8(b) read), bend radius 180 um, 2.5 um width and
  thickness (`derived` um->nm).
- `cmp_lit_ma2015a_gease_straight_wg` (`waveguide_platform.straight`, 8 rows): cutback 0.60 dB/cm at 5.2 um
  (+/- 0.08 in condition), 1.7 dB/cm at 1550 nm (method unspecified; judgment call (f)), measured core / cladding
  indices 2.595 / 2.275 at 5.2 um, top-surface roughness < 0.6 nm rms, geometry incl. 3 um Ge-As-S lower cladding as
  `box_thickness_um`.
- `cmp_lit_ma2015a_ar_coated_facet` (`fiber_chip_coupler.edge`, 3 rows): calculated facet reflection 1.3 % with the
  950 nm fluoropolymer coating (18.9 dB) and ~16 % uncoated (8.0 dB), `simulated`; fluoropolymer index 1.35 measured
  (mid-IR, wavelength inferred).
- Not entered: simulated design curves (bend radiation negligible above R = 70 um, junction loss < 0.015 dB/junction
  above R = 180 um, Fig. 1(b); silica absorption ~0.05 dB/cm with a 3 um under-cladding, Fig. 2; coupler gap vs
  length for critical coupling, Fig. 3); Payne-Lacey scattering estimate < 0.2 dB/cm (a loss component, not the
  propagation loss); Fabry-Perot fringe contrast 1.7 -> 1.1 with the AR coating (no parameter); gap / length of the
  measured ring (not stated); ~1 mW input power (measurement condition, in notes). Comparison values of other MIR
  resonators in the introduction (cited work).
- Fab / facility: fab empty (passive fabrication sentences, authors at ANU, Beihang and RMIT); facility
  `org_australian_national_fabrication_facility` ("supported by the ANU node of the ANFF", p.11), as on the merged
  yan2016 / morrison2017 chalcogenide rows. Photomask by Taiwan Mask Corporation and evaporation system vendor in
  notes (suppliers, not fab). No missing orgs.

## Judgment calls

- (a) warner2025: no `modulator.cavity` row (no Vpi, tuning efficiency or data result; holzgrafe2020 / multani2025
  precedent, D1012); fab Harvard only, MIT's Nb-growth help left out of the optical rows.
- (b) warner2025: total linewidths `measured` although the extraction is not described; intrinsic / extrinsic split
  `author_estimate` (D403). Rows at 1530 nm inferred despite the printed 193 THz.
- (c) warner2025 grating coupler per-facet values as `loopback_half` `derived` (equal-coupler split of the through-
  device loss) rather than `per_coupler` `author_estimate` (holzgrafe2020 had no stated method).
- (d) donzella2015: Fig. 5 mean lines as the per-design values (n = 2), the conflicting printed RR1 / RR2 ER pair
  withheld; both printed UW facility names set as facilities; duty-0.8 R = 40 um mean lines do not match the only
  visible (Q1) marker (noted on the row).
- (e) donzella2015: radius-independent simulated sensitivities and Table 1 indices on one `row_kind: design` model
  row instead of copies on every fabricated radius row.
- (f) ma2015a: intrinsic Q `derived` (regime from data) but ring loss `author_estimate` (simulated junction loss
  subtracted); the 1.7 dB/cm at 1550 nm placed on the straight-waveguide row (structure not named); AR-coated facet
  classed `fiber_chip_coupler.edge` although coupling is by free-space lenses.

## Registry gaps (skipped values)

- Transducer figures for `modulator.cavity` / `resonator.coupled_rings`: `transduction_efficiency_pct` (on-chip
  photon-number conversion efficiency, warner2025 1.18 % at 44.2 uW pump, p.5), `eo_coupling_rate_hz` (single-photon
  g_eo/2pi, 945 Hz, p.5), `cooperativity_pct` (1.16 %, p.5), `transduction_bw_mhz` (3 dB bandwidth of conversion vs
  microwave detuning, 30 MHz, p.5), `added_noise_photons` (< 0.118, p.7).
- SWG geometry on resonators: `subwavelength_period_nm` and `fill_factor` are not allowed for `resonator` (donzella2015
  period 250 nm, duty cycle 0.7 / 0.8, p.4 Table 1, p.9 Fig. 5 caption); kept in `core_material`. Proposed: allow both
  for resonator and wdm.
- `penetration_depth_nm` (evanescent decay length into the cladding, donzella2015 199 / 162 nm simulated, p.9) and
  `vernier_period_nm` (warner2025 5 nm, p.3): low priority.
- `junction_loss_db` (mode-mismatch loss per straight-bend junction, ma2015a < 0.015 dB at R > 180 um simulated,
  0.06 dB per ring round trip, p.4 / p.9).
