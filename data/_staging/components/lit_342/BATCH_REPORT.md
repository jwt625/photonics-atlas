# lit_342 batch report

Papers: lit:zhou2015, lit:xiang2020, lit:song2015, lit:belt2014, lit:xue2015a.
Page-1 titles match the source rows; no correction / erratum files; no garbled text layers. lit:xue2015a is the arXiv
v1 preprint (1503.06142, 2015-03-20) of the Laser & Photonics Reviews article of the source row (source.json route
arxiv): kept with a note on both components (D433).
Result: 27 components, 232 metric rows. `merge_component_staging.py data/_staging/components/lit_342 --dry-run`:
+27 components, +232 metrics, 0 errors (the two WARN lines refer to merged rows of other papers). verified_on 2026-11-29.

| paper | components | metric rows |
|---|---|---|
| zhou2015 | 0 | 0 |
| xiang2020 | 6 | 57 |
| song2015 | 8 | 67 |
| belt2014 | 11 | 93 |
| xue2015a | 2 | 15 |

## zhou2015 (On-chip light sources for silicon photonics, review, Light Sci. Appl.)

- 0 rows. Every device value (Er-related emitters, Ge-on-Si lasers, III-V/Si lasers, QD lasers on Si, Tables 1-3)
  carries a reference (rule 3). All figures are "taken from" or "revised from" cited works, incl. Figs. 10-11 (refs.
  117, 119) (D259a). No own measurement or simulation.
- No fab / facility orgs.

## xiang2020 (Nonlinear loss in high-Q Si rings for III-V/Si tunable lasers, Opt. Express)

Components (all `resonator.ring`, test rings, D400): `pulley_mm_ring_r100` (17 rows), `racetrack_qsm_ring_r100` (10),
`extended_ring_r849` / `_r711` / `_r600` (8 each), `sin_ring_r1600` (6).

- Fab empty on all rows: "We fabricate Si ring resonators" (p.3) / "we fabricated another set" (p.6) with authors at
  UC Santa Barbara (7) and Morton Photonics (1): fabricating org not unambiguous (D80b; gu2021 precedent). The Si3N4
  ring is only "a fabricated Si3N4 high-Q cavity" (p.8). Acknowledgment thanks one person for sample preparation
  (staff thanks, no org). No facility.
- Basis: all intrinsic Q `author_estimate` (Q0 from Qc = 2Ql / (1 - sqrt(Tmin)); coupling regime not determined from
  the data, D403). Ring losses 0.3 / 0.4 / > 1 dB/cm and Si3N4 ~3.3 dB/m (0.033 dB/cm) `author_estimate` (from Q0
  with an unstated group index, D76; D256a for the dB/m conversion). Quasi-single-mode cold loss 0.57 dB/cm read off
  Fig. 5 (`extracted_from_figure`, +/- 0.02; the text gives no number). Mode areas 0.65 / 0.42 um2 `simulated`
  (Fig. 1(d) stated as simulated); 0.91 / 10 um2 `author_estimate` (origin not stated in the sentence). Finesse ~650
  `author_estimate` (origin not stated).
- Judgment call: the two multimode pulley rings (Fig. 1(e) Q0 2.4 M; Fig. 2 Q0c 1.7 M, FSR 1.044 nm, power sweep) are
  one component row (one set of pulley-ring dimensions, no design difference stated; rule 9) with the device named in
  each metric condition. Alternative: two rows.
- Extended rings: one row per radius (sibling designs); Q0 0.74 / 0.77 / 0.74 M mapped from the Fig. 3(e) panel
  labels. The group statements "loss kept around 0.9 dB/cm" and "Q0 around 0.75 x 10^6" (one Fig. 5 curve for the
  three rings) are notes, not rows (D254).
- Si3N4 ring: Fig. 4(a) labels 2.8 um and 12 um over the two Si3N4 strips are not entered (which is bus and which is
  ring not stated); 90 nm thickness and 8 um lower oxide entered as `extracted_from_figure`.
- Wavelengths: Fig. 2 device rows use the Fig. 2(a) resonance near 1568.44 nm (inferred); extended rings 1548-1552
  nm (Fig. 3(c)-(d) axis, inferred); Fig. 1 devices and the Si3N4 ring `band: unspecified` (not stated).
- Not entered: thermal impedance ~277 K/W and intracavity intensity ~200 mW/um2 at 6.5 dBm (model results with an
  assumed 23 ns carrier lifetime, p.4; see gaps), resonance-shift decomposition (46 / 23 pm, model), nonlinear-loss
  onset ~0.5 mW / ~80 mW/um2 and "dominates at ~2.5 mW" (no parameter), Q 4 M of ref. [11] and 1.1 M of ref. [10]
  (cited), 120 Hz linewidth (cited state of the art).

