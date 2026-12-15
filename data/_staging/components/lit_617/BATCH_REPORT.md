# lit_617 batch report

Distilled 2026-12-14. Papers: lit:kim2020a, lit:soda1987, lit:lang1980, lit:verolet2020. Totals: 4 components, 39 metrics, 0 attributes (no modulators).
Validation: `merge_component_staging.py data/_staging/components/lit_617 --dry-run`: 0 errors.
Page-1 titles checked: all four cached texts are the listed papers (kim2020a is arXiv v1 of the Optica review; no correction or erratum). The text layers of the two scans were checked against renders for every value entered; errors found there are in the lang1980 and soda1987 sections.

## lit:kim2020a (review, arXiv v1): 0 rows

- Review of hybrid integration of quantum emitters. All numbers carry references: waveguide losses 2.7 dB/m Si [51], 0.1 dB/m SiN [57], 2.7 and 6 dB/m LiNbO3 [62, 63], about 2 dB/cm III-V [70]; Table 1 emitter-waveguide coupling efficiencies and g2 values; detector figures [169].
- Figs. 5, 7, 8 and 9 show work of cited papers; Fig. 6(a) collects literature values. No device of the review itself.

## lit:soda1987 (JQE 1987): 2 components, 24 metrics

- `pa_dfb_kl1p3` (11 metrics) and `pa_dfb_kl3p6` (13 metrics), laser.dfb, platform inp: the two phase-adjusted DFB designs with their own light-current curves and spectra (Figs. 4 and 5-7).
- Not entered:
  - Single-mode yields (80 % up to 10 mW at kappa L 1.3; 20 % above 10 mW at kappa L 3.6; Fig. 8): no yield parameter. In the component notes.
  - Threshold 17-40 mA and efficiency 0.09-0.16 mW/mA over 79 lasers: pooled over three wafers with different coupling, so not assignable to one design. In both notes.
  - Third wafer (middle marker of Fig. 8, kappa L about 2.3): only yield values, no row.
  - Corrugation depth 280-520 angstrom: depth per wafer not stated. Grating period not printed.
  - Layer thicknesses 0.12 um (Fig. 2): inputs of a calculation, not stated for the fabricated laser.
  - Taper angle 2 deg and 1 um current-blocking layer: no matching parameter; taper in notes.
  - Theory (Figs. 13-21: normalized threshold gain, intensity distribution, optimum kappa L 1.25) is dimensionless. Table I dn/dN values are cited.
- Conflicts in the paper: 20 % yield in the text against about 11 % at the Fig. 8 marker; mode spacing 14 to 16 angstrom called an 11 percent increase (the rounded values give 14 percent).
- Text layer: kappa printed as K, Greek letters and angstrom signs broken; values taken from the renders of p.2-4.
- Fab empty: structure and growth are described in the passive voice ("were grown", "were prepared"); "we developed a new BH structure" is not a fabrication statement. The acknowledgment thanks named colleagues for LPE growth without an organization. All authors at Fujitsu Laboratories (`org_fujitsu_laboratories` exists).

## lit:lang1980 (JQE 1980): 1 component, 6 metrics

- `algaas_fp_laser`, laser.other, platform gaas: the stripe Fabry-Perot diode without the external mirror (wavelength, mode spacing, static tuning with current, threshold, cavity length, stripe-width range).
- Not entered:
  - The external cavity (rod lens, gold mirror, piezo stage): bench bulk optics, out of scope. Its 9.6 mm length, 0.36 angstrom jumps, 3.6 mA undulation period and lower threshold (about 170 mA) are in the notes.
  - Output power: arbitrary units only.
  - 40 K/W thermal resistance and 5.5e-4 /K: cited textbook [16]; the 0.3 angstrom per 5 mA estimate is built on them.
  - Figs. 8-10 (frequency vs index, calculated light-current curves, modulation response with an assumed 2 GHz relaxation oscillation): model with assumed inputs.
  - Gain half width about 50 angstrom: a typical value for semiconductor lasers, not a measurement.
- The paper swaps the two numbers in "Observed lambda and mode separation ... were 2.9 and 8300 angstrom" (p.2, confirmed on the render); entered as 830 nm and 0.29 nm, consistent with Eq. (2) and 9.6 mm = 8 effective lengths (Fig. 5).
- Text layer: micrometer signs read as "pn" / "pm" and the angstrom sign as "A", "a" or "8"; all entered values read from the renders of p.1, p.2, p.3 and p.7.
- Fab empty: no statement on who made the lasers. Authors at Nippon Electric Company, Laser Equipment Development Division (p.1).

## lit:verolet2020 (ECOC 2020): 1 component, 9 metrics

- `vernier_tunable_laser`, laser.tunable, platform other (III-V gain on Si, as the merged duan2014 tunable laser).
- Not entered:
  - Switching time < 4 ns (90 % level) and < 1.8 ns with frequency stabilization, < 1 GHz drift and < 0.5 dB power variation in 1 us: no laser parameter. In the notes.
  - Coherent slot-switching results (BER, OSNR penalty < 1.2 dB, header times 3.5 / 30 ns, 3 / 15 ns transition times): system results with an external modulator.
  - Rings and grating coupler: no own performance value (the ring spacing of about 400 GHz is on the laser row), no rows.
  - Introduction figures for DS-DBR and other lasers: cited.
- Fab empty: "is fabricated with the III-V on silicon heterogeneous integration technology described in [9]", no organization named. `process_name` empty (generic wording). Authors at III-V Lab, Nokia Bell Labs and CEA-Leti (all in the registry).

## Judgment calls

1. soda1987 threshold 22 mA is printed "as low as" but belongs to the laser the caption calls typical, and the tested lasers reach 17 mA: `statistic: typical`, not `best`.
2. soda1987 kappa = printed kappa L / 0.03 cm, `derived` (kappa L was determined from the measured mode spacing; the corrugation depth was also chosen for a designed value).
3. soda1987 TE0 to TE+1 spacing stored as `fsr_nm` (longitudinal-mode spacing); it is a DFB mode spacing, said so in the notes.
4. soda1987 side-mode suppression of the kappa L 3.6 laser is the difference of the two mode-power curves of Fig. 6 at 60 and 133 mA.
5. soda1987 buried-stripe widths stored as `ridge_width_um` (chen2002 precedent).
6. lang1980 threshold about 176 mA is a straight-line extrapolation on Fig. 2, not printed; remove it if too interpretive.
7. lang1980 measurements are treated as one diode (Figs. 2, 3 and 5 share the 9.6 mm setting and the same light-current curve region); Fig. 7 bias of 80-90 mA points to another laser and is only in the notes.
8. verolet2020 ring spacing about 400 GHz: `author_estimate`, origin not stated.

## Missing organizations

None required (no fab or facility entered).

## Registry gaps

- `switching_time_ns` (laser): time between leaving one lasing channel and settling on the next; threshold level and whether frequency settling is included in condition. verolet2020: < 4 ns, < 1.8 ns (p.2).
- `yield_pct` (laser and others; proposed in earlier batches): fraction of tested devices meeting a stated criterion. soda1987: 80 % and 20 % (p.3), Fig. 8 series.
