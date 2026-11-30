# lit_348 batch report

Distilled 2026-11-29. Papers: lit:puttnam2021, lit:orcutt2012, lit:chang2018d, lit:wang2015b, lit:li2012a. Dry run
`merge_component_staging.py data/_staging/components/lit_348 --dry-run`: +18 components, +95 metrics, 0 errors (the
two warnings it prints are on merged rows of other papers: guo2024a, ni2025b).

| paper | components | metric rows |
|---|---|---|
| puttnam2021 | 0 | 0 |
| orcutt2012 | 9 | 43 |
| chang2018d | 2 | 20 |
| wang2015b | 2 | 13 |
| li2012a | 5 | 19 |

Title check: every cached text.md page 1 matches its source row title. None is a correction or erratum.

## lit:puttnam2021 (Optica review, no own device)

No rows. "Space-division multiplexing for optical fiber communications" (Optica 8(9), 2021) is a review. It
covers SDM fibers (MCF, FMF, coupled-core), spatial multiplexers (fan-in / fan-out, photonic lanterns, MPLC),
DSP, amplifiers and transmission records. Every value it prints is cited to other work (rule 3). Fibers and fiber
amplifiers are also out of scope (D80f / D411). The device mentions on p.4-6 (fused-fiber multiplexers [34,56],
photonic lanterns [85,132], 3D-inscribed fan-outs) all carry citations. Precedents: lit_347 agrell2016, lit_311
winzer2018.

## lit:orcutt2012 (IBM 12SOI 45 nm zero-change electronic-photonic platform)

Rows: 470 nm and 700 nm body-Si waveguides, a polysilicon waveguide, two weakly coupled 20 um loss-extraction rings
(1280 nm and 1550 nm), an 8-channel microring filter bank (`wdm.mrr`), SiGe detector test structures, and two
carrier-injection ring modulators. The modulators carry passive resonance values only (`resonator.ring`, precedent
buf2015).

- Fab `org_ibm`, from p.4 Sec. 2: "fabricated in the standard processing flow of the IBM 12SOI 45 nm SOI-CMOS
  foundry". `process_name` "IBM 12SOI 45 nm SOI-CMOS foundry process (TAPO shuttle run)".
- Post-processing (substrate transfer: XeF2 handle removal, 6H-SiC bonded with NOA 71) was done by the authors
  (p.5 Sec. 3). The authors are at MIT and CU Boulder, and the paper does not say where this was done, so no authors'
  org is added (D154 / D440). A coordinator may list these rows under benchmark `exclude_values` (D933).
- Not entered:
  - Modulator values: 600 Mb/s, 10 dB on-off extinction in the eye, small-signal bandwidth below 1 GHz at 0.9 V
    forward bias (p.9-10, Fig. 7(c)-(e)). These are EO-atlas candidates (rule 2). orcutt2012 is not in the EO atlas
    yet.
  - Grating couplers: no value for one coupler. Only the 10 dB fiber-to-fiber total is printed, and it is entered on
    the filter bank row.
  - Moderately coupled rings: no number. Fig. 4(c)/(d) shows spectra only.
  - Ring gap assignment: the gaps 660 / 600 nm (1280 nm) and 830 / 740 nm (1550 nm) are given as pairs for the
    moderately and weakly coupled rings, and the paper does not say which gap goes with which ring. They are in
    notes only (D159).
  - The ~20 um projected detector length is a projection.
  - The "2-3 dB/cm" state of the art [22,23] and the 2.9 mW full-FSR tuning [28] are cited values.
  - Ring-oscillator delay is electronics.
- Judgment calls:
  - Q_i 227,000 / 112,000 is `author_estimate`. It comes from a coupled-resonator model fit (D403).
  - The ring-derived losses 3.7 / 4.6 dB/cm are `author_estimate` because their Q_i input is `author_estimate`.
    D76 alone would give `derived`. Coordinator check.
  - Polysilicon loss "> 50 dB/cm" is `author_estimate`. The sentence also cites [9] (D80i borderline). Platform is
    `other`, core polysilicon.
  - The ~1% detector efficiency is entered as `quantum_efficiency_pct` 1 approx, `author_estimate`. The paper does
    not state the efficiency type or the wavelength.
  - The 2.6 mW/nm tuning figure is inverted to 384.6 pm/mW (`derived`).
  - One extra row was read from Fig. 4(b): a loss peak of about 9 dB/cm near 1515 nm (`extracted_from_figure`).
