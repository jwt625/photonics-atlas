# lit_355 batch report

Distilled 2026-11-30. Papers: lit:langrock2006, lit:pernice2012b, lit:asobe2012, lit:ma2020a. Totals: 16 components,
75 metric rows. Validator: `merge_component_staging.py data/_staging/components/lit_355 --dry-run` -> +16 components,
+75 metrics, 0 errors (the two WARN lines name rows of other batches).

Page-1 titles match the source rows (no erratum, no other paper). pernice2012b is the arXiv preprint 1205.3271 (title
without "and micro-ring resonators") and ma2020a the arXiv v1 preprint 2010.04242 ("Ultra-bright ...") of the listed
journal papers: values from the preprints only, noted on every row.

## lit:langrock2006 (invited review, chi(2) all-optical signal processing in PPLN waveguides, JLT 2006): 0 components, 0 metrics

Review paper; no device of its own is characterized with a traceable value.
- Platform-generic "typical" / "best current" values (rule 1, D812 / D793 precedent): APE eta_nor 0.4 W^-1 cm^-2 and
  0.3-0.4 cm^-1 loss (ref. [27]), RPE eta_nor 1 W^-1 cm^-2 and 0.1-0.2 dB/cm (ref. [30]), best RPE >= 1 W^-1 cm^-2,
  <= 0.1 dB/cm, <= 0.4 dB pigtailing, >= 3.5 %/mW (p.5), mode-mismatch loss < 0.4 dB, mode size 6 x 4.5 um (p.4-5),
  Ti:PPLN and Zn / mechanically defined waveguide values (refs. [39]-[42]), typical 70 nm / 0.2 nm bandwidths for 5 cm
  devices (p.3), GVM 0.35 ps/mm "in a standard RPE PPLN waveguide" (p.11).
- Cited (rule 3, D259 / D408): Fig. 6(a) 41 mm DFG mixer 56 / 78 nm bandwidths (ref. [34]); Fig. 7 multi-channel
  QPM (ref. [45]); 30 dB asymmetric Y-junction mode-filter contrast, Fig. 22 (ref. [83], Fejer group); QGVM structure
  (ref. [84]); all Section III system results (refs. [52]-[81]).
- Fig. 6(b): SHG tuning curve of "a PPLN waveguide device with a 5-cm-long QPM section" (p.5), normalized, peak near
  1530.4 nm: device, waveguide type and maker not identified (D159), no reference given; not entered.
- Balanced mixer (Fig. 21(b), p.10): "proof of principle version ... showed 13-dB rejection of pump and signal" with no
  reference; waveguide technology and dimensions not stated, and frequency_converter has no rejection / extinction
  parameter (registry gap below); not a row.

## lit:pernice2012b (AlN-on-insulator SHG waveguides and microrings, APL 2012; arXiv preprint): 11 components, 44 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_pernice2012b_gc_1550 | fiber_chip_coupler.grating | 3 |
| cmp_lit_pernice2012b_gc_775 | fiber_chip_coupler.grating | 3 |
| cmp_lit_pernice2012b_meander_shg_w845 / _w850 / _w855 / _w860 | frequency_converter.shg | 4 each |
| cmp_lit_pernice2012b_ring_r130_shg | frequency_converter.shg | 6 |
| cmp_lit_pernice2012b_ring_r130_shg_res | resonator.ring | 7 |
| cmp_lit_pernice2012b_ring_r130_g650 | resonator.ring | 4 |
| cmp_lit_pernice2012b_ring_r130_weak | resonator.ring | 2 |
| cmp_lit_pernice2012b_aln_wg | waveguide_platform.straight | 3 |

Values not entered and why:
- chi(2) 4.7 +/- 3 pm/V (model extraction, p.7) and simulated field-enhancement factors 30 / 1.44: no parameter.
- Phase-matching FWHM "on the order of 5nm" (p.5, Fig. 2(b) caption "roughly 5nm"): no acceptance-bandwidth parameter
  for frequency_converter.
- Slope 0.6 of phase-matched wavelength vs waveguide width (Fig. 2(c)): wavelength_sensitivity_width_pm_per_nm not
  allowed for frequency_converter.
- SH count rates (spectrometer, Hz), power-law exponent 1.94 +/- 0.07 (Fig. 3(e)), finesse (formula given, value not
  printed), design phase-matching width ~880 nm (simulation, p.3), 50 um meander bend radius (geometry only, in notes).

