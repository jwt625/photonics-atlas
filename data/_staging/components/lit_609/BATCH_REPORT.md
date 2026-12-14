# lit_609 batch report

Distilled 2026-12-13. Papers: lit:winzer2017, lit:berglund2022, lit:soref2018, lit:ye2020. Totals: 8 components, 57 metrics, 0 attributes (no modulators).
Validation: `merge_component_staging.py data/_staging/components/lit_609 --dry-run`: +8 components, +57 metrics, 0 errors (the only warnings are about rows already merged from other batches).
Page-1 titles checked: all four cached texts are the listed papers. None of the four is an arXiv preprint (all publisher PDFs).

## lit:winzer2017 (JLT 2017, invited tutorial): 0 rows

- A tutorial on traffic growth, technology scaling and WDM x SDM system targets. No device of its own. The numbers are traffic and scaling trends, fiber Shannon-limit arithmetic (e.g. 0.15 dB/km fiber, cited) and DSP gains cited from ref. [112]. Nothing entered (cited values, forecasts, system targets).

## lit:berglund2022 (Optica 2022, review): 0 rows

- A review of 3D printing for optics (FDM, SLA, inkjet, two-photon). Every device figure is reprinted from cited work ("Reprinted with permission from [N]"). The Fig. 12 print-volume and print-time comparison of commercial printers is an estimate for printer settings, not a component result. Resolution and roughness figures in the abstract are summaries of cited work. Nothing entered.

## lit:ye2020 (JLT 2020): 1 component, 16 metrics

- `cmp_lit_ye2020_swg_adc_3db` splitter.directional_coupler, fabricated, soi_strip (the silicon layer is "etched down", SU-8 clad), fab org_zhejiang_university.
  - Measured: excess loss < 1 dB over 1450-1650 nm, per_component, reference_structure (normalized to straight reference waveguides with the same grating couplers, p.5 Fig. 8(b)).
  - Measured imbalance <= 1.0 dB over 1450-1650 nm (extracted_from_figure, bar-cross difference read off the vector plot Fig. 8(a), +/-0.05 dB).
  - Simulated (3D-FDTD): EL < 0.33 dB over 1400-1700 nm (Fig. 5(b)); imbalance <= 0.85 dB (Fig. 5(a) reading, largest at 1400 nm).
  - Simulated width tolerances: 5 nm (w2 only, split 3 +/- 0.8 dB, EL < 0.35 dB, Fig. 4) and 10 nm (core width, split 3 +/- 1 dB, Fig. 6(b)).
  - Geometry (design_target): Lc 5.25 um, total length 17.25 um (Table I), gap 200 nm, widths 500 / 395 nm, SWG period 220 nm, Si 220 nm, BOX 2 um, SU-8 2 um. SWG taper length 1.32 um is `derived` (6 x 220 nm).
- Not entered:
  - The printed "3 +/- 0.5 dB" (measured) and "3 +/- 0.4 dB" (simulated) splits, which the abstract calls imbalance (< 0.5 / < 0.4 dB). These are per-port deviations from 3 dB (split-deviation reading, as for wang2016a and chen2022a), so the imbalance rows hold the figure-read port difference and the printed values are in the notes.
  - The Table I bandwidth of 200 nm is the measured span, already carried in the wavelength ranges.
  - Duty cycle 0.5: no fill-factor key for splitter.
  - Thickness tolerance (+/-10 nm) and SWG strip-length tolerance (+/-10 nm): no key.
  - SWG teeth lateral length 600 nm and S-bend offsets 1 / 6 um: no key; these are in the notes.
  - Fig. 2 / Fig. 3 design sweeps and Bragg wavelengths (1.19 / 1.29 / 1.38 um for periods of 200 / 220 / 240 nm): band-structure design data, not device performance.
  - The simulated conventional asymmetric coupler (w2 485 nm, Lc 25 um, about 130 nm for 3 +/- 0.4 dB). It has no value that fits a parameter: a bandwidth under a split-deviation criterion has no key. It is not a row and is mentioned in the notes.
  - The grating couplers: no values.
  - Table I rows of other works ([9], [10], [15], [16], [18]): these are cited values.
- Fab: "we also fabricated reference straight waveguides with TE-type grating couplers on the same chip" (p.5) is first person. Both authors are at Zhejiang University, so this follows the chen2015b precedent ("we also fabricated ..."). No facility is named. The acknowledgment lists grants only.

## lit:soref2018 (JLT 2018, theory and simulation paper): 7 design components, 41 metrics

