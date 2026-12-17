# lit_650 batch report (2026-12-16)

| paper | components | metrics |
|---|---|---|
| selvaraja2011 | 8 | 42 |
| wang2007 | 3 | 20 |
| biberman2010 | 2 | 11 |
| abe2013 | 1 | 11 |
| total | 14 | 84 |

Page-1 titles match the source rows. No modulator rows, so no attributes file. `merge_component_staging.py --dry-run`: 0 errors.

## selvaraja2011

Rows: straight wire and 2 / 3 / 5 um bends, each for the sloped (81 deg) and vertical (90 deg) profile.

Judgment calls:
- (a) Platform `other`: the core is deposited amorphous Si on oxide ("dummy SOI"), as merged amorphous Si guides.
- (b) Sloped 3 um bend: text 0.029 dB, Fig. 7 about 0.020 dB. Figure value entered; it matches the stated 25 % improvement over 0.015 dB.
- (c) Possible overlap: 2.7 dB/cm and 0.039 / 0.020 / 0.009 dB of the sloped profile equal the values already merged for selvaraja2009a (500 nm wires, crystalline Si). This paper presents them as its own and cites the 2009 paper only for the method. Kept with a note; if the coordinator reads them as reproduced, delete the four sloped-profile rows.
- (d) 5 um bends read from Fig. 7.

Not entered: etch rates and the 0.8 to 2.3 % oxygen sidewall series (process data); 25 % reduction (ratio).

## wang2007

Rows: interleaver, its rings, its 3-dB couplers.

Judgment calls:
- (a) On-chip loss 0.7 to 1.0 dB `author_estimate`: 2.2 dB minus a 1.2 to 1.5 dB fiber coupling loss of unstated origin. The coupling loss has no row of its own (no interface described).
- (b) Platform empty: waveguide material not stated (17 % index contrast only).
- (c) Ring couplings converted from printed bar-state amplitude coefficients, `derived`.
- (d) Passband group delay difference 20 ps entered as `group_delay_ripple_ps`.
- (e) 3-dB couplers as `directional_coupler` from the Fig. 1 drawing.

Not entered: optical arm delay 1512.423 um (optical length, not physical; in the note); simulated extinction of 40 and 46 dB for other ring parameters.

## biberman2010

Rows: router, its ring switch element.

Judgment calls:
- (a) Same router as sherwooddroz2008 by the paper's own reference; separate row for the new multi-wavelength tests, with a note.
- (b) Ring free spectral range and bandwidth `measured`, although no spectrum is shown.

Not entered: Fig. 5 error-rate curves; fiber-to-fiber loss (mentioned, not printed).

## abe2013

Judgment calls:
- (a) Drop-port loss 0.30 dB: scope `de_embedded`; normalization not explained in the paper.
- (b) Latch (35 to 44 V) and release (27 V) voltages are drive voltages, not pull-in: notes only.

Not entered: insertion loss below 1 dB (ref. 11); calculated curves of Fig. 2.

## Missing orgs

- "Little Optics Inc.", wang2007 p.2 Sec. II ("The chips were fabricated at"): fab, for the three wang2007 rows.
- "Micro-Nano Center, Tohoku University", abe2013 p.3 Acknowledgment ("micro-fabrication was carried out in"): facility (and fab next to `org_tohoku_university`, which is entered). Possibly a former name of a registered Tohoku facility; not confirmed.

## Registry gaps

- 20-dB passband width 121 GHz and shape factor 0.75 (1-dB over 20-dB width), wang2007 p.2. Proposed `bw_20db_ghz` (wdm, resonator).
- Optical path difference of an interferometer, wang2007 p.2.
- Power penalty about 1.3 dB and below 1 dB at 1e-9, 3 x 10 Gb/s, biberman2010 p.3. Proposed `power_penalty_db`.
- Actuation voltage of a MEMS switch, abe2013 p.2-3. Proposed `switching_voltage_v` (switch_fabric, phase_shifter), state and actuator in condition.
