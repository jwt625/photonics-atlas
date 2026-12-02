# lit_377 batch report

Distilled 2026-12-02. Papers: lit:wang2022d, lit:marpaung2019, lit:snyder2013a, lit:sysak2007, lit:kippenberg2011.
Totals: 7 components, 50 metric rows.
Validator: `merge_component_staging.py data/_staging/components/lit_377 --dry-run` -> +7 components, +50 metrics,
0 errors (the two WARN lines name rows of other batches: guo2024a, ni2025b).

Page-1 titles match the source rows for all five papers (no erratum, no other paper). None had merged or staged rows.
Figure values were read off the page renders (`figures/page_NN.png`).

## lit:wang2022d (Si3N4 stress-optic PZT microring modulator, Opt. Express 2022): 2 components, 14 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_wang2022d_sin_ring_r625 | resonator.ring | 10 |
| cmp_lit_wang2022d_pzt_actuator | phase_shifter.other | 4 |

- Ring: FWHM 54.52 MHz, Q_L 3.6 M (measured), Q_i 7.1 M and 0.03 dB/cm (`author_estimate`, D403: coupling regime not
  determined), ER 14 dB over the full tuning range, tuning range about 28 pm at 20 V (Fig. 3(c) reading; the text's
  4 GHz not converted), R 625 um, 175 nm core, 15 um BOX, 6 um TEOS cladding (`design_target`).
- Actuator: -1.6 pm/V (measured linear fit, sign as printed), VpiL 43 V cm (`derived`, jin2018 precedent), 20 nW at
  20 V as `tuning_power_mw` 2e-5 (`derived`, dong2019 precedent), 3-dB modulation bandwidth 20 MHz as `bw3db_khz`
  20000 (`derived`).
- Not entered: VpiL-alpha 1.3 V dB, IMD3 SFDR 65.1 / 73.8 dB Hz^2/3 at 1 / 10 MHz, 6-dB bandwidth 25 MHz, modulation
  depth 0.48 (no parameter); PDH noise reduction, tracking-loop bandwidth 0.9 MHz, lock 130 us / settling 8 us
  (system-level); Supp. Fig. S1(d) PZT-above-waveguide Q / loss change (~20 %, no per-device values); Table 1 rows of
  other works and the 1e8-Q reference cavity (ref. [56], authors' earlier work; rule 3, D259); actuator geometry (PZT
  500 nm, 2 um offset, Pt / TiO2 stack) has no parameter outside heater_* (in core_material).
- Printed conflicts (D417, text values entered): Table 1 QL 3.5 M / Qin 7 M / 1.59 pm/V vs text 3.6 M / 7.1 M / 1.6.
- Fab / facility: `org_honeywell` borderline on both rows (D84b): acknowledgment (p.9) thanks a Honeywell staff member
  and a General Technical Services staff member "for their efforts in fabrication of the devices" (not split by part).
  Waveguide process cited to ref. [47], passive fabrication text, no facility.
- Missing org: "General Technical Services" (p.9 Acknowledgments; fab role, borderline D84b). Not in
  `organizations.csv` / `org_aliases.csv` (the merged jin2018 note also mentions it without an id).

## lit:marpaung2019 (Integrated microwave photonics, Nature Photonics 2019 review): 0 components, 0 metrics

- Every device value is cited work (rule 3): LNOI modulator 1.4 V / 40 GHz / 100 GHz (ref. 47), plasmonic 170 GHz
  (ref. 55), RAMZI 117 dB Hz^2/3 (ref. 59), OEO -91 dBc/Hz (ref. 61), Kerr / Brillouin oscillators (refs. 68-69),
  SBS filters (ref. 19), meshes (refs. 20, 98), Table 2 filters (refs. 21, 73, 19, 103, 104, 105). Refs. 19, 102 and
  103 list the first author: the authors' own earlier work (D259 / D408).
- Table 1 and Box 2 are platform-generic ranges (loss 0.1-3 / 0.01-0.2 / 1.5-3 dB/cm, bend radii, coupling loss),
  not device results. All figures are adapted from cited papers.

## lit:snyder2013a (hybrid integration of a tunable laser with an SOI PIC via a ceramic micro-optical bench, JLT 2013): 4 components, 17 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_snyder2013a_mob | micro_optics.other | 8 |
| cmp_lit_snyder2013a_soi_gc_pair | fiber_chip_coupler.grating | 3 |
| cmp_lit_snyder2013a_tunable_laser | laser.other | 2 |
| cmp_lit_snyder2013a_fp_laser | laser.other | 4 |

- MOB (bundalo2022 precedent, platform empty): laser-to-input-grating excess loss 3.89 dB mean (+/- 0.43, meaning and n
  not printed) and 3.36 dB best, `measured`, scope `per_interface`, method `reference_structure` (GC-path spectrum
  subtracted); simulated 3.38 / 3.19 / 2.84 dB; 1-dB placement half-width 2 um (`derived` from the printed 4 um
  range); 10 deg beam angle (`design_target`); ball-lens radius 150 um (`derived` from 300 um).
- GC pair: Fig. 16 "Grating (dB)" trace about 10.3-13.5 dB over 1540-1564 nm (`extracted_from_figure`,
  `fiber_to_fiber`, two couplers, not halved); 450 x 220 nm waveguide.
- Tunable laser: SMSR > 32 dB for 77 tunings (1551.1 / 1552.8 nm clusters) and > 30 dB for 180 tunings, at the
  output fiber.
- FP lasers (Eblana): 30-34 mW at 100 mA and 30 / 24 deg FWHM divergence (`specification`, manufacturer data),
  threshold < 20 mA (`author_estimate` from "20 mA, or just above threshold").
