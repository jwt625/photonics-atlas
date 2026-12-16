# Batch lit_634 report (2026-12-15)

Papers: kuo2006a, yagi2017, keeler2003, fu2022, sakai2005. Totals: 14 components, 97 metrics, 22 attributes.
Dry run of `merge_component_staging.py`: 0 errors. Page-1 titles match the source rows; no garbled text layers.

| paper | components | metrics | attributes |
|---|---|---|---|
| kuo2006a | 0 | 0 | 0 |
| yagi2017 | 8 | 33 | 15 |
| keeler2003 | 2 | 5 | 7 |
| fu2022 | 2 | 46 | 0 |
| sakai2005 | 2 | 13 | 0 |

## lit:kuo2006a - 0 rows
- Material electroabsorption study: photocurrent spectra of surface-illuminated p-i-n mesas (200-1400 um), converted to
  an effective absorption coefficient. No insertion loss, extinction ratio, Vpi, bandwidth, drive or data result, so the
  "material-only results: nothing entered" modulator rule applies.
- Values left out: 6320 /cm peak absorption (10 nm wells, p.4); 9240 /cm at 0 V and 90 C, maximum change 2703 /cm at
  1538 nm (0 to 1.5 V), absorption-coefficient contrast 3.6 at 1564 nm (0 to 2 V), 20 nm width with contrast above 3,
  edge shift about 1500 to 1560 nm for 0-2 V (p.4-5, Fig. 6(a)); 0.83 nm/C exciton shift (p.4). The contrast is a ratio
  of absorption coefficients, not an extinction ratio.
- The 10 nm sample (Fig. 4) is credited to the authors' earlier paper, ref. [18].

## lit:yagi2017 - 8 components / 33 metrics / 15 attributes (invited review of the group's devices)
- Rule used: values whose figure or sentence carries a citation to an earlier paper of the authors are out; uncredited
  values are kept (D259 / D408 / D1161 pattern).
- Out, credited: 0.155 A/W average and > 0.130 A/W (Fig. 15, ref. [32]); first receiver module with 128 / 224 Gb/s
  constellations (Figs. 18, 20, ref. [32]); 224 Gb/s 16QAM modulator module, 2.5 Vpp, 3.2 W (Fig. 9, ref. [33]);
  5.0 pF MIM capacitors (refs. [22], [37]).
- Out, same value printed in lit:yagi2014 (batch lit_636): 0.68 A/W discrete photodiode; MMI excess loss < 1.0 dB; SSC
  coupling > 90 % at 1.8 um MFD.
- Out, other: > 0.070 A/W of the first receiver module (p.8, module credited to ref. [32]; the 64 GBd module value is
  entered); 0.4 dB hybrid propagation loss and 1.5 dB fiber coupling (terms of the credited responsivity); skew < 0.5 ps
  (theory, no parameter).

## lit:keeler2003 - 2 components / 5 metrics / 7 attributes
- One GaAs MQW diode, two classes (modulator.free_space and photodetector.vertical), cross-noted.
- Out: mode-locked lasers (setup), receiver sensitivity gain 3.3 dB (link / receiver circuit), 550 ps circuit latency,
  40 fF / 5 dB simulation (receiver circuit), drive_vpp_v (3.3 V is in the contrast condition; not restated for the
  data test).

## lit:fu2022 - 2 components / 46 metrics
- Out: Fig. 1 bandwidths, 50 GHz and 88 GHz (credited to refs. [10], [11], [14]); > 100 GHz at 4 K (expectation);
  RF mismatch loss (estimate of the drive path).

## lit:sakai2005 - 2 components / 13 metrics
- Out: Fig. 6(b) calculated Q (ref. [19]); air filling factor 0.13 (calculation input; conflicts with the stated hole
  diameter, in notes). Threshold current and output power are not stated.

## Judgment calls for the auditor
1. kuo2006a 0 rows, although the paper is titled "for optical modulators".
2. yagi2017 laser, DP-IQ chip, CL-TWE modulator and 64 GBd photodiode values kept because nothing credits them to earlier
   papers; refs. [11], [25], [31] (not cached) probably hold some of them.
3. yagi2017 Vpi 1.0 V: the Fig. 8 arrow spans two transmission maxima (-0.5 to +0.5 V on the differential-voltage axis).
   Printed value kept, ambiguity in notes. VpiL 0.3 and < 1.0 V cm are distiller arithmetic (`derived`).
4. yagi2017 on-chip loss < 7.0 dB `author_estimate` (subtracts 2.5 dB/facet of unstated origin); the 2.5 dB/facet is
   its own `author_estimate` facet row.
5. yagi2017 hybrid imbalance taken from photodiode responsivities (runge2012 pattern); the +/-0.5 dB C-band bound is also
   printed in yagi2014 for the previous chip.
6. yagi2017 receiver bandwidth > 40 GHz: two Fig. 22 traces reach -3 dB near 37-40 GHz. Printed value kept.
7. keeler2003 and lit:nelson2003 (companion paper, same issue) very likely use the same diode array (2:1 at 850 nm,
   3.3 V, 0.5 um CMOS). Only the 2:1 contrast overlaps; if nelson2003 carries it with its Fig. 4 spectrum, the
   coordinator may drop cmp_lit_keeler2003_mod_mqw-m1. `eo_effect` qcse is not named in keeler2003.
8. fu2022 fiber-packaged laser kept as a second row (aperture not stated, dV/dI differs from the 6.4 um device).
   Table I optical power has `ref_plane` unspecified.
9. sakai2005 band-edge Q on a `resonator.photonic_crystal` row (Q is not allowed on lasers); text says 0.9 Ith, the
   Fig. 6 caption "well below threshold".

## Fab / facility orgs
- No missing registry orgs. Fab and facility empty on all 14 rows (passive process text or growth credited to persons).
  keeler2003 p.7 names National Semiconductor for the CMOS chips only (not entered: not the maker of the diodes).

## Registry gaps (value + locator + proposal)
- Common-mode rejection ratio of a 90-degree hybrid / receiver: > 30 dB, C band, yagi2017 p.8 Fig. 19 (`cmrr_db`,
  splitter / photodetector; rejected before as system-level).
- TDECQ / OMA of directly modulated lasers: 3.35 dB and 1.78 dB (with equalizer) at 51.56 Gb/s PAM-4, fu2022 p.5
  (allow `tdecq_db` for laser).
- Usable optical bandwidth of a modulator: about 5 nm at 850 nm, keeler2003 p.2 (`optical_bw_nm`, modulator, criterion in
  condition).
- Wavelength dependence of a hybrid's excess loss: < 0.6 dB over the C band, yagi2017 p.7 (allow `wdl_db` for splitter).
- Absorption-coefficient contrast / change of an electroabsorption film: kuo2006a p.5 (material quantity; no change
  proposed).
