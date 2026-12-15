# lit_627 batch report

Date 2026-12-14. Papers: gatkine2019, matsumoto2023, xue2022a, farrington2013, li2013j. No modulator rows, so no component_attributes.csv. Page-1 title matches the source row for all five.

| Paper | Components | Metrics |
|---|---|---|
| gatkine2019 | 0 | 0 |
| matsumoto2023 | 4 | 21 |
| xue2022a | 1 | 11 |
| farrington2013 | 1 | 4 |
| li2013j | 0 | 0 |
| Total | 6 | 36 |

## lit:gatkine2019: 0 components

- Review. Every device number carries a reference, including those from the authors' own earlier papers: 95 % fiber coupling (ref. 46), AWG 25-30 % throughput (refs. 62, 66), Table 1 (p.12). Uncited figures are generic (SOI loss 1-2 dB/cm, p.10).

## lit:matsumoto2023: 4 components, 21 metrics

- `selector_64x1` (switch_fabric.other), `amzi_filter` (wdm.cascaded_mzi), `psr` (polarization.psr), `edge_coupler` (fiber_chip_coupler.edge).
- Not entered:
  - 4.2 us trigger-to-90 % switching time (p.6, Fig. 9): includes the delay, in the notes; rise and fall times are entered.
  - 1.4 us system switching time, 7424 ports, 742 Tb/s, BER and Q-factors: system results.
  - Silicon ring filter of the local-oscillator bank, 2.6 us 10-90 % rise (p.9): the paper assigns the device and method to ref. 50 and a forthcoming paper.
  - 1.4 dB per facet (ref. 44) and about 10 dB better crosstalk with double MZIs (ref. 57): cited or projected (p.10).
  - 33 dB loss of a 64x64 multicast switch (p.8): emulated with an attenuator.
- Fab AIST: first-person fabrication statement, all authors at AIST. No facility named.

## lit:xue2022a: 1 component, 11 metrics

- `soa_switch_4x4` (switch_fabric.other).
- Not entered:
  - 0.5 dB power penalty (p.7): no parameter; Fig. 4(f) shows the switch curve on the better side of back-to-back. In the notes.
  - 43.4 ns, 3.1 ns, packet loss, throughput, latency: control-system and network results.
- Fab and platform empty: no statement.

## lit:farrington2013: 1 component, 4 metrics

- `wss_1x4` (switch_fabric.wss), a commercial module measured by the authors.
- Not entered:
  - 11.5 us network, about 9 us WSS plus physical-layer chip: include the network card. In the notes.
  - 3 us dead time and 6-7 us ringing: no parameter, in the notes.
  - 30 dB OSNR (p.2): ring with amplifiers, not a device output.
  - 90/10 couplers, add/drop filters, 23 dBm EDFA: purchased setup parts with nominal values.

## lit:li2013j: 0 components

- Burst-mode coherent receiver: ADC and DSP prototype. The optical front end is not characterized; BER, OSNR penalty, ADC resolution and DSP convergence are system values. Fast tunable laser (100 ns tuning, about 1 MHz linewidth, p.2) is a transmitter setup part with no vendor or measurement shown.

## Judgment calls

1. farrington2013: module kept as a device under test because its switching time is measured (Fig. 4), not treated as setup equipment.
2. farrington2013: 2.25 us entered as `rise_time_us`; it is a dark interval, not a 10-90 % time (definition in condition).
3. xue2022a: kept although the switch origin is not stated; it has fiber input and output and its gates are measured in the paper. Fig. 3(a) suggests a discrete assembly.
4. xue2022a: gate ON/OFF ratio sits on the switch row, not on a separate SOA row.
5. matsumoto2023: 19 nm filter bandwidth `author_estimate`, since the paper does not say designed or measured.
6. matsumoto2023: 1 dB splitter-rotator loss scoped `unspecified` (one device or the input-output pair not stated).
7. matsumoto2023: "PDL <= 0.27 dB" (p.9) conflicts with Fig. 6 (up to about 0.9 dB); 0.27 dB entered as the average (p.6).
8. matsumoto2023: edge subtype rests on the wording "per facet".

## Missing organizations

- Nistica (fab role, vendor of the WSS module): farrington2013 p.2 Sec. II, p.4 Acknowledgment.

## Registry gaps

- Switch dead time / latency from trigger: 3 us (farrington2013 p.3), 4.2 us trigger to 90 % (matsumoto2023 p.6). Proposed `switch_latency_us`: time from the control trigger to the stated optical level.
