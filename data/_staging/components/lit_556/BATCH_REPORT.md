# Batch lit_556 report

Distilled 2026-12-10. Papers: nitiss2022, bruch2020, pino2021. Totals: 8 components, 60 metric rows, 0 attribute rows
(no modulators). Validation: `merge_component_staging.py data/_staging/components/lit_556 --dry-run` -> +8 components,
+60 metrics, errors 0 (the 5 warnings are duplicate-value warnings on rows of other, already merged batches).
All three cached texts are the arXiv preprints of the listed journal works (page-1 titles match; nitiss2022 title check
0.88 only from ligatures); kept as instructed, stated in every component note. No correction / erratum, no garbled text
layer. No DOI duplicates of these works elsewhere in `sources.csv`, no existing component rows. Two-column text was
interleaved in places; values were checked on the page renders (nitiss2022 pages 5, 7, 8 and rendered supplement
pages 13 and 19 from `source.pdf` into the scratch folder; bruch2020 pages 4 and 7).

## nitiss2022 (arXiv 2103.10222v1, Nature Photonics 2022)

- Components 6 / metrics 47.
  - `cmp_lit_nitiss2022_ring_146ghz_shg` (frequency_converter.shg, sin, fab LIGENTEC): on-chip CE 51 %/W (Table I,
    SH5, 22.2 dBm pump, measured) plus SH1-SH4 CE 5.6 / 15.9 / 2.4 / 33.1 %/W (Fig. 4(c) labels in /W, derived x100);
    internal CE 3.0e6 %/W (SH1, author_estimate: rests on the FDTD-simulated SH coupling rate); on-chip SH power
    12.5 mW (Table I, see judgment (a)); chi(2) grating periods 90.1 / 80.6 / 70.7 um at 1542.90 / 1549.10 (45 C) /
    1559.35 nm (two-photon imaging, measured).
  - `cmp_lit_nitiss2022_ring_196ghz_shg` (frequency_converter.shg): SH power > 10 mW (text "more than 10 dBm", derived)
    and about 16 mW (Fig. 4(b) highest red point about 12 dBm at about 26.6 dBm pump, extracted_from_figure).
  - `cmp_lit_nitiss2022_sin_ring_r158` (resonator.ring, cross-note to the 146 GHz SHG row): Q_L 0.73e6 at 1542.57 nm
    (Lorentzian fit with 1 GHz sideband calibration) and about 0.75e6 typical over 1540-1561 nm; FSR about 146 GHz
    (author_estimate, origin not stated), 145.7 GHz pump / 131.9 GHz SH4 (simulated); thermal shift 19.49 pm/K at the
    pump (measured, linear fit) and 13.32 pm/K SH1 (author_estimate: measured MZI dn_eff/dT with simulated n_eff);
    kappa_ex/2pi SH1-SH5 0.04 / 0.27 / 2.32 / 28.0 / 433 MHz (FDTD, simulated); R 158 um, 1700 x 500 nm, gap 500 nm
    (design_target).
  - `cmp_lit_nitiss2022_sin_ring_r119` (resonator.ring, cross-note to the 196 GHz SHG row): Q_L about 0.75e6, FSR about
    196 GHz, thermal shift 19.10 / 13.44 pm/K (author_estimate: Supp. Table I mixes calculated and measured values and
    the measurement figure covers only the 146 GHz ring), kappa_ex SH1-SH4 0.02 / 0.13 / 2.08 / 57.7 MHz (simulated),
    R 119 um, 1500 x 400 nm, gap 600 nm.
  - `cmp_lit_nitiss2022_bus_taper_lensed_fiber` (fiber_chip_coupler.edge): input coupling loss 2.4 dB per_facet
    ("estimated", method not stated -> author_estimate), C band inferred from the telecom pump.
  - `cmp_lit_nitiss2022_poled_sin_wg_55mm` (frequency_converter.shg, test_structure, fab empty): chi(2) calibration
    waveguide, fitted-curve peak CE about 0.21 %/W near 1552 nm and QPM wavelength about 1552 nm (Supp. Fig. 6(a),
    extracted_from_figure), period 5.83 um (fit of own CE spectrum, measured), 55 mm, 1800 x 750 nm (unit conversions,
    derived).