Judgment calls:
- Four meander widths as sibling rows (rule 9); phase-matched wavelength per width read off the Fig. 2(c) markers
  (1536.5 / 1539.9 / 1542.5 / 1545.4 nm, +/- 0.2 nm). The printed fit "lambda_pm = 1038 + 0.6*w" does not reproduce
  the plotted points (gives 1545 nm at 845 nm); markers entered, conflict in notes.
- Grating-coupler losses (approximately 13.5 / 11.5 dB) `measured`, scope per_coupler, method unspecified
  (pernice2012 precedent; how they were determined is not described).
- SHG ring: -46 dB -> 0.00251 % and -24.7 dB W^-1 cm^-2 -> 0.339 %/W/cm2 `derived` unit conversions (D33); the
  normalized definition includes the finesse squared (noted). On-chip SH 0.546 uW `derived` (40 nW out x 11.5 dB); the
  40 nW entered `measured` at ref_plane fiber (after the output grating coupler).
- The SHG ring's 140 pm linewidth (Q ~1.1 x 10^4) disagrees with the ~10^5 Q of the Q-measurement rings: kept as
  separate rows (critical 650 nm gap ring; weakly coupled rings); the SHG ring's gap is not stated (D159).
- "up to 200,00" read as 200,000 (`le`), unqualified Q -> q_loaded (both noted).
- 1.7 dB/cm from the ring fit placed on a platform row (`author_estimate`, ring_extraction; which ring not stated,
  group index not stated, D76).
- Platform `other` for AlN on insulator (no enum; bruch2018). Fab empty: passive "our devices are defined using
  electron-beam lithography"; acknowledgment thanks two individuals for fabrication help without an org (D84b needs
  the org). Fig. 3 caption (c)/(d) swapped relative to the panels in the preprint (noted).

Missing orgs: none.

## lit:asobe2012 (CW SH-pumped PPLN PSA with NF below 3 dB, Opt. Express 2012): 2 components, 8 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_asobe2012_ppln_psa_module | amplifier.parametric | 6 |
| cmp_lit_asobe2012_module_input_coupling | fiber_chip_coupler.other | 2 |

Values not entered and why:
- SHG phase-matching bandwidth about 0.2 nm (p.4): no acceptance-bandwidth parameter; the SHG pump module has no
  other value and is not a row.
