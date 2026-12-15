# Batch lit_619 report (2026-12-14)

Totals: 3 papers, 13 components, 93 metric rows, 0 modulator rows (no `component_attributes.csv`). Dry run: 0 errors.

| Paper | Components | Metric rows |
|---|---|---|
| lit:wong2010 | 0 | 0 |
| lit:liu2009a | 11 | 75 |
| lit:sanchez2015 | 2 | 18 |

## lit:wong2010 (Proc. IEEE 2010): 0 rows

Review of electronic phase-change memory (cells, selectors, scaling, reliability). It has no photonic component. Optics appears only as the history of rewritable optical discs and as static laser testing of phase-change films (Sec. I-II, Fig. 7, reprinted from ref. [35]).

## lit:liu2009a (JMEMS 2009): 11 components, 75 metrics

- `mems_switch_2x2` switch_fabric.mems: loss budget 2.45-2.82 dB (Table II), simulated 0.43 dB, crosstalk > 37 dB, nonuniformity 0.4 dB, switching time < 0.5 ms, geometry.
- `movable_waveguides` waveguide_platform.other: average loss of waveguides 1-4 (Table I).
- `straight_wg`: 2.88 dB/cm cutback.
- `facet_untapered` 0.83 dB; `taper_facet_11um` 0.07 dB (Table II) and the 0.16 dB upper limit.
- `wg_wg_butt`: 0.19 dB mean, 0.08 dB best, misalignment values (text and Fig. 10).
- `crossing_60deg`, `_30deg`, `_45deg`, `_90deg`: 60 deg from the text (0.10 dB), the others read off Fig. 11; BPM loss and crosstalk from Fig. 3(b) / Fig. 11 at the fabricated angles.
- `bends`: 0.25 dB/rad from the text, six measured points and four BPM points from Fig. 12, all converted to dB per 90 deg.

Not entered:
- Switching voltage: above 36 V measured, 25 V design (p.3, p.5). No parameter; in notes.
- Actuator mechanics (forces, stress, hinge dimensions, comb gap). No parameter.
- Negative bend-loss points at 1700, 2000 and 3000 um; nonphysical by the paper's own statement. In notes.
- Analytical bend curve (Fig. 12), and BPM bend points at 700 um and above 1200 um: radii without a usable measured point.
- BPM crossing points at angles that were not fabricated (7, 10, 20, 40, 50, 70, 80, 85 deg).
- Material absorption 0.3 dB/cm (specified by the supplier) and roughness 40-70 nm (ref. [17]).
- Core / cladding indices 1.51 / 1.49 (supplier material values): in `core_material` / `cladding`.
- "> 2 dB" fiber coupling of a small single-mode core (p.4): general design argument; in notes of the untapered facet.
- "< 0.25 dB" for a tolerance below 1 um (p.8): a projection.

## lit:sanchez2015 (IEEE Photonics Journal 2015): 2 components, 18 metrics

- `amzi_to_switch` switch_fabric.other: P_pi 36 mW, about 18 mW at gamma 0.24, extra loss < 0.5 dB (text) and 0.44 dB (calculated, gamma 0.2), calculated crosstalk about 10 dB, stack.
- `rib_wg` waveguide_platform.straight: group index 3.619 and effective index 2.632, stack.

Not entered:
- FSR 100 GHz and arm length difference 830 um (design, p.5): not allowed for switch_fabric. In notes.
- Power reductions of about 40 % and 32 %: no mW value printed. In notes.
- MMI couplers and grating couplers: no values.
- BER curves and the symmetric-MZI simulations: no parameter / no separate device.
- Power values of other groups' switches in Sec. 1 (refs. [9]-[13]).

## Fab / facility orgs

- liu2009a: fab `org_nanyang_technological_university` on all 11 rows. Basis: "we fabricated the device" (p.9) plus both authors at NTU during the work (p.1 footnote, p.10).
- sanchez2015: fab empty. The fabrication sentence is passive (p.6); authors at "Nanophotonics Technology Center, Universitat Politecnica de Valencia" (p.2; registry `org_nanophotonics_technology_center`).
- No fab or facility org is missing from the registry. "Zen Photonics" (polymer supplier, liu2009a p.2) and "SOITEC" (wafer supplier, sanchez2015 p.6) are in `core_material` only.

## Judgment calls for the auditor

1. liu2009a switch loss 2.45-2.82 dB is `author_estimate`, not `derived`: the assembled switch was never measured optically for loss, and the sum uses design lengths and coupling losses taken with index-matching oil.
2. liu2009a crosstalk > 37 dB was measured on the movable waveguides alone. It is on the switch row with that condition, while the Table I losses are on the movable-waveguide row.
3. liu2009a bend loss: the printed 0.25 dB/rad at 1600-2500 um is higher than Fig. 12 at those radii. Both kept, conflict in notes.
4. liu2009a nonuniformity: printed 0.4 dB fits the budget (0.37 dB); Table I spreads by 0.65 dB.
5. liu2009a fiber coupling: 0.07 dB entered as measured; the step from the 0.16 dB total is not shown.
6. liu2009a misalignment: the printed 1.5 um / 2.5 um are full widths according to the 0.5 dB contour of Fig. 10. The 1 dB and 3 dB half-widths are read from the same figure.
7. liu2009a fab: the first-person sentence is in the conclusion, and one author had moved to FEMTO-ST by publication.
8. sanchez2015 18 mW: the text says "up to 18 mW"; the 50 % was read at a bit error rate of 1e-4, and the Fig. 7(b) end points give about 43 %.
9. sanchez2015 extra loss < 0.5 dB: no loss measurement is shown, so `author_estimate`. The calculated curve exceeds it at gamma 0.24.
10. sanchez2015 `rib_wg` holds only design indices. Drop the row if design indices alone are not wanted.

## Registry gaps

- Switching / actuation voltage of a MEMS switch: liu2009a > 36 V (p.5). Proposed `switching_voltage_v`: drive voltage that completes the stated state change, actuator and state in condition.
- `fsr_ghz` and `arm_length_increment_um` for switch_fabric: sanchez2015 100 GHz and 830 um (p.5).
