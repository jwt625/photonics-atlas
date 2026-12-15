# lit_625 batch report

Distilled 2026-12-14. Papers: lit:lee2022a, lit:wang2010. Totals: 4 components, 27 metrics, 0 attributes (no modulator rows). All rows are `design` (both papers are simulation only).
Validation: `merge_component_staging.py data/_staging/components/lit_625 --dry-run`: 0 errors.
Page-1 titles checked: both cached texts are the listed papers. No existing rows for either paper in `data/components/`.

## lit:lee2022a (JLT 2023, invited; link and thermal modelling): 1 component, 3 metrics

- `ring_heater_thermal` phase_shifter.thermo_optic (3): simulated thermal time constant near 10 us, heater 1 um above the ring, 2 um buried oxide.
- Not entered, because they are assumed inputs of the link model and not results:
  - TX ring Q 7000, RX ring Q 5000, 8 GHz peak-to-peak shift (p.6).
  - Modulation efficiency 22 pm/V with 60 dB/cm ring loss, and 50 pm/V with 80 dB/cm (p.8).
  - Ring radius 5 um, thermal tuning 200 nm/W, 0.1 dB loss per ring, 10 dB lumped loss, laser wall-plug efficiency 8 % and RIN -145 dBc/Hz (p.8).
- Not entered, because they are link or system results: 1.5-2 and 1-1.5 pJ/b (p.9-10), eye openings (Figs. 13-15), control-loop errors of 7-8 mK (p.6), bandwidth densities (p.4).
- Not entered, because they are cited: electrical interface energies and densities (p.3).
- Fab and facility: none (nothing fabricated). No missing org.

## lit:wang2010 (IEEE Photonics Journal 2010; simulated TM-pass polarizer): 3 components, 24 metrics

- `tm_polarizer_lp10_box1p5` polarization.other (9): the paper's final design. Extinction about 26 dB and TM loss about 7e-4 dB (3-D FDTD), geometry.
- `tm_polarizer_lp12_box1p5` (8): length recommended by the 2-D model. About 26 dB (2-D, Fig. 6) and about 20 dB (3-D, Fig. 7), both figure readings.
- `tm_polarizer_lp20_box2` (7): 2-D peak for the 2 um oxide, about 46 dB (Fig. 6 reading).
- Not entered:
  - Remaining length sweep points of Figs. 6 and 7, and all 1 um oxide points (TE loss about 14 dB at 10 um in 3-D): not chosen designs.
  - Semi-infinite oxide curves: reference case, not a buildable design.
  - TM leakage loss coefficient versus oxide thickness (Fig. 4): building-block calculation of the central section, plotted per 10 um.
  - Grid-study values 26.83-27.88 dB (TE) and -0.14 to 0.06 dB (TM), p.7: numerical error of the 2-D model, used in notes only.
  - Effective indices versus width (Fig. 3): mode-solver inputs to the design.
- Fab and facility: none (nothing fabricated). No missing org.

## Judgment calls for the auditor

1. lee2022a: one design row is kept for the authors' own 3-D thermal simulation. Alternative: 0 rows, as for a pure link-model paper. Recommendation: keep.
2. lee2022a: the printed "near 10 us" does not match a 1 - 1/e reading of Fig. 8 (about 40 us). The printed value is entered and the conflict is in the notes.
3. lee2022a: platform is empty because the ring waveguide material is not stated.
4. wang2010: TM loss is entered as printed (about 7e-4 dB, exponent confirmed on the page image). The Fig. 7 marker sits at about 0.4 dB, and the authors' own numerical error is about 0.2 dB. Both are in the notes.
5. wang2010: the paper equates the TE insertion loss with the extinction ratio for the 10 um design. The same reading is applied to the 12 and 20 um designs, where no TM loss is printed. Alternative: `insertion_loss_db` with TE polarization.
6. wang2010: 1550 nm is inferred from the refractive indices (p.4); no operating wavelength or bandwidth is printed with the results.
7. wang2010: the 20 um / 2 um oxide design rests only on the 2-D model, which misplaced the peak for the 1.5 um oxide. Drop it if only 3-D-checked designs are wanted.

## Registry gaps

- Heater-to-ring temperature rise per heater power: about 11 K for 1 mW (lee2022a p.5 Sec. IV.C, Fig. 8). `thermal_resistance_k_per_w` is limited to lasers. Proposal: allow phase_shifter and resonator (waveguide temperature rise per W of heater power).
- Thermal crosstalk between neighbouring heaters: about 0.7 K for 1 mW at 100 um spacing (lee2022a p.5). No parameter. Proposal: neighbour temperature rise per heater power, with spacing in condition.
