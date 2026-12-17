# lit_647 batch report (2026-12-16)

| paper | components | metrics |
|---|---|---|
| koonen2012 | 3 | 22 |
| cao2005 | 3 | 30 |
| luo2012a | 2 | 30 |
| total | 8 | 82 |

Page-1 titles match the source rows. No modulator rows, so no attributes file. `merge_component_staging.py --dry-run`: 0 errors.

## koonen2012

Rows: 6-channel mode multiplexer, 5-period chirped grating coupler (simulated efficiency), 5 um wide heater.

Judgment calls:
- (a) The grating row is `fabricated` (the design is on the chip), although its only performance values are simulated and for a one-dimensional cut.
- (b) Demultiplexer loss about 20 dB `author_estimate`: 30 dB link loss minus a cited 8.2 dB and an unprinted polarization-mismatch loss.
- (c) Wavelengths of the 20 dB values come from Fig. 7 / Fig. 8, marked inferred.
- (d) LP11 loss read from Fig. 7 as one range (25 to 27 dB) for the four channels.

Not entered: about 3 dB LP11 coupling loss at D = 14 um (p.2, credited to the authors' ref. 10); interferometer period 1.7 um and Fig. 9 (calculated path-length effect); 1 um wide heater (no printed pi voltage, curve starts at about 106 deg); LP21a / LP02 (proposal); 1-D input gratings and 1x2 MMI (no value).

## cao2005

Text layer drops symbols; numbers read from the page renders. Rows: asymmetrical-rib 3-dB coupler, asymmetrical-rib cross coupler, straight rib waveguide.

Judgment calls:
- (a) One row per coupler type for the series d = 1, 2, 3 um: the measured values are printed for the series, not per length. Table I lengths are one metric each.
- (b) Conventional symmetric couplers: no row; only "no significant differences" is printed, with a reference. Their lengths are in the note.
- (c) Insertion loss about 2.3 dB: scope `unspecified`. The straight guide shows 2.1 dB including facets, so it is probably end to end.
- (d) Propagation loss 0.6 dB/cm `author_estimate`: facet and mode-mismatch losses of unprinted value were deducted, although the paper names the cutback method.

Not entered: Fig. 3 and Fig. 4 curves (calculated coupling lengths and coefficients); "nearly 0.1-dB parallel output" of the cross couplers (unclear); 0.2 dB/cm (ref. 4).

## luo2012a

Rows: the ten-ring device as `switch_fabric.other` (switching) and as `resonator.coupled_rings` (unbiased filter response, geometry), as done for dasmahapatra2014.

Judgment calls:
- (a) Not a modulator row: the paper reports it as a 1 ns data-path switch (lira2009 is merged the same way).
- (b) All insertion losses are fiber-to-fiber; the paper says coupling and propagation losses are included.
- (c) Drop leakage in the on state 45.9 dB `derived` from the printed -50 and -4.1 dB.
- (d) Forward bias entered positive (1.2 V).

Not entered: eye extinction above 12 dB and 10 ps jitter (no parameter, in notes); about 15 dB free-carrier absorption at the drop port (included in the printed on/off values).

## Missing orgs

None needed. Fab empty on all rows:
- koonen2012 and cao2005: passive fabrication text with no org. Koonen thanks two staff of Tyndall National Institute for packaging (p.4); cao2005 thanks a person for the ICP process (p.3).
- luo2012a: "we fabricate" (p.1), authors at the Institute of Microelectronics, Singapore (6 of 8) and Hong Kong University of Science and Technology (2).

## Registry gaps

- Data rate through a switch: 10 to 30 Gb/s, luo2012a p.3. Allow `data_rate_gbps` for switch_fabric.
- Blue shift of a resonant switch at the stated bias: about 1 nm at 1.2 V, luo2012a p.3 (kept in the note).
