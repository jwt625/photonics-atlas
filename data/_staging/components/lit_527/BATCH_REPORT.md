---
batch: lit_527
papers: [lit:lycett2013, lit:namiki2010, lit:lira2009]
verified_on: 2026-12-08
validation: merge_component_staging.py --dry-run, 0 errors (+13 components, +116 metrics, +0 attributes)
---

# lit_527 batch report

All three cached texts match their source rows (page-1 titles checked). No supplement in any of the three PDFs.

## lit:lycett2013 (Photon Design; simulation-only design paper)

12 components (all `row_kind: design`, platform `soi` from the Table 1 calculation stack, fab / facility empty), 95 metric rows.

| component | class | metrics | content |
|---|---|---|---|
| cmp_lit_lycett2013_rowland_std | wdm.eg | 8 | Table 2 standard Rowland: IL mean / std, crosstalk mean / std, 8 ch, 5 nm, order 18, period 7.03 um |
| cmp_lit_lycett2013_chirped | wdm.eg | 8 | Table 2 chirped stage, same set |
| cmp_lit_lycett2013_chirped_blazed | wdm.eg | 8 | Table 2 chirped + blazed stage, same set |
| cmp_lit_lycett2013_pcg_8ch | wdm.eg | 12 | Table 2 full PCG + layout geometry (1.75 um WG, 2.73 um mean pitch, Si 220 nm, SiO2 0.8 um) |
| cmp_lit_lycett2013_pcg_13ch | wdm.eg | 17 | Table 3 PCG, single-mode and multimode output WGs as conditions: IL mean / std, adjacent XT mean / std / worst; 13 ch, 3 nm, 2.5 um WG, 3.5 um pitch, ~500 x 800 um |
| cmp_lit_lycett2013_tspg_13ch | wdm.eg | 18 | Table 3 TSPG, same set + 101 facets |
| cmp_lit_lycett2013_pcg_mmi_flattop | wdm.eg | 2 | Fig. 18 / p.19 MMI-fed flat-top variant: about 2 dB extra loss (simulated) |
| cmp_lit_lycett2013_facet_simple_etch / _metal / _dbr / _corner / _oblique_tir | reflector.other / reflector.bragg (DBR) | 4 each, DBR 6 | Table 5 2D-FDTD reflectivity, TE / TM, alone / with neighbour, normalized to a perfect-metal facet; DBR > 95 % over +/-10 deg (TE, single facet); DBR period 795 nm |

Values not entered and why:
- Table 2 / Table 3 "Peak half-width (nm)" (3.69 ... 2.405 nm): the paper never defines whether this is a full width at half maximum or a half width (Fig. 5 / Fig. 7 suggest a full width at half power, but that is my reading, not a statement). Kept in component notes only. Auditor: check whether `bw_fwhm_nm` (or `bw_3db_nm`) is defensible from Sec. 4.6 / Fig. 16.
- Rowland circle radius (175 um Sec. 3.1, 466 um PCG Sec. 3.2) and grating length (300 um, 622 um): no fitting parameter (`radius_um` is ring / disk radius, `fpr_length_um` is not the Rowland radius, `length_um` would read as device length). In notes.
- Waveguide / array angles (48.75 / 40.5 deg; 45.5 / 48 deg), TSPG foci (21 / 51 um), stigmatic wavelengths, Table 4 facet h / w / h' / w' and 49 % DBR duty cycle (etched fraction): notes only.
- Sec. 4 parametric studies with no specific device: Fig. 8 slab dispersion, m_max 31 vs 23 (p.10), w_min 496 / 282 um (Fig. 15), Fig. 16 length scans, Fig. 17 MMI scan (the 0.63 / -2 dB point is in the flat-top row notes), shadowing fit alpha 0.948 / beta 1.43 (p.20), TIR vs Al example (-0.94 dB, 13 / 62 deg blaze, p.21), Fig. 14 inter-waveguide coupling spectrum (no printed values).
- Conclusion "average insertion loss of 1.9 dB" and "crosstalk as low as 55 dB": restatements of Table 3 (already entered).

