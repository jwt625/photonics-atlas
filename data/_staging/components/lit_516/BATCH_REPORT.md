# Batch lit_516 report (distill, 2026-12-08)

Papers: lit:li2014d, lit:dong2010e. Totals: 6 components, 57 metric rows, 7 modulator attributes
(`component_attributes.csv`, as in earlier lit batches with modulator rows). Dry run
`merge_component_staging.py data/_staging/components/lit_516 --dry-run`: 0 errors, no warnings on this batch.

## lit:li2014d (4 components / 34 metrics)

Cached file is the arXiv preprint 1307.5937 "3-D Integrated Flexible Glass Photonics" (39 p, main text + SI) of the
listed Nature Photonics 2014 paper "Integrated flexible chalcogenide glass photonic devices"; same authors and work,
kept; every component note says so. Text layer clean (equations garbled only; values checked on the page renders).

| component | class | metrics |
|---|---|---|
| cmp_lit_li2014d_flex_microdisk | resonator.disk | q_intrinsic mean 2.7e5 / std 0.7e5 / best 4.6e5 (author_estimate); q_loaded ~1.6e5 (0 cycles) and ~1.75e5 (100 cycles at 0.5 mm radius) from Fig. 1(f) |
| cmp_lit_li2014d_flex_wg | waveguide_platform.straight | prop loss 3.3 dB/cm at 1550 nm (paper-clip cutback, measured) |
| cmp_lit_li2014d_interlayer_coupler | waveguide_platform.transition | 1.1 dB per coupler (mean over 50 nm), 2.0 dB two couplers (device_total), 0.5 dB FDTD; widths, tips, taper length, thicknesses, gap |
| cmp_lit_li2014d_vertical_adddrop_disk | resonator.disk | drop loss 1.2 dB, Q_L 2.5e4, through ER 13.0 dB (derived), Q_i 1.9e5, alpha 2.0 dB/cm, K1 / K2 4.1 / 2.4 %, FSR 757 GHz, n_g 2.10, resonance 1566.228 nm, R 30 um, W 0.8 um, H 0.4 um |

Not entered and why:
- Microdisk radius: only the Fig. 1(d) inset example is 30 um; radii of the >100 tested devices not stated (notes).
- n_samples of the Q population: text says "over 100"; the Fig. 1(e) histogram bars sum to about 103 (reading), left empty.
- Fig. 1(f) extinction ratio bars (about 11-13): axis has no unit; notes only. Fig. 1(f) intermediate cycles (10/20/50) not entered.
- Vertical add-drop gap: text 550 nm SU-8 separation (p.13) vs Supp. Table S5 G = 0.9 um (reference planes unstated): source conflict, not entered. Table S5 R1 30.8 / R2 29.4 um (bus radii, reference edge unstated) and Table S6 L 188.5 um, Qload 2.2e4 (model value vs measured 2.5e4 in text): notes.
- Woodpile photonic crystal (W 1.5, P 3, H 0.36, G 0.8 um; Table S5): geometry plus a qualitative 532 nm diffraction check only, no performance metric: not a row.
- SU-8 planarization DOP (>98 %, Table S1), Young's moduli, strain-optic coupling (Fig. 3, no printed slope): process / mechanics, no component parameter.
- Table S1 BCB / PBCB / PI / PMMA values: cited literature.

Fab / facility: fab `org_university_of_delaware` (author contributions: L.L. and H.L. did device fabrication, p.19;
Methods: fabrication carried out at the UD Nanofabrication Facility, p.16), facility
`org_university_of_delaware_nanofabrication_facility`. Staff-type thanks for assistance with fabrication (three named
people, p.19) not entered. No missing orgs.

## lit:dong2010e (2 components / 23 metrics, 7 attributes)

