# lit_629 batch report

Date 2026-12-14. Papers: jouppi2023, chen2011d, yang2025c, shi2019b, yang2024d. Total 4 components, 16 metric rows, no modulator rows (no attributes file). Page-1 title matches the source row for each paper.

## lit:jouppi2023: 0 components, 0 metrics

- Computer-architecture paper (arXiv version); the only photonic part described is the Palomar optical circuit switch, already in the atlas from urata2022 (`cmp_lit_urata2022_palomar_ocs`).
- Not entered: 136 x 136 ports (128 plus 8 spares, p.2 Sec. 2.1-2.2), geometry only, switch credited to refs. 43 and 54; switching "in milliseconds" (p.2), no number; optical fabric < 5 % of system cost and a small share of power (Sec. 2.10), system shares. No loss, return loss or crosstalk is printed.

## lit:chen2011d: 0 components, 0 metrics

- Architecture proposal. Every measured device value is cited.
- Not entered:
  - Table 1 (p.4), 2x2 hybrid-silicon MZI switch: ER 18-26 dB, crosstalk -15 to -29 dB, rise time 27-35 ps per port pair. The text presents Tables 1 and 2 as measured results of the switch of ref. 14, compared with modulators of ref. 11.
  - Table 2 (p.5): literature comparison.
  - Crossing -38 dB / 0.1 dB (ref. 15), switch crosstalk -19 dB (ref. 16), -25 dB (ref. 17), p.5.
  - Crosstalk -30 dB (p.5): projection.
  - Tables 3 and 4 (p.9, p.10), fabric power and pJ/bit: computed from assumed inputs (100 uW per switch, 1 dB per stage, 100 mW per SOA).
  - Fig. 8 (p.10), SOA gain against power and length for QW confinement 3.4 and 8 %: calculated curves; model, layer stack and wavelength not stated (judgment call 1).
  - MZI load about 1 pF (p.8): driver design input, origin not stated; `capacitance_ff` not allowed on switch_fabric.
  - CMOS driver (Fig. 7, p.9): electronics.

## lit:yang2025c: 0 components, 0 metrics

- Link-recovery protocol paper. The 2x2 SOA switch is used as a part of the testbed (p.5) with no loss, gain, extinction, crosstalk or switching time of its own.
- Not entered: link recovery 2.736 us to 440.32 ns, 491.52 ns under power mismatch, packet error and loss ratios: receiver and protocol values. "Nanosecond scale" switching: no number.

## lit:shi2019b: 3 components, 12 metrics

- `wavelength_selector_pic` (switch_fabric.other, 7), `awg_pic` (wdm.awg, 4), `wavelength_selector_discrete` (switch_fabric.other, 1).
- Not entered:
  - 3.84 ns end-to-end switching, -8.1 dBm sensitivity, crosstalk penalty < 0.5 dB, 1.5-3.5 dB penalty PIC against discrete: link-level.
  - "< 600 ps" for the discrete version (p.1): no definition; in the notes beside the measured ~300 ps.
  - SOA length 300-450 um: no SOA performance of its own (no gain or current), in the notes.
  - 90-channel AWGR, LiNbO3 modulator, photodetector, EDFA, input lasers: setup parts.
  - Output power of the 19 channels (Fig. 3(a) inset): launch power, loss and reference plane not stated.
- Fab `org_jeppix`: "generic foundry (Jeppix)" (p.1); processing foundry not named.

## lit:yang2024d: 1 component, 4 metrics

- `soa_switch_2x2` (switch_fabric.other): rise < 4 ns, fall < 5.86 ns, 2 x 2 ports.
- Not entered: packet loss, time-synchronization offset and jitter (network values); the 12 h rise / fall series (range quoted in the notes).
- Fab empty: SOA maker not stated.

## Judgment calls

1. chen2011d Fig. 8 SOA curves left out as a generic sizing model with no defined device. If the auditor wants design rows, they would be amplifier.soa, row_kind design, basis simulated, platform empty.
2. shi2019b: 930 ps and ~300 ps are wavelength switching times at a 10 dB dynamic extinction ratio (source off plus destination on). Entered in `rise_time_us` with the definition in condition, as campenhout2009. Alternative: notes only, which would remove the discrete component.
3. shi2019b: selector typed `switch_fabric.other` like the merged InP SOA / AWG cross-connects (rohit2012, stabile2013), not wss or laser.tunable (the lasers are external).
4. shi2019b: rise 527 ps / fall 912 ps assigned from the order "rising and falling edge ... respectively"; the figure does not label its two curves. `le` used for the worst case of 19 SOAs.
5. shi2019b: AWG crosstalk measured at the PIC output, so it includes the double pass and the gates; stated in condition.
6. shi2019b: channel spacing 50 GHz taken from the printed "33 x 50 GHz". The text equates a sweep from -1.6 to 38.8 nm with one full FSR, which conflicts with 1650 GHz (about 13 nm, seen in Fig. 3(c)).
7. yang2024d: 5.86 ns read as an upper bound ("less than 4ns and 5.86ns"). The setup text speaks of the rise and fall times of the SOA drive circuit, the results of the optical switch; entered for the switch with that conflict in the notes.
8. yang2024d and the shi2019b discrete version are built from discrete fiber-coupled or unspecified SOAs; kept as chip-scale parts with fiber I/O, platform empty.

## Missing organizations

None. `org_jeppix` and `org_bright_photonics` (AWG design only, in the notes) are registered.

## Registry gaps

- `switching_time_us` (switch_fabric, laser): time during which the extinction between old and new state or channel stays below a stated threshold, threshold in condition. shi2019b 930 ps and ~300 ps at 10 dB (p.2).
- `rise_time_us` / `fall_time_us` on amplifier: optical gating edges of an SOA. shi2019b, 19 gates (p.2).
