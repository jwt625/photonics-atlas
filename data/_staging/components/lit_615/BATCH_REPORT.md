---
batch: lit_615
date: 2026-12-14
papers: lu2019d, shimizu2023a, stolen1982, chen2022j
totals: 10 components, 79 metric rows, 0 attribute rows (no modulator rows)
validation: merge_component_staging.py --dry-run, 0 errors, no warning on this batch's rows
---

# lit_615 batch report

All four cached texts match their source rows (page-1 titles). lu2019d is arXiv v1 (with supplement) of the Optica
paper, chen2022j is arXiv v2 of the Optics Letters paper; the journal versions were not read.

## lit:lu2019d (visible-telecom Kerr OPO, Si3N4 microrings)

- 7 components, 53 metric rows.
  - Design I, RW 1160 nm x H 510 nm: `frequency_converter.other` (thresholds 0.9 / 1.5 / about 2.5 mW, two signal /
    idler pairs, signal peak power off Fig. 3(c)) and `resonator.ring` (Q, linewidth, FSR, coupler geometry).
  - Ring-width siblings RW 1150 nm (pair computed from the printed pump and 178 THz separation) and RW 1140 nm
    (pair read off Fig. 2(b)).
  - Design II, RW 1440 nm x H 600 nm: OPO row (1.3 mW dropped-power threshold, 781.5 / 1484 nm) and ring row (FSR,
    geometry; no Q printed).
  - Pulley-gap series 210 / 220 / 230 nm: `resonator.ring` with the 2.6 x 10^6 intrinsic Q of a typical pump mode.
- Not entered: zero-dispersion wavelength and D curves (simulated, no parameter); suppression ratios 1.31 / 1.38 / 1.45
  (no parameter, assumed Q); 90 % mode overlap (no parameter); Fig. S5 power tuning (signal about 387.8 to 389.8 THz,
  2.46-3.70 mW, p.14) and temperature stability, because the device is not identified; Fig. S4(b) spectra (cross-section
  of the series not stated); close-band pairs of Fig. 2(b). Facet loss is not printed, so no edge-coupler row.
- Printed conflicts (all in notes): design I radius 25 um (Fig. S2(b)) vs 23 um (Fig. 1, p.3); design II ring width
  1440 nm (text, Fig. 4) vs 1460 nm (table); second idler 1187 nm (p.4) vs 1159.2 nm (Fig. 3) for 258.8 THz; FSR about
  1 THz vs about 0.9 THz (Fig. S3); p.3 swaps the pump frequencies of RW 1160 and 1140 nm against Fig. 2(b).
- Fab empty: first-person fabrication, but authors at NIST, University of Maryland, Carnegie Mellon and University of
  Colorado, place not stated (as merged lu2019a). No facility: CNST is named only for the layout software (p.13).

## lit:shimizu2023a (gain saturation of a PPLN OPA, WDM)

- 1 component (`amplifier.parametric`), 8 metric rows: about 10 dB gain, 10-dB-gain bandwidth 42.6 nm (5.3 THz, one
  side), peak gain 11.7 dB (Fig. 3), NF at most 5.1 dB, about 24 dBm saturated output, 1-dB output saturation about
  18 dBm (one channel) and 20 dBm (64 channels) off Fig. 6(d), 8 dBm input at 0.9 dB gain reduction.
- Not entered: SNR, NGMI, PAPR and spectral-broadening results (transmission-system results); 18 dBm input at 4.7 dB
  gain reduction (a distortion tolerance, not a saturation power; in notes); phase-matching centre 1572.89 nm
  (`center_wavelength_nm` is not allowed on amplifiers; in label and conditions); converter row (no conversion
  efficiency printed).
- Platform and fab empty: waveguide stack and maker not stated (as merged shimizu2023 / shimizu2024). All authors are at
  NTT, but there is no fabrication statement.

## lit:stolen1982 (parametric amplification in optical fibers)

- 0 rows. Theory paper: coupled-wave equations, gain bandwidth and a characteristic fiber length, with no measurement
  and no fiber or component of its own. The lengths 59 cm, 280 cm, 142 cm and 7 m (p.7) are estimates for other papers'
  experiments, the silica susceptibilities and dispersion (p.4, p.7) are cited. A pumped-fiber amplifier would also be
  out of scope.
- The PDF pages also carry the end of the preceding article (p.1) and the start of the next one (p.11, glass-waveguide
  beam splitters with 0.34 dB insertion loss). Those values belong to other papers and are not entered.

## lit:chen2022j (quadrature squeezing in TFLN)

- 2 components, 18 metric rows.
  - Single-pass 5 mm PPLN waveguide, `frequency_converter.shg`, `lnoi_rib`: 155 %/W (1574 nm), about 145 %/W (1554.2 nm,
    70 C, inset), 138 %/W (squeezing fit), 600 %/W/cm2, more than 10 % total conversion, phase-matching wavelengths,
    0.5 dB on-chip loss, geometry.
  - Cleaved facet to output lens, `fiber_chip_coupler.edge`: 3.5 dB per facet.
- Not entered: squeezing 0.56 dB, anti-squeezing 0.83 dB, inferred on-chip 3 dB, down-conversion half width above 7 THz
  (no parameter; in component notes); propagation loss in dB/cm (the length covered by the 0.5 dB is not stated);
  detection budget terms (setup); 4100 %/W/cm2 (theory); 1.7 dB facet loss (cited).
- Fab empty: passive process description, no organization named; all authors at University of Arizona.

## Judgment calls for the audit

1. lu2019d design I radius entered as 25 um from the parameter table; 23 um is the alternative.
2. lu2019d thresholds `measured`: the reference plane of the incident pump power is not printed.
3. lu2019d intrinsic Q values `author_estimate` (coupling regime not stated).
4. shimizu2023a 5.3 THz read as one-sided from the 1572.89 nm centre (supported by the guard-band sentence and Fig. 3).
5. shimizu2023a 8 dBm kept as input saturation power although it is at 0.9 dB, not 1 dB, gain reduction.
6. chen2022j kept as one SHG row rather than a second `amplifier.parametric` row, since no gain is printed.
7. chen2022j 138 %/W `measured` as a fit of own data although the paper says "estimated"; the two loss terms are
   `author_estimate` because their separation is not described.

## Missing organizations

None.

## Registry gaps

- `squeezing_db` (measured quadrature squeezing below shot noise, positive dB; detection plane, pump power and sideband
  frequency in condition): chen2022j 0.56 dB (p.2), anti-squeezing 0.83 dB (p.2). Already an open gap.
- Down-conversion (parametric fluorescence) spectral width on frequency converters: chen2022j half width above 7 THz /
  56 nm (p.3).
- `center_wavelength_nm` on amplifiers (phase-matching centre of a parametric amplifier): shimizu2023a 1572.89 nm (p.3).