Judgment calls:
1. Table 2 / 3 parenthesised numbers entered as `statistic: std` and the main number as `mean` (n 8 / 13): Table 2 has no legend; the text discusses the standard deviation of transmission (p.7) and crosstalk (p.10), and the conclusion calls the Table 3 1.9 dB value the average insertion loss.
2. Table 2 crosstalk type not stated -> `crosstalk_db`; Table 3 crosstalk -> `crosstalk_adjacent_db` (p.10: "crosstalk between neighboring waveguides ... on average"); worst case also adjacent because the conclusion quotes the 55 dB worst-case value as crosstalk between neighbouring channels; qualifier `ge`.
3. Single-mode vs multimode output waveguides entered as conditions of one grating row (the paper treats them as two operation modes of the same grating), not as sibling rows.
4. The four Sec. 3.1 optimization stages are four design rows (each a distinct simulated grating with its own Table 2 results); full layout geometry only on the PCG row, the other three cross-noted.
5. The FDTD facet types entered as five `reflector` design rows (DBR -> `reflector.bragg`, others `reflector.other`), platform `soi` (2D effective-index model of the Table 1 SOI slab). Reflectivity is normalized to an isolated perfect-metal facet (noted on every row).
6. Table 5 vs text conflicts (single facet TE: metal 99.7 vs 99.8 %, DBR 98.4 vs 99.4 %, TIR 95.0 vs 97.3 %; TM TIR 94.4 vs 95 %): Table 5 entered, text values in notes.
7. TSPG facet layout follows the method of the paper's refs. [9], [15], but the design and its Table 3 results are the authors' own simulation -> kept.
8. Flat-top MMI variant: `excess_loss_db` about 2 dB, `per_component`, wavelength 1550 nm inferred (central wavelength of the Sec. 3.1 design it is built on).
9. Channel spacing 5 nm `author_estimate` (design channel plan, li2021a convention); 3 nm `derived` (printed 0.003 um).

