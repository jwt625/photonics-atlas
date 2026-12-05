# Batch lit_442 report (distill, 2026-12-04)

Papers: lit:zheng2020a, lit:cao2018, lit:bolotin2008. Output: 6 components, 67 metric rows, 14 attribute rows
(`component_attributes.csv` for the two cao2018 modulator rows). `merge_component_staging.py --dry-run`: 0 errors
(3 duplicate-value warnings, all from other merged batches). Page-1 titles match the source rows for all three papers.
No values from comparison tables, cited work or other papers were entered.

## lit:cao2018 (Optica 5, 1055, 2018) - 2 components / 36 metrics / 14 attributes

Modulators distilled under the modulator family (DevLog-021 scope); no EO-atlas row exists for this paper.

| component | class | metrics |
|---|---|---|
| cmp_lit_cao2018_mzm_mod | modulator.mzm | 20: VpiL 2.02 V cm (1550 nm) and 2.68 V cm (1950 nm) at -4 V; IL 13 dB (1950) / 4 dB (1550), scope unspecified; data rate + eye ER 8 Gb/s 7.6 dB and 20 Gb/s 5.8 dB (1950), 20 Gb/s 10.3 dB and 30 Gb/s 7.1 dB (1550); 4 Vpp; simulated phase-shifter loss < 20 dB/cm (Fig. 5); length 1500 um (derived), width 550 nm, etch 90 nm, Si 220 nm, BOX 2 um, metal-to-Si oxide 0.6 um (derived) |
| cmp_lit_cao2018_ring_mod | modulator.ring | 16: ~11 pm/V at -4 V (1937 nm); VpiL 4.4-6.4 V cm (1-10 V reverse, Eq. 3, measured per the printed-calculation precedent); FSR 16.7 nm; ng 3.669 (simulated); static ER 15 dB at +1.5 V; 1 / 3 Gb/s with eye ER 4.14 / 2.30 dB at 1954 nm; 2.38 pJ/bit (author_estimate); 2 V drive; radius 10 um, width 600 nm, etch 90 nm, Si 220 nm, BOX 2 um |

Fab: `org_astar_ime` on both rows ("fabricated by IME in a multiproject wafer (MPW) run", p.4 and p.5); process_name
as printed with the doping note. No facility statement. The ring's driver chip is TSMC 40 nm (driver attribute only, not
the ring's fab).

Not entered and why:
- Simulated MZM bandwidth "> 75 GHz" (p.4): a calculated device limit, kept in notes; no measured EO bandwidth (detector-limited setup).
- "~1 dB additional loss" at 1950 vs 1550 nm for the 1.5 mm phase shifter (p.6): model estimate of a loss difference, notes only.
- Simulated waveguide mode data (Fig. 2: single-mode cutoff 1700 nm, TE1 ~10 dB/cm extra loss; Fig. 4 index change curves): design curves without a device value of this paper's components; not entered.
- Fig. 9 phase-shift curves and Fig. 12 resonance-shift curves: the printed VpiL / pm/V values cover them.
- 43 pm resonance shift at 4 V (p.7): no parameter for an absolute shift; in notes (11 pm/V row carries the slope).
- MZI arm-length difference 180 um (p.4), PN coverage 64 % (p.5), doping concentrations and n+ / p+ separations (p.3, p.5): no registry parameter for modulators; in core_material / notes.
- Y-splitters and butt-coupled facets: no values printed.
- Test-setup equipment (2 um detectors, TDFA, Thorlabs fiber, tunable laser): not components.

## lit:zheng2020a (ACS AMI 2020; cached text is arXiv v1) - 4 components / 31 metrics

Simulation-only paper (COMSOL electro-thermal and mode analysis), all rows `row_kind design`, platform `soi_rib`, no
fab / facility. Garbled pages 29-30 are main-text references only; every value was read from clean pages and checked on
the page renders (p.6 Fig. 1, p.8 Fig. 2, p.16 Table 1).

| component | class | metrics |
|---|---|---|
| cmp_lit_zheng2020a_pinc_graphene | phase_shifter.phase_change | 14: delta_neff 0.22 (Table 1); neff 2.66 aGST / 2.87 cGST (Fig. 2 labels, no heater); excess loss ~100 dB/cm (Pd contacts), ~1000 dB/cm (graphene at -0.26 eV), ~20 dB/cm (gated graphene); switching energy 192 pJ Set / 66 pJ Reset; dead time 4.47 / 1.09 ns as thermal_time_constant_us; width 500 nm, Si 220 nm, BOX 3 um, length 1 um |
| cmp_lit_zheng2020a_pinc_ito | phase_shifter.phase_change | 8: delta_neff 0.22; 930 / 600 pJ; dead time 58.84 / 24.66 ns; rib geometry |
| cmp_lit_zheng2020a_pinc_pin | phase_shifter.phase_change | 8: delta_neff 0.21; 1187 / 1176 pJ; dead time 108.19 / 56.02 ns; rib geometry |
| cmp_lit_zheng2020a_si_gst_transition | waveguide_platform.transition | 1: mode-mismatch loss ~0.03 dB per side |