- Missing orgs: Kansas City Plant (KCP), with the role of mask aggregation for the shuttle (MPW broker / fab role,
  p.4 Sec. 2). Trusted Access Program Office (TAPO) shuttle run, same role (p.4 Sec. 2). "Trusted Foundry" appears
  only in the funding list (p.11), so it is a program acknowledgement and is not entered.

## lit:chang2018d (subwavelength asymmetric Y-junction mode MUX, HUST)

Rows: a two-mode MUX and a three-mode MUX (`mode_converter.mdm_mux`, `soi`).

- The measured IL and CT are of the MDM links: MUX + bus + DeMUX in Fig. 4, MUX + DeMUX in Fig. 6. Scope is
  `device_total` with the link in `includes`. The abstract quotes them as the device's IL and CT.
- The simulated single-MUX values (IL < 0.47 dB, CT < -24 dB) are `per_component`.
- Normalization to the reference grating coupler is implied by Fig. 4(a) but not stated. Method is `unspecified`.
- Fab: `org_huazhong_university_of_science_and_technology` on both rows.
  - Three-mode MUX: first person, "we designed, fabricated" (p.6; p.8 "We also fabricated").
  - Two-mode MUX: its own sentence is passive. Its fab rests on "a fabrication process identical to the one
    described for the two mode MUX". This is borderline and needs a coordinator check.
  - Author units are the School of Optical and Electrical Information and WNLO, both HUST (D154).
- The TE0 / TE1 range of the three-mode MUX is set to 1530-1590 nm, `wavelength_inferred`. The 60 nm width centred
  at 1560 nm is printed only in the TE2 sentence.
- Not entered:
  - Fabrication-tolerance simulation (p.8 Fig. 7): about 1 dB average IL increase and less than 7 dB CT degradation
    for a +/- 5 nm hole-radius change. This is a hole-radius window, not a width window, so `width_tolerance_nm`
    does not fit. Registry gap below.
  - The effective-medium index 2.38 of the subwavelength structure is excluded by the `effective_index` definition.
  - Pixel pitch 120 nm: `subwavelength_period_nm` is not allowed for `mode_converter`. The pitch is in
    `core_material`.
  - Propagation constants and MCF values are design calculations of a conventional reference Y-junction.
  - The three-mode hole radius is not restated.
- Caption slip: the Fig. 5 caption says "two-mode MUX" but shows the three-mode device. This is noted on the row.

## lit:wang2015b (high-Q z-cut LN microdisk, Nankai / IOP CAS)

Rows: a 39.6 um radius microdisk and a 16-resonator population row (`resonator.disk`, `suspended_lnoi`, as merged
LN microdisks).

- `garbled_text_layer` flags page 5. All Fig. 3 values (Q 7.78e5 at 1540.5 nm; Q1 1.19e6 and Q2 6.87e5 at
  1548.7 nm; mode labels) were read from `figures/page_05.png`. The FSRs and the Fig. 3(c) statistics are in the clean
  caption and body text.
- Fab is empty. The fabrication sentences are passive and the authors are at two orgs. The NANOLN wafer is noted as
  a supplier.
- Judgment calls:
  - The best Q is entered twice. `q_loaded` 1.19e6 is `measured`. `q_intrinsic` approx 1.19e6 is `author_estimate`:
    the authors state that in deep under-coupling the measured Q approximately equals the intrinsic Q (D403).
  - The 16-resonator mean / std (7.82e5 / 2.63e5) go on a separate population row. Their radii are not stated
    (D159 / D165).
  - Fig. 3(a) Q 7.78e5 sits on the 39.6 um row with a note. The text does not name its resonator.
  - The radius 39.6 um is `measured` (fabricated value; the mask radius is 40 um).