Missing orgs: none (no fabrication; Photon Design is the authors' affiliation only).

## lit:namiki2010 (AIST / NHK, invited network paper)

0 components, 0 metrics.

Reason: system and network study (DOPN power / scaling model, Erlang analysis, OTDM-NIC concept, UHDTV transmission demo). Every device number is cited or a target: MEMS switch 22 W / 80 x 80 (ref. [7], p.2), Si photonics 20 mW per port (ref. [12], p.3-4), QD-SOA about 1.5 W (ref. [22], p.10), MLLD RF driver about 12 W and TE cooler about 10 W (targets / estimates for a future NIC, no device row), Fig. 17 BER results "after [20]" (reproduced from earlier work), 86 / 43 Gb/s demo is a system-level link result. No integrated component with a result of its own.

## lit:lira2009 (Cornell)

1 component, 21 metric rows: cmp_lit_lira2009_hitless_switch, `switch_fabric.other`, `soi_rib`, fab `org_cornell_university` ("we fabricate", p.5; all authors at Cornell), facility `org_cornell_nanoscale_facility` ("performed in part at", p.10).

Metrics: ON/OFF ratio drop 9.8 dB / through 16.6 dB (1.46 V bias + 4.0 Vpp), insertion loss A 0.5 / B 2.0 / C 0.4 dB (scope unspecified), OFF-ON 7 ns / ON-OFF 3 ns 1/e time constants (`rise_time_us` / `fall_time_us`, derived), ON power 17.4 mW (`author_estimate`, assumed 0.7 V junction potential), simulated 10 ps peak group delay, n_inputs 1 / n_outputs 2, gaps 304 / 350 / 300 nm, 450 nm width, 250 nm Si, 210 nm etch, 40 nm slab, 3 um BOX, 1 um cladding, 800 um2 footprint.

Values not entered and why:
- 60 GHz "bandwidth": the synthesis target (flat region where the through-port transmission stays below the 17.5 dB ripple, Eq. (7), p.4-5), quoted as the device bandwidth in the abstract / conclusion; not a 3-dB width -> no parameter; component notes.
- FSR (half-FSR detuning printed 4.5 nm, p.9), cavity length 2 pi x 10 um and 8 um bend radius (Fig. 3 caption), 2.8 nm resonance shift, index change 0.009, carrier density 3.6e18 cm-3, contact resistance 437 ohm, 7 mA damage current, 80 ns / > 1 us hold time, 10 Gb/s eye and 1 Gb/s switching: no `switch_fabric` parameter -> notes (see registry gaps).
- DC-fit 0.8 nm at 2.0 mA (p.7): model intermediate, notes only via the time-constant row.
- 79 % / 98 % of the theoretical ON/OFF ratio, 62 % of maximum detuning (p.9): ratios to a model, not entered.
- Coupling coefficients t0 / t1 / t2 and coupler straight lengths 3797 / 673 / 3797 nm: design synthesis, notes.

Judgment calls:
1. Class `switch_fabric.other` (single switch element classed by function, as the merged PIN-driven MZ switches campenhout2009 and dupuis2015) rather than `modulator.other` (whose description lists "EO switch"). No modulator row and no attributes written. Auditor / coordinator: confirm.
2. ON/OFF ratios and insertion losses at 1550.8 nm `wavelength_inferred` (the sentences give no wavelength; 1550.8 nm is the single-wavelength time-domain measurement of Fig. 6(a) and the passband centre marked in Fig. 5; Fig. 6(a) levels match about 10 dB drop / about 16 dB through). Point C: C band inferred (detuned wavelength not printed).
3. Insertion losses `measured`, scope `unspecified`: printed "for the device fabricated, we obtained" (p.9); Fig. 9 is a model illustration (delta n 0.005), its levels do not match the printed values; the measured spectra (Fig. 3(c), Fig. 5) are normalized with no stated reference. Fig. 5(b) through-port dip of about 2 dB is consistent with point B.
4. Time constants: model fit with the stated assumption that thermal effects are negligible -> `derived`; condition says 1/e amplitude-decay constant, not 10-90 %.
5. `bias_v` 1.46 entered positive (forward drive as printed "1.46 V bias"; 4.0 Vpp switching signal in condition).
6. Geometry `design_target` (cross-section printed in the SEM caption but not stated as measured).

Missing orgs: none.

## Registry gaps (proposed)

| value | locator | proposed parameter / definition |
|---|---|---|
| lira2009 FSR about 9 nm (printed half-FSR 4.5 nm) | p.9 Sec. 4 | allow `fsr_nm` for `switch_fabric` (resonant switch elements) |
| lira2009 cavity bend radius 8 um | p.6 Fig. 3 | allow `radius_um` for `switch_fabric` |
| lira2009 2.8 nm resonance shift at 6.3 mA | p.7, p.9 | allow `tuning_range_nm` (or a `resonance_shift_nm`) for `switch_fabric` |
| lira2009 contact resistance 437 ohm | p.7 Sec. 3 | allow `series_resistance_ohm` for `switch_fabric` / `phase_shifter` (PIN drive) |
| lira2009 ON hold time >= 80 ns, > 1 us at 4 dB lower ER | p.8 | `hold_time_ns`: longest switch-ON duration sustained at the stated extinction (switch_fabric) |
| lira2009 60 GHz ripple-defined passband | p.1, p.5, p.10 | `bw_ripple_ghz`: passband width at a stated ripple / suppression level (level in condition; wdm, switch_fabric) |
| lycett2013 Rowland radius 175 / 466 um | p.6, p.8 | `rowland_radius_um` (wdm.eg): Rowland circle radius |
| lycett2013 grating length 300 / 622 um | p.6, p.8 | `grating_length_um` (wdm.eg): length of the echelle grating along the grating line |
| lycett2013 peak half-width (Tables 2, 3) | p.8, p.10 | none if the auditor reads it as FWHM (`bw_fwhm_nm`); otherwise keep in notes |
