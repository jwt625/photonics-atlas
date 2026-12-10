# lit_543 batch report (kim2025a)

Paper: `lit:kim2025a`, Kim, Ban, ..., Van Campenhout (imec), "O-Band Silicon Ring Modulators With Highly Efficient
Electro- and Thermo-Optic Modulation", JLT 43(3) 1328-1334 (2025). Page-1 title matches the source row; not a
correction. Text layer clean, but Tables I / II are missing from text.md and the Fig. 3 caption is spliced into the
p.3 body text: Tables I / II, all eye labels, Fig. 8(a)-(b) labels, Fig. 10 heater labels and Fig. 11 times were read
from the page renders (page_03 to page_06) and the embedded images img_p03_1 / img_p03_2 / img_p05_2.

Validation: `merge_component_staging.py data/_staging/components/lit_543 --dry-run` -> +13 components, +91 metrics,
+36 attributes, 0 errors, no warnings on this batch.

## Components (13) / metrics (91) / attributes (36)

| component | class | row_kind | metrics |
|---|---|---|---|
| mod_vpn_highq | modulator.ring | fabricated | 22 (Q 7600, 67 pm/V, 19.7 / 21.3 GHz, Cj 32.1 fF, static ER about 25.5 dB, 25 / 50 Gb/s, 1.0 / 1.6 Vpp, 4 eye ER, 4 OMA, geometry 5 um / 370 nm / 220 nm / 65 nm) |
| mod_vpn_lowq | modulator.ring | fabricated | 22 (same set: Q 5000, 54 pm/V, 32.5 / 33.5 GHz, 34 fF, ER about 9.4 dB) |
| mod_vpn_tcad_q5000 | modulator.ring | design | 3 (Table I: 55 pm/V, 28 fF, radius) |
| mod_lpn_tcad_q5000 | modulator.ring | design | 3 (Table I: 29.4 pm/V, 18.5 fF, radius) |
| mod_lpn_r5_noucut | modulator.ring | fabricated | 11 (50 Gb/s, 1.6 Vpp, IL 4.5 dB, Q 5000, FSR 13.5 nm, 29.1 GHz, 4 OMA incl. Fig. 10 heater states, radius) |
| mod_lpn_r5_ucut1 | modulator.ring | fabricated | 5 (50 Gb/s, 1.6 Vpp, IL 4.5 dB, OMA, radius) |
| mod_lpn_r5_ucut2 | modulator.ring | fabricated | 11 (as no-UCUT; 27.8 GHz) |
| w_heater_r5_noucut / _ucut2 | phase_shifter.thermo_optic | fabricated | 5 each (pm/mW, half / full FSR power, rise / fall time) |
| w_heater_r5_ucut1, w_heater_r7p5_noucut / _ucut1 / _ucut2 | phase_shifter.thermo_optic | fabricated | 1 each (pm/mW) |

Attributes: eo_material, eo_effect, drive `not_applicable` on all 7 modulator rows; integration `monolithic`, substrate,
modulation_format on the 5 fabricated rows.

## Values not entered and why

- Fig. 1(a) / 1(b) benchmark points (earlier lateral / vertical p-n rings, Si / metal heaters, refs. [12]-[21]): other
  works (cited), not entered. The "This work" points of Fig. 1 repeat Table II and Fig. 8(a).
- Transmitter penalty (Table I 11.5 / 8.7 dB; Table II 6.07 / 8.93 dB; LPN "around 11 dB", p.5): no registry parameter
  (registry gap below).
- Series resistance (Table I 68.4 / 80 ohm simulated; Table II 96 / 83.2 ohm extracted from S11): `series_resistance_ohm`
  is not allowed for modulators (registry gap).
- Fig. 3(b) / 4(b) ER / IL / TP curves: calculated by the authors from the static spectra for a +0.5 to -0.5 V swing;
  not entered (only the printed minimum TP, which has no parameter).
- Simulated RC bandwidth 43 GHz (p.2): calculated electrical limit, notes only.
- Eye SNR labels (Figs. 5, 9, 10): no parameter.
- Fig. 8(b) heater powers 21.5 mW (no UCUT) and 19.9 mW (Design2): the shifts they produce are not printed (only
  readable off the plot); the per-FSR powers of Fig. 10 were entered instead. Heater resistance (V^2 / P from Fig. 10
  labels, 48-65 ohm, varies with temperature) not computed.
