# lit_628 batch report (2026-12-14)

Papers: ballani2020, forencich2020, zhang2023k, maher2012. Total 5 components, 52 metric rows, no modulator rows (no attributes file). Page-1 titles match the source rows. `merge_component_staging.py --dry-run`: 0 errors.

| paper | components | metrics |
|---|---|---|
| ballani2020 | 1 | 6 |
| forencich2020 | 0 | 0 |
| zhang2023k | 3 | 41 |
| maher2012 | 1 | 5 |

## ballani2020

Row: `soa_wavelength_selector` (switch_fabric.other). Mostly a network paper, but it measures its own InP chip: worst-case SOA rise 527 ps and fall 912 ps over 19 SOAs (p.9 Sec. 6, Fig. 8(a)).

Judgment calls:
- Class: entered as the SOA gate selector, because rise / fall time is the only device data and `laser` has no switching-time parameter. With that parameter, the chip could be a `laser.tunable` row instead.
- Median rise / fall (0.43 / 0.85 ns) are read off the Fig. 8(a) distribution (+/- 0.02 ns).
- Fab org_microsoft is borderline: "we fabricated" (p.5, p.9) and all authors at Microsoft Research (p.1), but p.9 mentions a chip-area limit of the fabrication process and no foundry is named. Empty is the stricter choice; as entered, the org appears as an InP fab.
- The text prints 1550.16 nm where the Fig. 8(b) legend prints 1550.116 nm; the figure value is used in the notes.

Not entered:
- Off-the-shelf DSDBR laser on the authors' driver board: tuning latency 14 ns median, 92 ns worst case over 12,432 wavelength pairs (p.4 Sec. 3.2). No laser parameter, and no other own value for that laser. Its 10 ms tuning, 112 wavelengths and 16 dBm are cited (ref. 51).
- 3.8 W / about 1 W laser power (p.8) and 6 dB maximum grating loss (p.7): generic figures, not measured here.
- -8 dBm receiver level, 3.84 ns guardband, BER: link results.
- Tunable-laser-bank and comb-laser variants: no measured values in this paper. The AWGR (Neon Photonics) has none either.

## forencich2020 (0 rows)

System test of a 2 x 2 silicon switch with a burst-mode receiver. Switch values (about 5 ns, 1 dB, > 20 dB, 12 nm, p.4 Sec. III-A) are credited to ref. 13, which is dupuis2015 and already in the atlas; the < 0.25 dB power penalty is credited to ref. 28; the 31 ns receiver lock time to ref. 14.

Own results without a registry parameter:
- Power penalty through the switch about 1.5 dB at 20 Gb/s, BER 1e-12; minimal at 12.5 Gb/s (p.7 Sec. IV, Fig. 10).
- Receiver locking time 41.5 ns at 20 Gb/s and 64.0 ns at 12.5 Gb/s; system reconfiguration 60 / 90 ns (p.6 Table I). Electronic receiver and system values.

Auditor question: Fig. 9 (p.7) shows the measured cross / bar transitions of this switch, but no time is printed for them. A reading from the noisy envelope would be about 3 ns +/- 1 ns. Recommendation: leave out.

## zhang2023k

Rows: `wss_1x4` (10 metrics) and `wss_1x1` (9) as switch_fabric.wss, `aem_unit` (22) as wdm.mrr.

Judgment calls:
- The 1x1 and 1x4 switches are separate fabricated devices, so separate rows. Ring-level values, measured on ring 4 of the 1x1 device, sit on the shared ring row together with the simulated design values.
- `excess_loss_db` < 1 dB uses `statistic: mean` from the abstract and conclusion; p.5 prints the same limit without "average". Scope `on_chip_excess`: normalized to a reference waveguide with grating couplers.
- 1x1 output-port leakage of about -24 dB in the OFF state is entered as `crosstalk_db`.
- Table I was read from the page render (missing from the text layer). Sums, mean and range are derived: ON 120.67 mW, OFF 45.37 mW, ON minus OFF 4.04-5.36 mW, mean 4.71 mW.
- Drop-port 3-dB width about 0.2 nm (p.7) and non-adjacent crosstalk about -32 dB (p.7) are `author_estimate`: the paper does not say whether they are measured or calculated. The simulated width is 0.22 nm.
- Fab empty: no foundry named; "we design and fabricate" (p.5), but authors at Zhejiang University (10 of 12), IIT Roorkee and CTI Renato Archer.

Not entered: eye extinction ratios (8.2-11.6 dB, p.7) and 30 Gb/s routing (external modulator, passive link); grating coupler (no value); footprint (scale bar only); 4.7 dB, 93 nm and 37 nm values (cited works).

## maher2012

Row: `dsdbr_lo` (laser.tunable), a purchased Oclaro DS-DBR laser that the authors characterize.

Judgment calls:
- Treated as a device under test, not setup equipment: the paper measures its linewidth on 24 channels, side-mode suppression and switching time.
- Table I linewidths entered as range, mean (1.023 MHz, calculated here), lowest and highest channel instead of 24 rows. The text rounds the range to 0.6-1.3 MHz (p.5).
- Platform empty: material not stated.

Not entered: 12 dBm output power (p.2, cited ref. 10); tuning range (no limit stated); switching times (see gaps); transmitter DFB lasers, modulators, AWGs, hybrid and photodetectors (setup); receiver and DSP results.

## Registry gaps

- `switching_time_ns` (laser), already proposed in lit_617 and lit_532: time from leaving one lasing channel to settling on the target; settling criterion, step and statistic in condition. maher2012: 15.3 ns minimum, 128 ns maximum from channel 1, 120 ns maximum back to it, criterion within 3.5 GHz (p.6 Fig. 5). ballani2020: 14 ns median, 92 ns worst case (p.4); < 912 ps for the custom chip (p.9).
- `power_penalty_db` (switch_fabric): increase in received power needed for the stated BER when the signal passes the device; rate, format and BER in condition. forencich2020: about 1.5 dB (p.7).

## Missing organizations

None.
