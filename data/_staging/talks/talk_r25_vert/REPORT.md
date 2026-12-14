# Extractor report: repp2025_3_2_vert (2026-12-14)

27 findings, 1 citation, summary 254 characters; dry-run errors 0, no warnings for this talk; longest shared run < 7.

- Kind: performance_value 13, design_rule 7, failure_mechanism 2, stress_test 2, test_method 2, lesson 1. Basis:
  speaker_data 19, speaker_statement 6, relayed 2 (slide 4 SiN loss box plot, Koen et al.). Families: phase_shifter 21,
  phase_shifter;resonator 3 (ring heater, slides 17-18), waveguide_platform 3 (slide 4). All level device.
- Citation r01 "A. Koen et al., arXiv:2404.17570, 2024": the arXiv number matches registry row lit:alexander2024
  (Nature 2025, 10.1038/s41586-025-08820-7): status in_registry, route lit_queue.
- Skipped: 1 title, 2 "$1T" value claim, 3 company stack, 5 overview, 6 MZI schematic (covered by 7), 20
  acknowledgements (GlobalFoundries EM calibration credit in f21 notes), 21 thank-you, 22 empty.
- Not entered: slide 4 intermediate markers and lines without values, whisker extremes; slide 14 region bounds and
  centre temperature (peak as 700-750 K bracket); slides 15-16 curves compared by position only; slide 16 individual
  failure markers (bracket 10-1000 h, P/Ppi 1.4-1.8); slide 18 cycle period not printed; slide 15 EM restatement (on
  slide 13 once).
- Judgment calls: gridline brackets in value / value_max (SiN loss 0.05-0.1 dB/cm; single-mode median 1.5-2.0 dB/m;
  Cu line 100-1000 h at Ppi; cryo TTF 10-1000 h; AMZI shift -0.2 to 0 %, ring 0.6-0.8 % after 2000 cycles); approx
  for single-gridline points (2 mA at 700 K; about 10,000 h NiSi at Ppi room temperature in air; multimode median about
  0.5 dB/m); slide 4 trend row speaker_data (asterisk only on the box plot); simulated / model curves speaker_data; slide
  10 "Maximum Power" column = power at 700 K estimated local temperature, one row per variant; slide 15 curve identity
  from callout order; no EOL threshold, Ea or current exponent printed; slide 16 no sample size ("three failures shown").
- Standards: none. Orgs: none missing.
- Component-metric candidates: slide 10 SiN thermo-optic tuner with open-trench undercuts, p_pi_mw 15 mW at room
  temperature (after the full flow) and 12.5 mW cryogenic (temperature not printed); heater power to 700 K (240 / 63 /
  17 mW) not recommended as a component metric.
- Text layer: "Hater" for Heater on slide 14 (not copied); chart values only in pictures (4, 14, 15, 16, 18; read at
  400-600 dpi); "Proprietary & Confidential" footers on a public deck.
