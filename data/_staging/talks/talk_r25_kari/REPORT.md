# Extractor report: repp2025_1_4_kari (2026-12-14)

38 findings (f01-f38), 1 citation, summary 256 characters; dry-run errors 0, no warnings for this talk.

- Kind: lesson 9, design_rule 9, field_data 7, qualification_rule 5, failure_mechanism 4, performance_value 2,
  test_method 1, design_for_test 1. Basis: all speaker_statement (no measured or fleet data; no standard rows).
- Slides: 2 (3), 3 (2), 4 (10), 5 (4), 7 (1), 8 (6), 9 (8), 10 (3), 11 (1). Skipped: 1 title, 6 section divider,
  12 thank-you; slide 11 has one row (other points repeat slides 3, 5, 10).
- Judgment calls: (1) slide 4 waterfall = the speaker's own failure-rate model, 7 bars entered as field_data with basis
  speaker_statement; the footnote credits GPU failures to Llama 3 training data, so f06, f07, f13 link r01 with
  `cited` empty (figure-source convention); auditor may prefer relayed for f06. (2) chart values from printed labels
  only: baseline 300 FIT = AFR 0.2628 %, XPU gain -0.0438 % (< 50 FIT), external light engine < 0.0088 %, EAM / PD /
  ring heater each < 0.001 %, total 0.2308 %; labels add up at their bounds. (3) "about 60 % fewer XPUs" (DLRM-10T)
  own row f08, no source printed. (4) slide 9 numeric targets (99.999 % uptime, < 1 s failover, < 30 min MTTR, >= 95 %
  remote-diagnostics coverage, 100 % hot-plug of external laser sources) as qualification_rule; strategy cells
  design_rule; monitoring / telemetry design_for_test. (5) slide 8 table one row per table row plus two alignment
  tolerance rows (vertical +-1 to 2 um; edge < 0.1 um). (6) families: laser, modulator (EAM), photodetector,
  phase_shifter (ring heater), fiber_chip_coupler (+ fiber_interface on f20).
- Not entered: AFR-to-FIT conversions (derived); "fewer interfaces" claims without numbers.
- Missing standards: UCIe (slide 7, die-to-die interface example; only in f20 condition). Orgs: none missing.
- Citation r01 "Llama 3 training data, llama.meta.com", website, route none, unresolved (may be the Llama 3 paper).
- Component metrics: none (modeled bounds only).
- Text layer: slide 5 "III=IV" = III-V; "Optical Cross-Connects (OCS)" as printed; slide typos not copied; slide 4
  values in the picture only (checked at 400 dpi).
- Verbatim: longest overlap 8 words (f24).
- Packaging-atlas items: slides 7, 8, 10 (molded 2.5D / 3D CPO integration, warpage, CTE mismatch, PIC overhang) kept
  here, framed around fiber coupling; candidates to mirror: f23-f26, f36-f38.