## song2015 (High-density waveguide superlattices with low crosstalk, Nat. Commun.)

Components: six `waveguide_platform.other` superlattice rows (crosstalk_db, D851 waveguide-array definition) and two
`waveguide_platform.straight` Si-wire rows:
`sc3_pitch1000_l200_man` (9 rows), `sc3_pitch800_man` (7), `sc5_pitch800_l200_man` (10), `sc5_l500_man` (10),
`sc5_pitch800_l500_hsq` (13), `sc5x5_pitch780_l500_hsq` (12), `si_wire_w450_hsq` (3), `si_wire_w330_hsq` (3).

- Fab empty: author contributions name W.S. for the fabrication (p.8), affiliated with Rutgers University, which is
  not in the registry (see missing orgs; under D395 it would be the fab org). Facility
  `org_center_for_functional_nanomaterials`: "research was carried out in part at" CFN, Brookhaven (p.8); CFN
  co-authors contributed to solving fabrication issues. Not set as fab (no statement that CFN processed the samples).
- Crosstalk stored as positive suppression (printed negative dB). SC3 1 um: peaks of the crosstalk channels -24 to
  -20 dB entered as a range 20-24 (`statistic: range`); simulated nearest-neighbour < -30 dB (`simulated`). SC3 0.8 um:
  "can surge above -10 dB" -> 10 `lt`. SC5 ma-N 200 um: XTmax -18.8 dB. SC5 ma-N 500 um: "above -15 dB" -> 15 `lt`.
  SC5 HSQ 0.8 um 500 um: XTmax(10,9) -21.1 dB at ~1565 nm, XTmax(6,7) -21.7, XTmax(8,7) -25.5 (Methods p.8), summed
  overall crosstalk < -20.2 dB (`author_estimate`, equal input power assumed). Five-supercell SC5 0.78 um: XTmax(15,10)
  -21 dB, all channels < -20 dB (1500-1570 nm), < -25 dB for lambda <= 1530 nm.
- Pitch is in `condition` (no pitch parameter for waveguide_platform; see gaps). Wavelength ranges for the
  max-over-spectrum values come from the Fig. 3 / Fig. 4 axes (inferred).
- Propagation loss: "~0.6 dB/mm to ~0.9 dB/mm as the width decreases from 450 nm to 330 nm" (HSQ, p.7) entered as two
  Si-wire rows (6 / 9 dB/cm, `derived` from dB/mm, `approx`); method and wavelength not stated (`band: unspecified`).
- Not entered: SEM width statistics (mean offsets -60 / -119 / -26 / -87 nm, std < 2.7 nm, overall shift ~12 nm;
  p.5 Fig. 5): "a SC5 superlattice fabricated by HSQ" does not say which of the two HSQ samples (D159); "spreading
  into the -30 to -20 dB range" (statistics description); identical waveguides 10a apart "approximately -30 dB or
  lower" (noise floor); ma-N loss "about twice" HSQ (relative); loss difference < 0.8 dB between widths (no matching
  parameter); SC2 pair about -4 dB at 0.8 um (Supplementary Fig. 1, simulated, design only, supplement not in the
  text); simulated small-variation gains of 1-2 dB (p.6); 0.01 mm2 / 0.5 mm2 demultiplexer area estimate (p.7);
  -60 dB stray-light estimate (setup).
- Platform `soi` (etch through the top Si stated; cross-section otherwise not described).

## belt2014 (Er-doped waveguide DBR and DFB laser arrays in an ultra-low-loss Si3N4 platform, Opt. Express)

Components: five `laser.dbr` (Bragg periods 478 / 480 / 482 / 484 / 486 nm), four `laser.dfb` (478 / 482 / 486 /
490 nm), `undoped_reference_wg` (waveguide_platform.straight, 1 row), `polished_facet` (fiber_chip_coupler.edge, 2).

- Fab empty: fabrication described passively (p.2), both authors at UCSB (D80b). No facility named.
- One row per grating period (sibling designs, Table 1). Per laser: lasing wavelength, threshold (launched pump), slope
  efficiency, SMSR > 50 dB (stated for all devices), period, Si3N4 width / length / 80 nm core / 15 um oxide.
- Judgment call: the printed "pump-to-signal conversion efficiency (eta)" is entered as `optical_slope_efficiency_pct`
  (`power_conversion_efficiency_pct` is not allowed for laser). The abstract and p.4 call it slope efficiency, and it
  matches the above-threshold slope of the printed L-I end points (DFB 0.27 mW / (55 - 21) mW = 0.79 % vs 0.77 %;
  overall efficiency would be 0.49 %).
- Thresholds / efficiencies `measured` (Table 1 "Measured Performance Parameters"). On-chip output powers 2.1 mW (DBR
  486) and 0.27 mW (DFB 482) `author_estimate`: the on-chip reference rests on the "approximately 6.3 dB" signal
  coupling loss of unstated origin (rule 4).