- Not entered:
  - 10-dB SH generation bandwidth 605 pm within one pump resonance near 1542.8 nm (p.6, Table I): no bandwidth parameter
    for frequency_converter (registry gap below; judgment (b)).
  - Induced chi(2): 0.031 pm/V in the 146 GHz ring at 1543.10 nm (p.19), Fig. 3(d) values up to about 0.035 pm/V,
    0.082 pm/V and fitted grating length 46 mm in the straight waveguide (p.19): no parameter (registry gap).
  - AOP occurrence statistics (11 / 18 resonances at room temperature, 14 / 18 at 23.7 dBm, Fig. 4(a) probabilities):
    no parameter.
  - Supp. Table I simulated n_eff, dn_eff/dT (incl. the measured 21.9e-6 /K pump and 33.0e-6 /K bus-waveguide values),
    material thermo-optic coefficients (Si3N4 22.8e-6 /K is a simulation-based estimate using a cited SiO2 value),
    nonlinear overlaps Gamma, and the SH2-SH5 thermal shifts (simulated): effective_index would add 11 simulated
    rows of little use; thermo-optic coefficients and overlap have no parameter.
  - Internal CE of SH2-SH5 (Fig. 4(d) labels 13930 / 236 / 266 / 26 /W): only the printed headline value (SH1) entered.
  - Fig. 3(a)-(b) pump-power series (highest pump power not printed); VNA-fitted detunings and loss rates
    (Supp. Fig. 3, fit parameters of one operating point).
  - Table I rows of other works (rule: comparison values cited).
- Fab / facility: LIGENTEC (`org_ligentec`) on the two rings and their bus tapers: "fabricated by LIGENTEC using its
  AN-technology platform" (p.12 Supp. Note 1); process_name "AN-technology platform". Straight poled waveguide: no fab
  statement (left empty). No facility acknowledged (acknowledgment thanks one person for poling help). No missing orgs.

## bruch2020 (arXiv 2004.07708v1, Nature Photonics 2021)

