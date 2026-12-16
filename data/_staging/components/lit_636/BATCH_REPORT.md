# lit_636 batch report (2026-12-15)

Papers: soares2019, dai2010b, yagi2014. Total 24 components, 106 metric rows, 12 attribute rows (two modulator rows). Page-1 titles match the source rows. `merge_component_staging.py --dry-run`: 0 errors.

| paper | components | metrics |
|---|---|---|
| soares2019 | 18 | 66 |
| dai2010b | 1 | 12 |
| yagi2014 | 5 | 28 |

## soares2019 (Fraunhofer HHI InP foundry platform)

Fab `org_fraunhofer_heinrich_hertz_institute` on all rows; process_name "Fraunhofer HHI generic InP foundry platform (MPW)" (form already used for lee2022) on all but the HCSEL row. No facility org.

Which values are what:

| group | rows | basis |
|---|---|---|
| Platform (PDK) list, p.3-4 | wg_e200, wg_e600, wg_e1700, pin_pd, soa, dfb_laser, dbr_laser, bragg_grating, eam, ssc | `author_estimate`, `typical`: no measurement shown (augustin2017, siew2021 precedent). Geometry from Fig. 1 labels or text |
| Measured here | APD; transmitter chip output -23 / -26.5 dBm; transmitter EAM bandwidth, eye extinction, 20 Gb/s | `measured`, or `extracted_from_figure` for plot readings |
| Loss breakdown, p.5 | transmitter DFB 3 dBm, rotators 2 dB each, EAM 9 dB, facet 4 dB | `author_estimate`: origin not stated |
| Commercial device | hcsel 10 mW | `author_estimate`, borderline |

Benchmark effect: the PDK values are `author_estimate`, which the benchmark does not show. The only soares2019 value that matches a detector or modulator row there is the measured 12 GHz EAM bandwidth (Fraunhofer HHI column), below the roughly 45 GHz the foundry lists. The detector rows take Ge photodiodes only.

Judgment calls:
- The single 1.5-2.0 dB/cm range covers three waveguides; entered on three rows because their cross-sections differ.
- "Output power > 3 mW" is printed for DFB and DBR lasers together; entered on both.
- EAM bandwidth: about 45 GHz in the platform list, 12 GHz measured on the transmitter chip. Two rows, cross-noted.
- APD responsivity: text > 0.60 A/W, Fig. 6(b) about 0.40-0.42 A/W (bias not stated). Printed value kept, conflict in the note.
- APD at gain 14: the text says only "below 16 V"; -16 V is taken from Fig. 6(a) and (c).
- The transmitter chip has its own `laser.other` row for the fiber-coupled power, so that -23 dBm does not sit on the DFB row.
- HCSEL: the device is introduced with ref. 32, but the 10 mW sentence carries no citation. Delete the row if the stricter reading is preferred.

Not entered:
- Etched-facet SOA gain 22-23 dB against 27-28 dB, 2.5 dB facet loss, noise figure 5-6 dB, length accuracy (p.10): results of refs. 22 and 23.
- Grating coupler (p.11) and vertical mirrors for the platform (p.12): plans and dimensions only. The 3 dB mirror loss rests on an expected 20 mW and is in the HCSEL note.
- Polarization splitter, phase modulator: no value.
- -6 dBm modulated power (p.6): projection.

## dai2010b

The text layer is garbled in the equations only; values come from clean text and from the renders of p.5 and p.6.

Row: `ge_si_sacm_apd_d80`, the 80 um device used to check the small-signal theory. No merged row holds it: kang2008a and zaoui2009 use 30 um devices of the same layer stack.

Judgment calls:
- Five measured bandwidths read off Fig. 7(b) and four calculated ones off Fig. 7(a). The measured dB scale (optical or electrical) is not stated.
- Series resistance 16.76 ohm `measured`: "estimated from the experimental measurements", method not described.
- Fab empty: authors at UC Santa Barbara and Intel, no fabrication statement.
- 1310 nm is inferred from the anti-reflection coating window.

Not entered: 340 and 840 GHz gain-bandwidth products (refs. 3 and 7), ionization coefficients (ref. 17), calculated 403 kV/cm curve (between its neighbours), pad parasitics and impedance peaks (notes).

## yagi2014

Rows: `hybrid90`, `mmi_2x2`, `ssc`, `pin_pd_discrete`, `pin_pd_array_rx`.

Judgment calls:
- Discrete photodiode and integrated array are separate rows: same junction, but the array values include the hybrid.
- Fab empty: passive fabrication text only, all authors at Sumitomo Electric Industries. If the text is accepted as first person, the org is `org_sumitomo_electric_industries`.
- 2 x 2 MMI excess loss < 0.3 dB: "estimated", and the sentence ends with refs. 14 and 15 (another group). Kept as `author_estimate`; borderline.
- Responsivity imbalance < +/- 0.5 dB entered as a full spread < 1.0 dB on the hybrid row (`derived`).
- Printed "propagation loss 0.7 dB" entered as on-chip excess loss of the hybrid.
- Discrete hybrid transmittance 9.8-10.2 dB at 1550 nm: scope `unspecified`, because the output-side coupling is not described.

Not entered: imbalance above 1.0 dB (earlier device, ref. 13), MIM capacitor 5.0 pF, 128 Gb/s DP-QPSK (receiver result, in notes).

Overlap to check: yagi2017 (same group, cached in the same round) may restate these values; they belong to yagi2014.

## Missing orgs

None.

## Registry gaps

- Common-mode rejection ratio: receiver better than 20 dB up to 25 GHz (yagi2014 p.5 Fig. 11(a)). Proposed `cmrr_db` on photodetector and splitter.hybrid_90: positive dB, frequency in condition. Earlier ruling: system-level, not added.
- Responsivity-bandwidth product 147 A/W GHz (soares2019 p.7).
- `wdl_db` on splitter: hybrid loss variation < 1.0 dB over the C band (yagi2014 p.3).