- The abstract says "theoretical modeling and simulation paper". Every row is `row_kind: design` with fab and facility empty, following the arianfard2020 Sagnac-loop interleaver precedent. Performance values are `simulated`. The assumed 1 dB/cm loss is cited ([21]) and named in notes. Geometry is `design_target`.
- Rows:
  - `soi_n6_50ghz` (wdm.interleaver; Table I column 1: 50 GHz output spacing, BW T / D 18.84 / 30.00 GHz, IL T / D 1.02 / 0.22 dB, isolation 28.5 dB, isolation range 16-28.5 dB over 1558-1568 nm with wavelength-dependent coupler coefficients, ng 4.2494).
  - `soi_n6_25ghz` (Table I column 2: 9.27 / 14.59 GHz, 2.01 / 0.42 dB, 29 dB).
  - `soi_n6_200ghz`, `soi_n3_200ghz` and `soi_n3_50ghz`: the Fig. 6 end points printed on p.5 (BW 76.2 / 17 / 4.22 GHz, IL 0.27 / 0.57 / 1.71 dB). The wavelength is C band, inferred.
  - `soi_n6_50ghz_to_switch` (switch_fabric.other): the same modeled device operated as a thermo-optic 1 x 2 comb switch. Crosstalk 30.8 dB at an index change of 0.0025, heater length 150 um. It carries a cross-note.
  - `gos_n2_methane_comb_filter` (wdm.other, platform other: Ge-on-Si 1150 x 850 nm): FSR 301.05 GHz at 3.3 um and ng 4.2895.
- Not entered:
  - 0.5-dB bandwidths (15.30 / 6.91 GHz) and 25-dB bandwidths (35.99 / 18.52 GHz) from Table I. No GHz key exists for wdm at these levels (only bw_0p5db_nm). I did not convert to nm because that needs an assumed wavelength. Registry gap.
  - Passband ripple of about 0.7 dB at 1528 nm and 0.15 dB under random loop errors: no ripple key. Registry gap.
  - Spectral shift of +/-0.125 nm for a +/-10 % loop-circumference error: no key.
  - Comb shift of 0.2 nm for an index change of 0.0025: no shift-per-index key on switch_fabric. delta_neff is only for phase_shifter and modulator.
  - Temperature rises of about 13.44 K and 34.48 K: computed from the material dn/dT, no key.
  - Intermediate Fig. 6 points (only the printed end points are entered).
  - The 100 GHz case named in the conclusions (no values).
  - The Fig. 4 colour-map sweeps.
- The Fig. 11 caption prints W 450 nm and H 250 nm for the Ge-on-Si simulation. This conflicts with the 1150 x 850 nm stated in Sec. VI, Fig. 1(c) and the conclusions. The text values are entered and the conflict is noted.

## Missing fab / facility orgs

- None. ye2020 uses org_zhejiang_university (in the registry). soref2018 has no fabrication.

## Judgment calls for the auditor

1. ye2020 imbalance: the abstract and conclusions print "imbalance < 0.5 dB" (measured) and "< 0.4 dB" (simulated), but the body defines these as a per-port 3 +/- x dB split. I applied the split-deviation reading and entered figure-read bar-cross differences (1.0 dB measured, 0.85 dB simulated). The alternative is to enter the printed 0.5 / 0.4 dB as imbalance_db.
2. ye2020 fab org_zhejiang_university from "we also fabricated reference straight waveguides ... on the same chip" (chen2015b precedent). The main sentence "Our devices were fabricated" is passive.
3. ye2020 width_tolerance_nm rows use the split-deviation criterion as printed ("imbalance less than +/-0.8 / +/-1 dB" = within 3 +/- x dB). Keep or drop.
4. soref2018 unqualified "BW" entered as bw_3db_ghz with "level not stated" (barwicz2006a / chen2009 precedent). Table I prints the 0.5-dB and 25-dB widths separately, so the unqualified BW is a third, unnamed level.
5. soref2018 "channel isolation" entered as crosstalk_db. The alternative is extinction_db.
6. soref2018 switch as a separate switch_fabric.other row (one device, two classes) versus folding the 30.8 dB into the interleaver row.
7. soref2018 methane comb filter class wdm.other (a matched comb filter for sensing, not a WDM device). The alternative is resonator.other. Platform other (Ge-on-Si).
8. soref2018 N = 3 designs kept as separate rows (different coupler coefficients, printed values only at 200 / 50 GHz).

## Registry gaps

- `bw_0p5db_ghz` / a 25-dB width for wdm (soref2018 Table I: 15.30 / 35.99 GHz and 6.91 / 18.52 GHz, p.6). Proposed: "passband width at the stated level in frequency".
- Passband ripple for wdm (soref2018 about 0.7 dB at 1528 nm, p.6). Proposed `passband_ripple_db`: "max-min transmission inside the passband".
- fill_factor for splitter (ye2020 SWG duty cycle 0.5, p.3; also halir2012a).
- Thickness tolerance (ye2020 +/-10 nm, Fig. 6(a), p.4). Proposed `thickness_tolerance_nm`, defined like width_tolerance_nm.
- Imbalance or split-deviation bandwidth for splitters (ye2020 conventional ADC about 130 nm vs SWG > 300 nm for 3 +/- 0.4 dB, p.4). The split_deviation_db parameter proposed earlier would also take the printed 3 +/- 0.5 dB.
- Registry title of lit:soref2018 is truncated ("... and Matched Filteri"). The PDF text layer has the same truncation; the published title ends in "Matched Filtering".