- Not entered:
  - EO tuning 3.0 GHz/V versus the calculated effective voltage, and the 0.79 GHz shift for 8 kV (p.6-7, Fig. 4).
    There is no GHz/V parameter, and converting to pm/V would need a wavelength the paper does not print with the
    value. This is an EO-atlas candidate (wang2015b is not in the EO atlas) and a registry gap below.
  - Mode-splitting frequency of the Fig. 3(b) doublet: not printed.
  - Q values of other works: 4.84e5 [10], 1.02e5 [9], 2.6e4 [8], 1e4 [12].

## lit:li2012a (ultralow-loss 300 nm SOI routing waveguides, Oracle / Luxtera)

Rows:
- 3 um multimode rib waveguide, on passive-split wafers and on full-flow wafers.
- 300 nm single-mode waveguide, on passive-split wafers and on full-flow wafers.
- One L-bend with tapers (`waveguide_platform.bend`).

The two process splits are separate rows because their cladding stack differs.

- Passive-split 3 um waveguide: mean 0.026 dB/cm, std 0.0056 dB/cm, median 0.0255 dB/cm and range 0.0133-0.04201
  dB/cm, with n = 68 reticles. The median and range come from the Fig. 3(c) quantile table.
- Full-flow and single-mode ranges were read from the Fig. 3(b) whiskers (`extracted_from_figure`).
- Bend:
  - ~0.01 dB is `author_estimate` (origin not stated).
  - The aggregate of 3-4 dB for 106 L-bends plus 210 tapers is entered as printed (`device_total`). It is not divided
    per bend, because bends and tapers are not separated.
  - `min_bend_radius_um` 15 is derived from the printed maximum curvature of 1/15 um-1.
  - The printed "20 um radius" stays in the label only. The paper does not say whether it is an effective radius,
    so it is not entered as `effective_bend_radius_um`.
- Crosstalk of 113 dB (approx, `simulated`) was read from Fig. 1(c) at 5 um pitch after 10 cm. The text says only
  "negligible".
- Wavelength 1500-1580 nm is inferred from the measured-spectrum axis (TE only).
- Not entered:
  - The 2.8 dB interlayer grating-coupler loss: "We have previously demonstrated ... [7]", cited own earlier work
    (D259).
  - The 400x sidewall intensity ratio and the ~80x loss ratio: no parameter, and the ratio is redundant with the
    entered losses.
  - The crossing values ~0.1 dB / -40 dB [5] are cited.
- Fab is empty: Freescale is missing from the registry. The process name is kept: "Freescale 130nm SOI CMOS
  process". The Luxtera team is thanked for "support on Oracle's Si-photonics tapeout" (p.5). This is treated as
  support and is not a fab org. Coordinator check: D398 would make it a fab org if the coordinator reads this as
  fabrication support.
- Missing org: Freescale (Freescale Semiconductor), fab role. Printed "Freescale's 130nm SOI CMOS process" (p.4
  Sec. 3).

## Registry gaps

1. `ghz_per_v` resonance-frequency tuning rate of a resonator under a Pockels / non-thermal bias. Proposed
   `tuning_efficiency_ghz_per_v` (resonator, wdm, laser): frequency shift per volt as printed, with the voltage
   definition (applied versus calculated effective) in condition. Skipped value: wang2015b 3.0 GHz/V, p.6 Fig. 4(b) /
   p.7. It may belong to the EO atlas instead (rule 2).
2. A hole-radius / feature-size fabrication window for `mode_converter`: the IL / CT change for a +/- x nm feature
   variation. Skipped values: chang2018d about 1 dB average IL increase and < 7 dB CT degradation for +/- 5 nm hole
   radius, p.8 Fig. 7. This could extend `width_tolerance_nm` to hole radius, or use a separate key. It is low
   priority (simulated, average values).

## Missing fab / facility orgs (summary)

| name as printed | role | locator |
|---|---|---|
| Freescale ("Freescale's 130nm SOI CMOS process") | fab | lit:li2012a p.4 Sec. 3 |
| Kansas City Plant (KCP), mask aggregation | fab (MPW aggregation / broker) | lit:orcutt2012 p.4 Sec. 2 |
| Trusted Access Program Office (TAPO) shuttle run | fab (MPW access program / broker) | lit:orcutt2012 p.4 Sec. 2 |
