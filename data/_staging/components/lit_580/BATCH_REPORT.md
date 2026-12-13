# lit_580 batch report

Batch: lit_580, 1 paper. verified_on 2026-12-12. Totals: 0 components, 0 metric rows.

## lit:kaushal2016

Kaushal and Kaddoum, "Optical Communication in Space: Challenges and Mitigation Techniques", IEEE Communications
Surveys & Tutorials 19(1), 2017 (pp. 57-96 as printed; text.md pages 1-40). Page-1 title matches the source row.
`garbled_text_layer` false, `low_text` false.

Components: 0. Metric rows: 0.

Why no rows: the paper is a survey of free-space optical links (ground-to-satellite, inter-satellite, deep space,
HAP backhaul): atmospheric channel effects, acquisition / tracking / pointing, mitigation techniques (aperture
averaging, diversity, adaptive optics, modulation and coding, TCP-layer methods), OAM multiplexing and backhaul. It
reports no device of its own; every quantitative value is a link / mission figure attributed to a reference.

Values seen and not entered (all cited from earlier work, and none is an integrated or fiber-coupled passive
component in scope):
- Table I (p.5): optical vs RF power and mass for GEO / LEO links, credited to ref. [41].
- Table II (p.6, page render checked): mission lasers, wavelengths, power, telescope size, divergence (SILEX,
  GOLD, ROSA, DOLCE, MOLA, ... MLCD), each row credited to refs. [25]-[66]. Mission laser sources and telescopes are
  free-space terminal hardware, not chip-scale parts.
- Tables III-IV (atmospheric absorption, MODTRAN transmittance, ref. [84]), Table V (turbulence profile models),
  Table VI-VII (modulation schemes, analytic), Table VIII (HAP missions): link / channel data, no components.
- Fig. 4 BER vs SNR (p.11) credited to ref. [120]; Fig. 7 ATP block diagram credited to ref. [85].
- p.28 CAPANINA / STROPEX FELT terminal: APD receiver sensitivity 168 photons per bit and 270 Mbps / 622 Mbps /
  1.25 Gbps rates, credited to ref. [416]; a free-space receiver front end of another work, not entered.
- p.16-17 tracking sensors (CCD, CMOS arrays, quadrant APDs) and p.27 SLM / hologram OAM transmitter: generic
  descriptions with no values.

Missing fab / facility orgs: none (no component rows).

Judgment calls: whole paper treated as a review with no own results (same treatment as earlier review papers with
every data value credited to references). No values the authors present as their own computation were found; the
analytic expressions (Sec. II, IV) give no component performance.

Registry gaps: none.

Stopped on: nothing. Merge dry-run validated on the header-only CSVs.