- kappa: HR mirror ~100 cm-1 on all DBR rows (stated for the DBR designs); LR mirror ~30 cm-1 and DFB ~16 cm-1 are
  stated for "the set with the best performance" and entered only on the best devices (DBR 486: 11 mW / 5.2 %; DFB
  482: 21 mW / 0.77 %); other rows carry a note (D159). All kappa `author_estimate` (design, origin not stated, D82a).
- Platform `al2o3` for the lasers and facet (Fig. 1 mode mainly in the Al2O3:Er3+ layer over the 80 nm Si3N4 core;
  purnawirman2017 precedent); the un-doped reference sample platform is left empty (stack not described, D422).
- Fig. 4 caption swaps the DBR / DFB lasing wavelengths relative to the text and Table 1; text and Table 1 used.
- Facet coupling losses 6.3 dB (1550 nm TE signal) and 5.4 dB (974 nm pump) `author_estimate`, `per_facet` (pump in
  and signal out through the same facet via the WDM).
- Not entered: Er concentration 1.3e20 cm-3 (no parameter; in core_material), cited ULLW loss < 0.1 dB/m and 0.7 dB
  fiber coupling (ref. [1]), the authors' earlier 7.5 mm DFB values (ref. [3]), mirror lengths 1.5 mm (no grating
  length parameter for laser; in core_material), Fig. 6 double-pass DBR (concept).

## xue2015a (Normal-dispersion microcombs by controllable mode interactions, arXiv preprint of the LPR article)

Components: `coupled_sin_rings` (resonator.coupled_rings, 12 rows) and `normal_dispersion_comb` (laser.comb, 3 rows),
one device in two classes (D396, cross-notes; girardi2025 pattern).

- Fab / facility empty: no fabrication statement or facility acknowledgment; Birck Nanotechnology Center appears only
  as an affiliation.
- Rings: radii 60 / 58 um, FSR 378 / 391 GHz, loaded Q 7.5e5 / 3.7e5 (from linewidths away from the crossing,
  `measured`), D2/2pi ~ -16 MHz -> d2_khz -16000 (`derived`, unit), beta2 ~ 130 ps2/km (`derived`, computed by the
  authors from D2), heater tuning -600 / -30 MHz/mW converted to 4.79 / 0.24 pm/mW at 193.77 THz (`derived`, dahlem2010
  precedent), cross-section 1.3 um x 600 nm entered as width 1300 nm / thickness 600 nm in the printed order.
- Comb: repetition rate ~378 GHz (1-FSR, 1 W pump), ~2.27 THz (6-FSR, `derived` THz -> GHz), ~378 GHz low-noise
  mode-locked state (1.8 W pump).
- Not entered: 10-dB bandwidth ~15 THz (120 nm) of the low-noise comb (see gaps); 130 fs pulse / 200 fs
  autocorrelation (pulse formed by an external line-by-line shaper on part of the comb, and the sentence may refer to
  the calculated trace); inter-ring coupling rate 1.05e10 s-1 (coupled-mode fit parameter); "several GHz" shifts and
  10^4 ps2/km equivalent dispersion (order-of-magnitude statements); pump powers (conditions only).

## Missing fab / facility orgs

- Rutgers University (fab role): lit:song2015 p.1 affiliation 1 "Department of Electrical and Computer Engineering,
  Rutgers University" and p.8 author contributions (W.S. conducted the fabrication). No `rutgers` entry in
  organizations.csv or org_aliases.csv. Rows waiting: the eight cmp_lit_song2015_* components.

## Registry gaps

1. `thermal_resistance_k_per_w` for resonator: xiang2020 "derived thermal impedance is around 277 K/W" of the Si ring
   (p.4, model-derived). Proposed allowance: resonator (temperature rise per W of absorbed power, method in condition).
2. `bw_10db_nm` for laser (comb 10-dB width): xue2015a 10-dB bandwidth ~15 THz (120 nm) (p.4). comb_span_nm excludes
   10-dB widths and bw_10db_nm allows only wdm / reflector / mode_converter. Proposed allowance: laser (comb envelope
   10-dB width).
3. `pitch_um` for waveguide_platform (waveguide-array pitch): song2015 1 / 0.8 / 0.78 um (p.3-5), now in condition of
   six crosstalk components (D250 had rejected it on single values). Proposed allowance: waveguide_platform
   (centre-to-centre pitch of a waveguide array).
4. Inter-resonator coupling rate: xue2015a kappa = 1.05e10 s-1 (p.3, fit parameter). Proposed: `coupling_rate_ghz`
   (resonator, kappa / 2 pi) only if more examples appear; not proposed now.
