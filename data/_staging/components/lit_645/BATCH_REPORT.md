# lit_645 batch report

Distilled 2026-12-16. Papers: lit:chrostowski2019, lit:campbell2021, lit:ribeiro2020. Totals: 12 components, 92 metrics, 0 attributes (no modulator rows).
Validation: `merge_component_staging.py data/_staging/components/lit_645 --dry-run`: 0 errors.
Page-1 titles checked: all three cached texts are the listed papers. No rows for them existed in `data/components/`.

## lit:chrostowski2019 (JSTQE 2019, invited): 10 components, 81 metrics

- `rib_wg_std` (7), `rib_wg_sls` (7): cut-back loss of rib spirals without / with single-line smoothing, Fig. 6 (2.82 / 2.48 dB/cm at 1550 nm).
- `strip_edge_coupler` (11), `swg_edge_coupler` (11): Fig. 9, SMF-28 traces and about 1 dB with a 2.5 um spot fiber.
- `cdc_cwdm_demux4` (12): Fig. 11, measured traces.
- `adiabatic_splitter_1x2` (7): 0.03 dB TE, 0.02 dB TM, p.11.
- `mrr5_filter_r2p5` (5): 37.15 nm FSR, 35 GHz, p.17.
- `photoconductive_heater_pd` (13): Fig. 24. `irph_ring_r15` (5), `ring_switch_2x2` (3): Figs. 26-27.
- Not entered, restated from cited papers:
  - Full-etch grating coupler 4.1 dB / 30.6 nm [34], already in as wang2014c.
  - Adiabatic 2x2 couplers [45], [50], [51]; Bragg filters 0.4-20 nm [39], [40].
  - Ring sensors 38 / 238 / 490 / 580 nm/RIU, Figs. 13-15 [6], [8], [9], [56], [57].
  - Waveguide losses of Appendix A: 4.2 -> 3.3 and 12.6 -> 9.3 dB/cm [13], further 0.5 / 1.5 dB/cm [27]. 5x photoconductive gain [81].
- Not entered, no performance value: universal grating coupler for the 90 nm slab (design inputs only), TiW heater (4 um x 200 nm, about 150 mW estimated output), thermally isolated MZI switch, 5 um radius ring filter, neural-network chip (Fig. 19, [67]).
- Not entered, undefined or not normalized: corrugation widths 24 / 48 nm (one or both sidewalls not stated; in notes), demultiplexer insertion loss ("negligible", normalization not stated), simulated demultiplexer curves.
- No PDK performance table in the paper. Tables II-IV are design rules; Table I compares lithography services.

## lit:campbell2021 (JSTQE 2022, invited review): 0 components, 0 metrics

- Every device value but one set carries a reference (Figs. 4-7, 11, 13, 14, 16, 17 and their text), the author's own group included.
- The exception is the 50 um AlInAsSb SACM APD of Figs. 9-10 (p.4-5): no reference printed. Left out because the review introduces the later 2020 device [46] as an extension of it, so it is older work, and nothing presents it as new.
- Values if the coordinator prefers to keep it (`photodetector.apd`, platform `other`, fab empty):
  - dark current density 6e-3 A/cm2 at 95 % of breakdown (6 mA/cm2, about -57.5 V from the Fig. 10 sweep end near -60.5 V)
  - maximum gain 90 (the Fig. 10 curve tops out near 50-60), 300 K
  - absorber and multiplication layers 1000 nm each (Fig. 9 labels)

## lit:ribeiro2020 (JSTQE 2020): 2 components, 11 metrics

- `diode_heater_ps` (7): 20.9 mW per pi, 80 us, about 640 ohm, about 1.33 pi at 33.3 % duty.
- `switch_tree_1x16` (4): per-stage power swing 7.1-14.8 dB at output 1, Fig. 7.
- Not entered: general heater ranges (25 to 3 mW [11], [12]; 10-500 us), expected 15-17 mW (in notes), peak power 77 mW / 120 mW and current 11 mA (no parameter), diode reverse breakdown above 9 V, scaling estimates (N = 10-15, 1000 phase shifters on about 100 pads).

## Judgment calls

1. campbell2021 SACM APD left out although no reference is printed (see above). Recommendation: keep out.
2. chrostowski2019 Fig. 9 caption swaps the two edge couplers against the text, drawings and micrographs. Text followed.
3. Edge-coupler losses scoped `per_coupler`: the paper prints "per fiber-to-chip coupling" but not how one coupler was isolated.
4. Waveguides with and without line smoothing are two rows (separately made chips, same geometry).
5. 1x2 splitter kept: design from ref. [62], loss values printed without a reference. Entered as excess loss.
6. FSR 37.15 nm entered as printed; its arrow in Fig. 23(c) spans about 35.1 nm.
7. Fab of the 2.5 um ring filter: Applied Nanotools, because the heater process described is its NanoSOI service; the paper states this for the 5 um filter and calls the 2.5 um one similar.
8. Active-process rows: fab Applied Nanotools + McMaster University (implantation and annealing, p.4-5), facility Centre for Emerging Device Technologies.
9. Demultiplexer and 1x2 splitter: fab empty, two e-beam services are described and neither is named for these parts.
10. "Dark current" of the photoconductor is the resistive heater current (18.9 mA at 2.8 V); entered because the paper calls it so.
11. ribeiro2020 1.33 pi: the printed powers give 1.23 pi; entered as printed, `author_estimate`.
12. ribeiro2020 tree: the swing is a sweep contrast at the output fiber, not a full-fringe extinction. It is the only performance value on that row; delete the row if this is too weak.

## Missing orgs

- Facility, not entered on any row: "UBC Stuart Blusson Quantum Matter Institute Nanofabrication Facility" (p.22, staff thanked for the tool installation; p.3 places the Applied Nanotools e-beam tool at The University of British Columbia). Not in the registry.

## Registry gaps

- `tip_width_nm` is not allowed for `splitter`: 60 nm nanotaper tips entered as `width_nm` (chrostowski2019 p.11).
- Temperature coefficient of APD breakdown voltage (about 3 mV/K, campbell2021 p.4, cited): no parameter.