Not entered and why (registry gaps marked G):
- G1 PCM film thickness for phase_shifter: GST 20 nm (p.8); `layer2_thickness_nm` / `eo_film_thickness_nm` are not allowed for phase_shifter. Proposed `pcm_thickness_nm` (phase_shifter, switch_fabric, splitter): thickness of the phase-change film.
- G2 switching pulse width and power: Set 8 ns / 24 mW, Reset 0.22 ns / 300 mW (graphene), ITO 65 / 2.4 ns at 14.3 / 250 mW, p-i-n 53 / 20 ns at 22.4 / 58.8 mW (Table 1). Proposed `switching_pulse_width_ns` and `switching_pulse_power_mw` (transition in condition).
- G3 switching rate: ~80 MHz (p.12, 1 / (pulse width + dead time)). Proposed `switching_rate_mhz` for non-volatile actuators (definition in condition).
- G4 total propagation loss per length of a phase shifter: ~0.15 dB/um (0.05 gated), p.9; `prop_loss_db_per_cm` excludes phase_shifter. Proposed: allow `prop_loss_db_per_cm` for phase_shifter (state in condition).
- G5 attenuation contrast per length between two states: ~6.46 dB/um (p.2, p.9, p.16). Proposed `attenuation_contrast_db_per_um` (phase_shifter), states in condition.
- G6 switching energy density 19.2 / 6.6 aJ/nm3 (p.13) and heating efficiency ~3.5 %: no parameter; notes.
- G7 Reset voltage ~15 V (p.16): no switching-voltage parameter for phase_shifter (a modulator switching-voltage gap was already recorded); notes.
- Effective extinction coefficients (4.38e-3 / 4.74e-3 / 1.82e-3) and FOM1 / FOM2 / FOM (Table 1): figures of merit, notes only.
- 0.28 pi/um phase contrast: duplicates delta_neff (2 x 0.22 / 1.55 um); notes only.
- Rib height 120 nm (p.8): printed as the "height of the silicon rib"; not entered as etch_depth_nm because the paper does not say it is the step above the slab.
- Partial crystallization below 1 ns for 10 nm GST (p.12) and the "near fundamental limit 1.2 aJ/nm3" (cited ref. 36): qualitative / cited, not entered.
- Fig. S1-S7 and Fig. 3-5 curves: parameter sweeps without printed device values beyond those entered.

## lit:bolotin2008 (Solid State Commun. 2008; cached text is the arXiv preprint) - 0 components / 0 metrics

Suspended exfoliated-graphene electronic transport (mobility above 200,000 cm2/Vs, Dirac-peak width): no photonic
component, no optical measurement. Nothing entered (out of the atlas's component scope; same handling as earlier
non-photonic papers selected through citation tables). Note: the citing paper lit:zheng2020a cites a different
Bolotin 2008 paper (PRL 101, 096802, temperature-dependent transport) for the graphene sheet resistance, so this cached
paper may be a citation-resolution mismatch in the queue; the cached file itself matches its source row title.

## Missing fab / facility orgs

None. IME is `org_astar_ime`. No facility statements in any paper.

## Judgment calls for the auditor

1. cao2018 etch depth: text says "etched by 90 nm in the slab region" twice (p.3, p.5; Fig. 1 labels that height as the rib step), the Fig. 2 caption says "90 nm slab thickness". Entered etch_depth_nm 90 on both rows under the repeated-reading precedent, slab not entered, conflict in notes. Alternative: leave both empty.
2. cao2018 ring energy 2.38 pJ/bit: basis author_estimate (method and what is counted, ring vs ring plus driver, not stated); could be argued measured.
3. cao2018 MZM IL 13 / 4 dB: scope unspecified (butt-coupling facets not said to be included or excluded).
4. cao2018 ring: one component row for both the dc depletion tests and the hybrid injection / depletion eye tests (operating points as conditions); `vpi_convention` resonance_tuning_derived; electrode_type and drive not set (only "GSG pad configuration" printed). MZM electrode_type `other` (traveling-wave with GSGSG pads; no GSGSG enum value).
5. cao2018 MZM `buffer_oxide_um` 0.6 from the printed 600 nm Si-top-to-metal separation (p.6).
6. cao2018 ring static ER 15 dB: band nir_above_u with wavelength_inferred (Fig. 13 spans 1951-1955 nm; no wavelength printed with the value).
7. zheng2020a class `phase_shifter.phase_change` for a GST cell used for phase and attenuation switching (amplitude-capable PCM cells kept in this class); dead time (1/e cooling time) entered as `thermal_time_constant_us`; heater / contact losses as `excess_prop_loss_db_per_cm`.
8. zheng2020a ITO and p-i-n heater cells kept as separate design rows (the paper's own simulated comparison designs with their own Table 1 values); the Si / hybrid mode-mismatch loss as a separate `waveguide_platform.transition` row rather than an insertion_loss_db on the cell.
9. zheng2020a unit conversions on simulated values (dB/um -> dB/cm, nJ -> pJ, ns -> us) kept basis simulated (arithmetic on simulated values stays simulated), conversion in notes.
10. bolotin2008: 0 rows (non-photonic).
