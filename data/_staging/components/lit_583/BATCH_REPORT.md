# lit_583 batch report

Verified on 2026-12-12. One paper: degen2017.

Source check: the cached text matches the source row `lit:degen2017` (page-1 title "Quantum Sensing", Degen, Reinhard,
Cappellaro; Reviews of Modern Physics 2017; arXiv version 1611.02427, dated 2017-06-07). Not a correction or erratum;
`garbled_text_layer` false, `low_text` false.

Dry-run (`merge_component_staging.py data/_staging/components/lit_583 --dry-run`): +0 components, +0 metrics,
0 errors (the 5 warnings are existing merged rows in other papers, not this batch).

## degen2017 (Quantum sensing, review)

- Components: 0. Metric rows: 0. `components.csv` and `component_metrics.csv` are header-only.
- Why nothing was entered:
  - The paper is a tutorial review of quantum sensing (spin qubits, NV centers, trapped ions, atomic vapors and cold
    atoms, SQUIDs, flux qubits, SETs; sensing protocols, sensitivity, AC sensing, noise spectroscopy, dynamic range,
    ensemble sensing, auxiliary qubits). It presents no measurement, simulation or device result of its own.
  - Table I (p.5, "Experimental implementations of quantum sensors") lists sensor platforms and implementations with
    cited works only: values from cited works are not entered.
  - Figures 1-13 (p.3, p.12-p.32) are schematic or theory illustrations (two-level system, sensing protocol, readout,
    pulse sequences, filter functions, transition probability, correlation spectroscopy, relaxometry protocols,
    spectral ranges, dynamic-range and phase-estimation schemes, Ramsey scheme); no device data.
  - No integrated photonic or fiber-coupled passive component is described with a quantitative result: no item in the
    atlas scope (chip-scale photonic components). Mentions of lasers are cooling / readout lasers of atomic and spin
    sensors (setup equipment, out of scope).
- Missing fab / facility orgs: none (no components; the acknowledgments, p.37, thank colleagues for comments and list funding only; no fabrication or facility statement).
- Judgment calls: none beyond the scope call above.
- Registry gaps: none.
