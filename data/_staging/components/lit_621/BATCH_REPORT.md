# lit_621 batch report (2026-12-14)

Papers: wang2022g, jiang2019a, chakraborty2020. Total 5 components, 54 metric rows, 14 attributes. Page-1 titles match the source rows. `merge_component_staging.py --dry-run`: 0 errors.

| paper | components | metrics | attributes |
|---|---|---|---|
| wang2022g | 0 | 0 | 0 |
| jiang2019a | 2 | 31 | 0 |
| chakraborty2020 | 3 | 23 | 14 |

## wang2022g (0 rows)

Review of Si-Ge avalanche photodiodes. Every device value in the text (p.5-13), Table 1 (p.14) and the receiver section (p.15-17) carries a reference number, including those from the first author's earlier papers (refs. 40, 61, 94, 100, 101). The data statement (p.18) says no datasets were generated. No own measurement or simulation, so nothing entered.

## jiang2019a

Rows: `omc_nanobeam` (resonator.photonic_crystal, 30 metrics), `edge_taper` (fiber_chip_coupler.edge, 1 metric). arXiv v1 with supplement.

Judgment calls:
- One row for the cavity design on X-cut and Y-cut chips (the paper calls the design identical, p.3). Cut and angle are in the conditions. The paper does not print the cut of the Fig. 2(b) device (Q 2.5e5 / 3.5e5), so separate rows per cut would need a guess.
- `q_intrinsic` 3.5e5 is `author_estimate`: coupling regime not stated for the reflection fit. The supplement (p.14) fits kappa_e and kappa_i from the probe phase response, but not explicitly for this value.
- Fig. 8 highest loaded and intrinsic Q per cut are figure readings (4 rows). Fig. 4 breathing-mode frequencies are figure readings (3 rows); the text prints only "close to 2 GHz".
- Taper efficiency about 50 % is `author_estimate`: origin not stated, and the sentence cites ref. 9. If the auditor reads it as a cited value, delete the row.
- Fab org_stanford_university: "We fabricated" (p.10), all authors at Stanford (p.1). Facilities: SNSF and SNF (p.7).
- Sidewall angles stored as 90 minus the printed angle from vertical; `author_estimate`, origin not stated.

Not entered: cavity without the phononic shield (only g0 108 kHz and mechanical linewidth 284 kHz, p.6; no printed mechanical frequency to derive a Q). Simulated g0 versus angle (Fig. 7), thermal-shift fits, EO sideband response (no Vpi or tuning efficiency printed).

Registry gaps:
- Zero-point optomechanical coupling g0/2pi: 128 / 92 kHz (p.5), 127 +/- 9 / 96 +/- 10 kHz (p.6). Proposed `g0_optomech_khz` (resonator): zero-point optomechanical coupling rate / 2pi; mode and method in condition. Same gap noted for fang2017 and jiang2020a.
- Intrinsic mechanical linewidth: 513 / 109 kHz (p.5). Proposed `mech_linewidth_khz`.
- Microwave-to-mechanics external coupling 8.8 +/- 0.56 mHz and efficiency about 1e-8 (p.6); single values, no proposal.

## chakraborty2020

Rows: `mzm_i300` (11 metrics), `mzm_i400` (11 metrics), both modulator.mzm with 7 attributes; `edge_coupler` (fiber_chip_coupler.edge, 1 metric). arXiv v1.

Judgment calls:
- One row per intrinsic width (300 / 400 nm); room temperature and 5 K are conditions on the same row.
- `delta_neff` > 2e-4 (4 rows) is `derived`: the authors calculate it from the fitted phase shift. Plotted means at full bias (2.4-2.7e-4) are in the notes.
- `extinction_db` (6 rows) is read off the dc sweeps at 1548 nm. Entered only for ports with both a maximum and a minimum in the sweep; two values have one extreme at the sweep end (said in notes). Skipped: room-temperature cross port (300 nm) and room-temperature bar port (400 nm).
- Bandwidth > 1.5 GHz is printed for the 300 nm device only; the 400 nm values (1.55 / 1.5 GHz) are figure readings.
- `eo_material` and `eo_effect` are `other`. The paper attributes the shift to DC Kerr plus plasma dispersion, and its simulation (Fig. C.1) gives the larger part to plasma dispersion at 12 V. Alternative: `plasma_dispersion`.
- `vpi_convention` and `electrode_type` not set: no Vpi printed, electrode type not stated.
- Edge coupler platform `soi`: chip made on SOI wafers; the coupler core layer is not stated. Empty is the stricter reading.
- Fab org_suny_polytechnic_institute ("CMOS foundry (at SUNY Polytechnic Institute)", p.2). DARPA DODOS and MITRE are funding, not entered.

Not entered: RC-limited bandwidth about 4 GHz (p.3, RF probe before wire bonding; device not named); Vpi / VpiL (not printed); relative loss change with bias (figure insets, no parameter, in notes); slab thickness (drawn in Fig. 1(a), not labelled).

Registry gaps: intrinsic-region width of a p-i-n modulator, 300 / 400 nm (p.2), proposed `intrinsic_width_nm` (modulator, photodetector); MZI path difference 37.4 um (p.2), `arm_length_increment_um` is allowed for wdm only; `eo_effect` value `dc_kerr`.

## Missing organizations

None.