- Undercut enhancement ratios 2.8x / 3.2x / > 2.7x: ratios of entered values, in heater notes only.
- Thermo-optic bandwidth "almost twice as smaller": no number printed.
- Fig. 6 layout labels 5 um / 4.1 um (chimney distances of Design1): no parameter; Fig. 7(c) simulated temperature maps
  not entered.
- Slab width 750 nm (p.2): no parameter for a slab / contact-region width (noted in component notes).
- Fig. 8(b) static resonance depths of the LPN rings (about 14-19 dB, heater on/off): not entered (heater-state
  spectra, bias not stated).
- Laser powers (12 / 13 / 6 dBm) and the 40 GHz sampling module: setup, conditions only.

## Fab / facility orgs

- No fab: the devices are "in 200mm platform" (p.1) with no org named and no fabrication statement; all authors at imec
  (one also Ghent University-imec), which does not set fab under the affiliation rule. Funding line ("imec's
  industry-affiliation R&D program on Optical I/O", p.1) is a program acknowledgement. No facility. `process_name`
  empty ("200mm platform" is a wafer size, not a named process; recorded in the substrate attribute and notes).
- No missing orgs to report.

## Judgment calls (for the auditor)

1. Heater as separate `phase_shifter.thermo_optic` rows (one per radius x undercut design: 6 rows), following the merged
   absil2017 (separate no-UCUT / UCUT heater rows), dong2010e, hu2026 and geravand2025 precedents; pm/mW is not a
   modulator parameter. The 5 um heater rows cross-note the same-ring modulator rows.
2. Table I TCAD rows kept as two `row_kind: design` rows: the paper does not tie the simulated Q-5000 VPN ring to the
   fabricated low-Q design, nor the simulated LPN ring to the Sec. III LPN rings (ambiguous identity). Alternative:
   attach the VPN values to mod_vpn_lowq as `simulated`.
3. GHz/mW -> pm/mW: printed nm/mW values (0.219 / 0.608, Fig. 8(b)) entered as 219 / 608 pm/mW `derived` (prefix
   conversion); the four GHz/mW-only labels converted with lambda^2 / c at 1310 nm (5.724 pm/GHz), the factor the paper's
   own nm/mW-GHz/mW pairs imply. Wavelength rows `o_band` inferred.
4. Fig. 8(a) box-plot labels: n_samples 14 (wafer-scale 14 dies), statistic left empty (median vs mean not stated; the
   7.5 um Design1 label 56.99 sits above its box median line).
5. IL 4.5 dB at the detuned eye operating point entered as `de_embedded` excluding grating couplers (p.5 separates the
   grating-coupler loss in the next sentence); could be `unspecified`.
6. Static ER at 0 V from Fig. 3(a) / 4(a) dips (about 25.5 / 9.4 dB) `extracted_from_figure`; other bias dips in notes.
7. Capacitance from the S11 equivalent-circuit fit `measured` (standard fit of own data).
8. Eye ER labels `measured` (printed oscilloscope labels); OMA uW -> dBm `derived`, noted as after the PDFA.
9. Fig. 10 OMA rows carry the 1.6 Vpp / -0.3 V condition of Fig. 9 (the Fig. 10 text does not restate the swing; stated
   in the condition).
10. Platform: VPN rows `soi_rib` (220 nm rib, 65 nm slab stated); LPN and heater rows `soi` (buried oxide named, rib
    geometry of the LPN rings not stated).
11. The VPN rings' 220 nm / 65 nm geometry is put on both fabricated VPN rows (stated in the VPN design paragraph, p.2).

## Registry gaps

- `transmitter_penalty_db` (modulator): TP at a stated swing and the TP-minimizing wavelength, definition
  TP = -10 log10((P1 - P0) / (2 Pin)) (p.1 Eq. (1)); values 6.07 / 8.93 dB (p.3, Table II), 11.5 / 8.7 dB simulated
  (Table I), about 11 dB (p.5).
- `series_resistance_ohm` on modulator: 96 / 83.2 ohm (Table II, S11 fit), 68.4 / 80 ohm (Table I, simulated).
- `tuning_efficiency_ghz_per_mw` (already a confirmed gap): here converted at 1310 nm instead.
