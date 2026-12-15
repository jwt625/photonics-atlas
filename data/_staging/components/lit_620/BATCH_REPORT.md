# lit_620 batch report

Distilled 2026-12-14. Papers: lit:bandyopadhyay2021, lit:wang2020f, lit:palmer2013, lit:jayatilleka2019. Totals: 14 components, 122 metrics, 0 attributes (no modulator rows).
Validation: `merge_component_staging.py data/_staging/components/lit_620 --dry-run`: +14 / +122, 0 errors. Page-1 titles match the source rows. None of the four papers had rows in the merged tables.

## lit:bandyopadhyay2021: 0 components, 0 metrics

- arXiv v1 (2021-03-08) of the Optica paper, supplement included. Theory and numerical simulation of error correction in MZI meshes; nothing fabricated or measured.
- Not entered: matrix errors and MNIST accuracies (system metrics); splitter variation 1.2 % / 2 % (cited, ref. [19]); -85 ps/nm over 50 GHz of the 15-ring dispersion compensator (p.6: training target of an idealized, lossless model, no platform or component design); directional-coupler design of Fig. S7 (cited, ref. [26] of the supplement); 200 um phase-shifter example, 1 A/W and 36 dB-ohm (assumed inputs).

## lit:wang2020f: 3 components, 34 metrics (all `design`, `waveguide_platform.bend`)

- `bend_xcut_sio2`, `bend_xcut_air`, `bend_zcut_sio2`: 90-degree bends in 600 nm half-etched TFLN, 3D FDTD. Stated bounds (> 5 % at 1310 nm; < 0.9 % and > 97.8 % at 1550 nm, air, R > 90 um; < 0.03 % Z-cut) converted to dB, basis kept `simulated`; curve reads of Fig. 6(b)-(e) at R = 50 and 100 um from the PDF vector paths.
- Not entered: effective-index differences (-0.0145 to 0.062 at 1.31 um, 0.013 to 0.084 at 1.55 um, p.5-6), hybridization angles 26 / 40.5 degrees, 1.44 um hybridization-free limit, about 330 nm/RIU cladding shift (no parameter, see gaps); absolute effective indices of Fig. 1(d) (plot only); Z-cut with air cladding and Z-cut at 1550 nm (no printed value, curves overlap).
- Fab / facility: none (simulation).

## lit:palmer2013: 5 components, 57 metrics (`mode_converter.converter`)

- `strip_slot_16um` (samples 1-5), `strip_slot_7p5um`, `strip_slot_4p5um` (samples 4-5): Tables 1 and 2, printed regression slopes of Fig. 8(b), simulated values. One loss row per sample, +/- 68 % interval in notes.
- `strip_slot_noload_12um` / `_8um`: `design` rows, Fig. 6(a) reads at 120 and 200 nm slot (raster figure, +/- 0.003 dB).
- Fab org_amo (p.8 Sec. 4); facility org_karlsruhe_nano_micro_facility (p.10 acknowledgment).
- Not entered: 0.13 dB / 9 um and 0.8 dB / 5 um converters, 2 dB/cm strip and 7-20 dB/cm slot losses (cited); Fig. 5 single-section sweeps and the "up to 0.3 dB" advantage over linear tapers (partial structures); grating couplers (cited design, no loss printed); measured Fig. 8(c) curve beyond the printed values.

## lit:jayatilleka2019: 6 components, 31 metrics

- Published-layout PDF from arXiv (v2); Supplement 1 is not in the cache, so its values (CROW couplings, dark current, loss extraction) are missing.
- `photoconductive_pd` photodetector.other, `photoconductive_heater` phase_shifter.thermo_optic, `ring_r8` resonator.ring, `crossing` crossing.other, `ring_switch_16x16` switch_fabric.other, `crow14` resonator.coupled_rings.
- Fab org_cmc_microsystems (p.7: access to fabrication and design tools). The AMF process is only cited (ref. [35]), so org_amf is not entered; `process_name` says so.
- Not entered: 43 dB dynamic range (p.2) and 0.28 us detector response time (p.3), no detector parameter (both in notes); 1.9 dB/cm scattering loss (loss-estimate term, in notes); per-ring photocurrents and heater powers of Fig. 6(a)-(b); four-ring CROW over 65 C (earlier work, ref. [20]); 8 x 8 MZI switch area (ref. [32]).

## Judgment calls for the auditor

1. wang2020f: one row per layer stack with the radius as condition (radius sweep of one structure), not one row per radius.
2. wang2020f `bend_loss_db_per_90` counts power converted to quasi-TM as loss (TE-to-TE transmission).
3. palmer2013: ePIXfab acknowledged for "technological support"; kept in notes only because the paper places the fabrication at AMO.
4. palmer2013: end widths entered only on the 16 um row; Fig. 2 prints them with that taper set.
5. jayatilleka2019: quantum efficiency 64 and "up to 200" entered as 6400 % and 20000 %, `author_estimate` (they rest on the estimated absorbed power); 1.26 A/W is a Fig. 2(a) read over the printed 10 uW.
6. jayatilleka2019: single-ring 0.3 dB and crossing 0.4 dB are `derived` (solved by the authors from their own route spectra; details in the missing supplement).
7. jayatilleka2019: switch route losses (7.9 / 14.0 / 21.5 dB, Fig. 6(c)) and the CROW 7.15 dB have scope `unspecified`: coupler normalization is not stated.
8. jayatilleka2019: thermo-optic 0.9 us entered as a time constant (figure legend: exponential fit, tau = 900 ns), although the caption says rise time.

## Registry gaps

- Reflection of a mode converter: palmer2013 < -60 dB simulated, 1260-1675 nm (p.6). Proposal: allow `back_reflection_db` for `mode_converter`.
- Modal birefringence of a waveguide: wang2020f n_TE - n_TM (p.5-6). Proposal: `modal_birefringence` (1, waveguide_platform): effective-index difference between two stated modes, sign and propagation angle in condition.
- Detector dynamic range: jayatilleka2019 43 dB, -35 to 8 dBm (p.2). Proposal: `input_dynamic_range_db` (dB, photodetector): input-power span with the limits and noise criterion in condition.
- Detector response time: jayatilleka2019 0.28 us (p.3). Proposal: allow `rise_time_us` / `thermal_time_constant_us`-type entry for `photodetector`, definition in condition.

Missing orgs: none.