- Not entered: AR-coated design 1.74 dB and isolator-stack design 2.2 dB (simulated, not built); simulated tolerances
  (working distance < 0.3 dB over 18 um, lateral 0.1 dB at +/- 15 um, ball-lens height ~0.7 dB) and the measured
  3-dB window (Fig. 14, about +/- 3.5 um): no allowed micro_optics parameter; "> 55 % of tunings SMSR > 20 dB";
  tuning span off Fig. 16; thermal simulations; microstrip / CPW widths; Luxtera 0.75 dB grating and the 4 um thick
  SOI -2.7 dB (cited, rule 3); grating 12 x 20 um (length vs width not stated).
- Fab / facility: MOB, GC pair empty (passive assembly; unnamed submount maker; all-Tyndall authorship not enough,
  D80b). FP lasers `org_eblana_photonics` (purchased device under test with manufacturer characterization, p.7, p.9).
  Tunable laser `org_tyndall_national_institute` borderline ("for providing the tunable lasers", p.9).
- Missing org: none.

## lit:sysak2007 (thermal analysis of a hybrid silicon evanescent laser, Opt. Express 2007): 1 component, 19 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_sysak2007_fp_hsel_850um | laser.heterogeneous | 19 |

- T0 51 K and ZT 41.8 K/W (`derived`: printed in oC and oC/W, D256), FEM ZT 43.5 K/W (`simulated`), dlambda/dT
  67 pm/K and self-heating 2.8 pm/mW (`derived` unit changes of the Fig. 4 labels), pulsed thresholds about 68 mA
  (20 C) and 112 mA (45 C) and CW peak powers about 16.2 / 12.1 / 8.1 / 4.0 mW at 15 / 25 / 35 / 45 C
  (`extracted_from_figure`), LI-model inputs injection efficiency 70 %, modal loss 10 cm-1, facet reflectivity 38 %
  (`author_estimate`, origin not stated), geometry: 2 um rib, 0.5 um etch, 850 um length, 12 um mesa, 1 um BOX.
- Not entered: T1 100 C (no parameter), I0 / Ip0 fit parameters, TLM layer resistances 3.3 / 2.9 ohm and calculated
  0.3 ohm (not a device series resistance), simulated BOX share 25.2 C/W and no-BOX design 18.3 C/W, R2 values,
  cited intro values (ref. [4]) and thermal conductivities (ref. [6]).
- Printed conflict (D417): the conclusion swaps measured / simulated ZT (43.5 experimental, 41.5 simulated) against
  the abstract and Secs. 1, 4, 5 (41.8 measured, 43.5 simulated); body values entered, noted. Fig. 5 "Rib width
  8 um" is the trench-to-trench span; waveguide width 2 um (p.2).
- Fab / facility: empty (passive fabrication, process cited to ref. [4]; authors at Intel and UCSB). Missing org: none.

## lit:kippenberg2011 (Microresonator-based optical frequency combs, Science 2011 review): 0 components, 0 metrics

- Every device value is cited work: toroid 375 GHz / > 350 nm and octave comb (refs. 15, 24), 88 GHz stabilized comb
  (ref. 25), crystalline Q > 1e10 / 12 and 25 GHz (refs. 23, 27), SiN 204 GHz / 300 mW (refs. 30-31), Hydex Q > 1e6
  (ref. 32), SiN n2. Refs. 22, 25 and 26 list the first author (D259 / D408). Fig. 4 is a technology map.

## Judgment calls for the auditor

1. wang2022d fab `org_honeywell` on both rows from a staff-thanks fabrication acknowledgment (D84b), with General
   Technical Services reported but not entered.
2. wang2022d `tuning_range_nm` 0.028 read off Fig. 3(c) while the text prints 4 GHz (not converted, wavelength-based
   conversion avoided); VpiL 43 V cm `derived` with no printed formula.
3. snyder2013a MOB loss `measured` although its denominator is the manufacturer's per-laser power (alternative:
   `author_estimate`); scope `per_interface` with the grating path subtracted (alternative: `de_embedded`).
4. snyder2013a tunable laser fab `org_tyndall_national_institute` from "for providing the tunable lasers" (supplier
   reading as in bundalo2022); FP threshold `< 20 mA` from wording only.
5. snyder2013a GC pair row from the Fig. 16 overlay trace (relative OSA plot axis, labelled in dB).
6. sysak2007 LI-model inputs (70 %, 10 cm-1, 38 %) entered as `author_estimate`; they may be carried over from
   ref. [4] (not stated).

## Registry gaps (skipped value, locator, proposed definition)

- `sfdr_db_hz23` (phase_shifter, switch_fabric): wang2022d IMD3 SFDR 65.1 / 73.8 dB Hz^2/3 at 1 / 10 MHz (p.5, Fig. 4(b)-(c)).
  Proposed: "IMD3 spurious-free dynamic range of a non-EO modulator / actuator at the stated RF frequency, noise floor
  and bias in condition".
- `vpi_l_alpha_v_db` (phase_shifter): wang2022d 1.3 V dB (p.4); merged jin2018 1.1 V dB. Proposed: "VpiL times
  propagation loss (V dB) as printed".
- `characteristic_temperature_t1_k` (laser): sysak2007 T1 = 100 C (p.3, Fig. 3(b)). Proposed: "above-threshold
  characteristic temperature T1 of the differential efficiency / current above threshold (I - Ith = Ip0 exp(T/T1)),
  temperature range in condition".
- `misalignment_excess_loss_db` and `tol_3db_lateral_um` for `micro_optics`: snyder2013a simulated working-distance
  < 0.3 dB over 18 um, lateral 0.1 dB at +/- 15 um, ball-lens height ~0.7 dB (p.2-3, Fig. 3) and the measured Fig. 14
  3-dB window (about +/- 3.5 um, p.7). Proposed: widen both allowances to micro_optics.
