# lit_588 batch report

Distilled 2026-12-12. Paper: scarani2009 (Scarani, Bechmann-Pasquinucci, Cerf, Dusek, Lutkenhaus, Peev, "The Security
of Practical Quantum Key Distribution", Rev. Mod. Phys. 81, 1301 (2009); cached text is the arXiv version 0802.4155v3).
Page-1 title matches the source row; not a correction or erratum; `garbled_text_layer` false, `low_text` false.
Totals: 0 components, 0 metric rows (header-only CSVs). `merge_component_staging.py --dry-run`: 0 errors, +0 components / +0 metrics (the only warnings are duplicate-condition warnings on rows of other, already merged batches).

## scarani2009 (Rev. Mod. Phys. 2009, review of QKD security theory) - 0 components / 0 metrics

The paper is a theory review (security proofs, secret-key-rate bounds, a priori platform comparison). It reports no
device the authors built or measured and no integrated or fiber-coupled passive component with an own result. Zero rows
by the review rule and scope, not by omission.

Values not entered and why:
- Table I, p.19 (Sec. II.G.1): typical single-photon detector parameters (InGaAs APD, Si APD, up-conversion, VLPC,
  SSPD, TES: wavelength, quantum efficiency, dark-count fraction, repetition rate, count rate, jitter, temperature).
  Quoted from the cited works ("for acronyms and references, refer to the main text"); also discrete detectors, not
  on-chip components. Not the paper's own results.
- Sec. II.G.2, p.19: PIN diodes in homodyne detection "typically 80%" efficiency; excess noise "20 dB below the shot
  noise": generic literature statements, no own measurement.
- Sec. II.F, p.18: fiber attenuation about 0.34 dB/km at 1330 nm and 0.2 dB/km at 1550 nm; free-space windows
  < 0.1 dB/km: textbook / cited channel values, used as model inputs; telecom fiber spans are not atlas components.
- Table II, p.39 (Sec. VII.A): parameter sets #1 / #2 (visibility, detector efficiency 0.1 / 0.2 and 0.6 / 0.85, dark
  counts 1e-5 / 1e-6, electronic noise, error-correction efficiency): assumed inputs the authors chose for a priori
  key-rate plots ("we have to present some a priori estimates"), not measurements of any device.
- Figs. 9-10 and Sec. VII.B key-rate-versus-distance curves and App. B repeater estimates (memory efficiency 0.9, etc.):
  model outputs from assumed parameters; not component metrics.

Missing fab / facility orgs: none (no component rows).
Judgment calls: none beyond the zero-row decision above.
Registry gaps: none.