- De-amplification -11.5 dB (p.5, "in this work [12]": attributed to the authors' earlier paper, rule 3 / D408).
- Signal-ASE beat term 1.2 dB (component of the 1.8 dB NF), expected NF 2.5 dB and 0.5 dB NF degradation (rest on an
  assumed 1.5 dB waveguide loss), waveguide loss ~1.5 dB (assumed / suggested, no length), ASE 10 dB below an EDFA,
  cascaded PSA + EDFA NF 2.9 dB and 1.5 dB lower noise floor (include the setup EDFA, rule 13), EDFA NFs (setup),
  receiver sensitivity -34.3 vs -32.9 dBm (system).

Judgment calls:
- Internal gain 12.6 dB `derived` (= 6.6 external + 5.0 module IL + 1.0 tap coupler, p.5); external 6.69 +/- 0.1 dB
  `measured` at ref_plane fiber (includes the 1.0 dB PLL tap coupler of the setup, noted).
- Both NF 1.8 dB values `derived` (model evaluation with stated assumptions, D80a): OSA method (Eqs. 3-7) and ESA
  method (cascade formula Eq. 9 with an OSA-estimated EDFA NF).
- Module IL 5.0 dB `measured`, method unspecified, scope fiber_to_fiber, wavelength 1537.6 nm inferred (operating
  point). OPA phase-matching bandwidth ~60 nm as gain_bandwidth_nm `author_estimate` (criterion and origin not stated).
- Input coupling eta_in 1.75 dB and ~1.0 dB as a fiber_chip_coupler.other row, both `author_estimate`.
- Platform empty (stack not stated, D422 / abe2025); fab empty (passive "fabricated using a direct bonding and dry
  etching technique [14]", all authors NTT, D80b).

Missing orgs: none.

## lit:ma2020a (Z-cut PPLN microring photon-pair source, PRL 2020; arXiv preprint): 3 components, 23 metrics

| component | class | metrics |
|---|---|---|
| cmp_lit_ma2020a_ppln_ring_shg | frequency_converter.shg | 5 |
| cmp_lit_ma2020a_ppln_ring_r55 | resonator.ring | 16 |
| cmp_lit_ma2020a_tapered_fiber_coupling | fiber_chip_coupler.edge | 2 |

Values not entered and why:
- Photon-pair / heralding metrics (PGR 8.5 / 36.3 MHz at 3.4 / 13.4 uW, brightness 2.7 MHz/uW, CAR 14,682 +/- 4,427
  at 210 nW, CAR 205 +/- 3 at 0.9 MHz, CAR 500-1000 on five channel pairs, g2H(0) 0.008 / 0.007 / 0.097 / 0.005):
  D250 deferred photon-pair parameters.
- SHG temperature bandwidth 1.3 C (Fig. 1(d)) and single-photon nonlinearity ~1.9 x 10^-6: no parameter.
- Pulley "IR (90%) and visible (75%)" coupling (p.2): matches the dip depths, design or measured not stated, not a
  power coupling coefficient.
- Setup values (filters, DWDM, FPC, SNSPD 85 % / 50-100 Hz, 46 ps system resolution, ~10 dB channel loss) and Table I
  rows of other works (rule 3, rule 13).

Judgment calls (auditor please rule):
- Fab `org_city_university_of_new_york` + `org_cornell_university`, facilities ASRC NanoFabrication Facility + Cornell
  NanoScale Facility, from "Device fabrication was performed at ASRC, CUNY and CNF, Cornell" (p.4) read as a stated
  place (D448, hamrouni2024 precedent). Alternative: facilities only, fab empty, as for the "in part" statements of
  ji2017 / mohanty2020 (D832); all authors are at Stevens, whose org is not used (D80b).
- eta_SHG 122,000 %/W and 20 % absolute efficiency `author_estimate`: the paper says "estimated", and the per-facet
  split of the fiber-chip-fiber losses is not stated (an equal split reproduces ~124,000 %/W). `derived` is the
  alternative if equal splitting counts as halving (rule 4).
- Q_0 2.6 / 2.3 x 10^5 `author_estimate` (D403; the over-coupled statement comes from the SHG efficiency, not the
  transmission fit). Dip depths 10.5 / 6.1 dB read off Fig. 1(b)/(c) (`extracted_from_figure`).
- Cavity lifetime ~80 ps as photon_lifetime_ns 0.08 `author_estimate`, IR mode inferred (equals Q_L / omega of the IR
  mode).
- Geometry on the resonator row only, poling period on the SHG row (lu2019b layout); NANOLN wafer in notes only.

Missing orgs: none (ASRC, CNF, CUNY, Cornell are in the registry).

## Registry gaps

| proposed parameter | definition | skipped values (locator) |
|---|---|---|
| `phase_matching_bw_nm` (frequency_converter) | full width of the conversion-efficiency phase-matching curve vs the stated wave's wavelength at the stated level (FWHM / 3 dB), wave and tuning mode in condition | pernice2012b ~5 nm FWHM (p.5, Fig. 2(b)); asobe2012 ~0.2 nm SHG (p.4); carpenter2020 0.28 / 0.18 nm (merged notes) |
| `phase_matching_temperature_bw_k` (frequency_converter) | FWHM of conversion efficiency vs device temperature | ma2020a 1.3 C (p.2, Fig. 1(d)) |
| `wavelength_sensitivity_width_pm_per_nm` widened to frequency_converter | phase-matching wavelength shift per nm of waveguide width | pernice2012b 600 pm/nm (0.6 slope, p.5, Fig. 2(c)) |
| `chi2_pm_per_v` (frequency_converter) | effective second-order susceptibility / d_eff extracted from the device, model in condition | pernice2012b 4.7 +/- 3 pm/V (p.7); bruch2018 6.2 pm/V (merged notes) |
| photon-pair parameters (D250 deferred list) | pair generation rate, brightness per uW, CAR, heralded g2(0) | ma2020a p.1-4, Table I, Fig. 3 |
| `extinction_db` widened to frequency_converter | rejection of pump / signal at the converted-output port of an interferometric mixer | langrock2006 13 dB balanced mixer (p.10; device not otherwise specified) |