- Components 2 / metrics 13.
  - `cmp_lit_bruch2020_aln_pockels_soliton_comb` (laser.comb, platform other, fab Yale): pump-to-comb efficiency 17 %
    max (MI and soliton, on-chip) and about 15 % saturated (MI); on-chip soliton power about 10 mW (saturated above
    75 mW pump) and MI comb power up to 19 mW; comb / soliton threshold 25 mW on-chip near-visible pump; 46 fs pulse
    width (authors' sech2 calculation from the 6.8 THz bandwidth, derived); 361 GHz common FSR lock in the MI state
    (OSA-limited) as channel_spacing_ghz; soliton centre about 1560 nm.
  - `cmp_lit_bruch2020_aln_ring` (resonator.ring, cross-note to the comb row): IR linewidth about 200 MHz, D2/2pi about
    15 MHz (IR) and about 30 MHz (near-visible), FSR 363 GHz (IR) / 351 GHz (near-visible) as simulation inputs; all
    author_estimate (origin not stated).
- Not entered:
  - 12 mW OPO threshold (p.2, sentence cites the authors' earlier work, ref. [33]); OPO phase-matching bandwidth
    > 180 nm [33] and SHG phase-matching bandwidth about 40 nm [48] (p.12, cited); "optical Q factors near 10^5" (p.6,
    cited [32]).
  - 6.8 THz 3-dB optical bandwidth of the soliton (p.3, p.8): printed only in THz; bw_3db_nm would need a wavelength
    conversion and no GHz / THz width parameter is allowed for laser (registry gap). The 46 fs derived from it is entered.
  - Comb span: the soliton spectrum (Fig. 2(b)(iv)) fills the plotted 1370-1750 nm window with no stated level, so no
    comb_span_nm.
  - Kerr comb thresholds about 40 mW (IR) and about 370 mW (near-visible) (p.6): calculated for a hypothetical Kerr comb,
    not a device result.
  - Soliton generation fidelity (34 of 34 traces, Fig. 4(a)), 42 MHz beat note of state (ii), heater temperatures
    (84-94 C, Supp. Note 2; in the component note), simulation coupling strengths g(2), g(3) and d2 = 20 MHz /
    D2 = 34 MHz model inputs (the printed estimates 15 / 30 MHz are entered).
  - Device geometry (ring radius, width, film thickness, gaps, substrate): not printed in this paper.
- Fab / facility: `org_yale_university` from the author contributions ("A.W.B performed the device fabrication"; Bruch
  is at Yale only). Staff thanked "for assistance in the device fabrication" are not a facility. No missing orgs.

## pino2021 (arXiv preprint of the Nature 2021 paper)

- Components 0 / metrics 0. The paper is a trapped-ion quantum CCD demonstration: a cryogenic surface-electrode ion trap
  (gold DC electrodes, Honeywell microfabrication facility, p.8 Methods), free-space laser beams focused into the gate
  zones (about 17 um diameter, 8.5 mW per two-qubit gate beam), and a PMT array with about 3 % photon collection
  efficiency. None of these is an integrated or fiber-coupled photonic component in scope (free-space optics and the
  imaging / detection chain are setup parts; the trap is an electrode structure). Integrated optics appear only as cited
  outlook (refs. [12, 13, 47]). Same outcome as the merged bruzewicz2019 trapped-ion review.
- Org note (no row needs it): "Honeywell's microfabrication facility in Plymouth, MN" (p.8 Methods) fabricated the trap;
  the registry has `org_honeywell` (aliases incl. Honeywell Aerospace) but no facility org for it.

## Judgment calls

- (a) nitiss2022 12.5 mW on-chip SH power: Table I prints it for "this work" without naming the ring; entered on the
  146 GHz SHG row because 12.5 mW = 11.0 dBm equals the highest 146 GHz point of Fig. 4(b), while the highest 196 GHz
  point reads about 12 dBm (about 16 mW, entered separately as a figure read on the 196 GHz row). The alternative is
  to withhold the 12.5 mW for ambiguous sample identity.
- (b) nitiss2022 605 pm 10-dB SH generation bandwidth not entered; it could be stored as tuning_range_nm (pump
  wavelength span within one resonance over which SH stays within 10 dB, actuator = pump detuning), which the paper
  frames as SH tunability, but that parameter has held thermal / pump tuning ranges, not criterion widths.
- (c) bruch2020 Pockels comb classed `laser.comb` (soliton combs, e.g. guidry2021 / he2019a) rather than
  `frequency_converter.other` (used for OPOs): the paper's metrics are comb metrics (pump-to-comb efficiency, pulse
  width, comb power), which the registry allows only for laser.
- (d) bruch2020 platform `other` with AlN in core_material (the paper names AlN as the guiding material; no AlN enum
  value; bruch2018 / guo2016 precedent). Substrate (sapphire in the authors' other work) not printed, so not written.
- (e) nitiss2022 FSR "~146 GHz" / "~196 GHz" as author_estimate (origin not stated), kept next to the simulated 145.7 GHz.
- (f) bruch2020 361 GHz as channel_spacing_ghz on the comb (the paper calls it an FSR lock of the MI comb, not a
  repetition rate) rather than fsr_ghz on the resonator.

## Registry gaps (proposed)

- `bw_10db_nm` (or a dedicated `shg_bandwidth_nm`) for frequency_converter: full pump-wavelength width over which the
  generated SH stays within the stated level of its maximum (level, pump resonance and pump power in condition).
  Skipped value: nitiss2022 605 pm at 10 dB near 1542.8 nm (p.6; p.8 Table I).
- `chi2_pm_per_v` for frequency_converter: effective / photo-induced second-order susceptibility chi(2) inscribed or
  extracted in the device (method in condition). Skipped values: nitiss2022 0.031 pm/V (ring, p.19), 0.082 pm/V
  (straight waveguide fit, p.19).
- `bw_3db_ghz` (or THz) for laser.comb: 3-dB optical bandwidth of a soliton comb printed in frequency. Skipped value:
  bruch2020 6.8 THz (p.3, p.8).