| component | class | metrics |
|---|---|---|
| cmp_lit_dong2010e_mrm_r5 | modulator.ring | geometry (R 5 um, W 500 nm, H 250 nm, slab 50 nm, gap 150 nm, BOX 3 um, clad 1.2 um); Q_L ~9000; loss ~45 dB/cm (author_estimate); 16.5 pm/V; static ER >10 dB (heating range) and >6 dB (3 V swing); eye ER ~6 dB (1550.70 nm) and 6.17 dB (Fig. 4(b) readout, heated); 12.5 Gb/s x2; Vpp 1.5 V probe (measured) / 3 V ring (author_estimate); C ~17 fF; 0.04 pJ/bit (derived); FSR ~19.5 nm |
| cmp_lit_dong2010e_ti_heater | phase_shifter.thermo_optic | 416.7 pm/mW (derived from 2.4 mW/nm); ~46 mW per FSR (derived); 18 mW for 1550.7 -> 1558.0 nm; heater 1 um x 100 nm; oxide 1.2 um |

Not entered and why: projections (20 Gb/s, ~650 fJ/bit with 12 mW tuning, 12 mW for 5 nm, <500 fJ/bit); theoretical
0.078 nm/C and the ~93 C temperature rise (calculations); heater current density ~3.5 MA/cm2 (estimate); Ti
resistivity coefficient ~0.4 %/K (no parameter); ~0.55 mW/nm and 19 GHz (cited work); doping concentrations (design,
in core_material).

Fab: `org_kotura` (acknowledgment thanks five Kotura staff for fabricating the device, p.6; first-person "We fabricated",
p.2; authors split Kotura / Sun Labs Oracle), borderline as in the merged dong2010 rows. No process name. No missing orgs.

## Judgment calls (auditor please check)

1. li2014d vertical add-drop filter classed `resonator.disk` (single filter demo, not a WDM path); `wdm.mrr` is the alternative.
2. li2014d "insertion loss of 1.2 dB ... at both through and drop port" entered as `drop_loss_db` (drop peak at resonance); Fig. 5(c) drop peak ~0.75 and Table S6 Idrmax/Iin = 0.767 (1.15 dB) support it.
3. li2014d through ER 13.0 dB `derived` from Table S6 powers (Iin 87.7 / Ithmin 4.4 nW); I0 = 3.2 nW meaning unstated, unused.
4. li2014d FSR 757 GHz and n_g 2.10 `author_estimate` (Table S6 calculation parameters, origin not stated); Q_i 1.9e5, alpha and K1/K2 `derived` (scattering-matrix fit of both ports, coupling regime fixed by the data; coupling loss neglected).
5. li2014d population Q_i rows `author_estimate` (extraction model / regime not stated); "+/- 0.7e5" entered as `std`.
6. li2014d coupler: 1.1 / 2.0 dB with `statistic mean` over 1525-1575 nm (band edges read from the Fig. 4(d) axis; text says "50 nm band"); method unspecified; `lower_tip_width_nm` 600 from Fig. 4(c) curve start (extracted_from_figure); `layer2_thickness_nm` 400 from the p.13 sentence covering both layers.
7. li2014d Fig. 1(f) loaded-Q reads (3-D bars, +/- 0.1e5) on the population row with `cl_band` inferred from the Methods.
8. dong2010e Fig. 4(b) ER 6.17 dB taken from the oscilloscope readout in the screenshot (low resolution); Fig. 4(a) readout ~5.9 dB only in notes, text value ~6 dB entered.
9. dong2010e drive swing: two rows, 1.5 V at the probe (measured setting) and 3 V on the ring (author_estimate, "expected").
10. dong2010e energy 40 fJ/bit `derived` (authors' C V^2 arithmetic with formula from their earlier paper, inputs own); integration attribute `monolithic` (own process, not a foundry library).

## Registry gaps

- `series_resistance_ohm` not allowed for `modulator`: dong2010e ~100 ohm measured (p.5 Sec. 4). Proposed: widen
  `series_resistance_ohm` to modulator ("device series resistance of the junction / electrode path; method in notes").
- No other gap with a concrete skipped value.
