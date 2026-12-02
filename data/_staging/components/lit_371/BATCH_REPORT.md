# lit_371 batch report

Date: 2026-12-02. Papers: lit:chen2022f, lit:guo2016c, lit:delhaye2008. Totals: 4 components, 17 metric rows.
Validation: `merge_component_staging.py data/_staging/components/lit_371 --dry-run` -> +4 components, +17 metrics, 0 errors
(the two warnings printed concern merged rows of other papers).

Page-1 identity check: all three cached texts are the listed works.

- chen2022f: Advanced Photonics 4(3) 034003 (2022), title matches.
- guo2016c: arXiv 1511.08112v1 (2015-11-25). Its preprint title "Non-reciprocal nonlinear optic induced transparency and frequency conversion on a chip" differs from the PRL title of the source row ("On-Chip Strong Coupling and Efficient Frequency Conversion between Telecom and Visible Optical Modes"). Same authors, same device and same results (0.14 external efficiency, 0.76 GHz bandwidth). It is kept as the same work (D430 / D433, D845 peng2024 precedent). The batch brief did not flag this paper as a preprint.
- delhaye2008: arXiv 0803.1771v2 (2008-06-24), preprint of PRL 101, 053903, same title. As stated in the brief, values come from the preprint only and the journal version is unread.

## chen2022f (review): 0 components / 0 metrics

- The paper reviews LN photonics: material properties, processing, and devices on bulk LN and thin-film LN.
- Every device value is cited from other works: rule 3, D259 / D408, and the zhu2021 / D793 precedent for reviews.
- Figures 4-26 are all captioned "Adapted from / with permission from Ref. N".
- Figs. 1-3 are illustrations or process schematics.
- Tables 1-6 summarize literature values (material properties, ion in-diffusion, heterogeneous integration, dry etching, EO modulators, nonlinear / quantum devices).
- The authors report no device or measurement of their own.
- Org gaps: none. Registry gaps: none.

## guo2016c: 1 component / 8 metrics

`cmp_lit_guo2016c_aln_ring_sfg` (`frequency_converter.sfg_dfg`, platform `other`, AlN 1 um on oxide on Si):

- Loaded Q of the three TM modes, measured (p.1; p.2 Fig. 1(b)):
  - a: 1.8e5 at 1555.66 nm
  - b: 1.0e5 at 773.46 nm
  - c: 2.6e5 at 1538.28 nm
  - The wavelength-to-mode mapping was checked on the page render and with energy conservation: 1/1555.66 + 1/1538.28 = 1/773.46.
- External photon-number conversion efficiency 14 % (printed 0.14), `derived` (x100, D256), `on_chip`.
- Internal photon-number conversion efficiency 98.8-100 % (printed 0.988 <= eta <= 1), `derived`: model formula applied to the fitted cooperativity 0.97 +/- 0.17.
- Geometry (p.5 Methods): AlN thickness 1000 nm and ring width 1120 nm (`derived`, printed in um); PECVD top cladding 2.5 um (`design_target`).
- Fab: `org_yale_university`. The author contributions say X.G. "designed and fabricated the samples" and all authors are at Yale (D80b).
- Facilities: `org_yale_seas_cleanroom` and `org_yale_institute_for_nanoscience_and_quantum_engineering` (p.5 "Facilities used for device fabrication are supported by ..."; lit:guo2016 precedent).
- Staff thanks are not entered (D72).

Values not entered, and why:

- Geometry not allowed for `frequency_converter` (registry gap, same as lit:guo2016): radius 30 um; IR bus 0.8 um wide with 0.6 um gap; visible wrap-around bus 80 um long, tapered 0.175 -> 0.125 um, with 0.5 um gap (p.5).
- Conversion bandwidth up to 0.76 GHz at 28.5 mW drive (p.5, Fig. 3(c), "linewidth of the frequency conversion spectra"): `bw_3db_ghz` is not allowed for `frequency_converter`, and the width definition is not stated.
- Cooperativity values have no parameter:
  - maximum 0.62 (NOIT)
  - 0.97 +/- 0.17 at 28.5 mW
  - unit-power cooperativity 0.035 +/- 0.001 /mW (NOIT) and 0.034 +/- 0.006 /mW (conversion)
  - |G| = 2pi x 0.72 GHz (p.4-5)
- kappa_b = 2pi x 1.84 GHz and kappa_c = 2pi x 0.46 GHz, called "total loss rate" (p.4). The convention is not stated: kappa_b is about half the full width implied by Qb, and kappa_c does not match half of the Qc width. Not entered as `linewidth_mhz`.
- Non-reciprocity: the NOIT appears only for the co-propagating probe (Fig. 2(b)), and no isolation value is printed. Not entered.
- On-chip IR / visible WDM: used only for routing, with no performance reported. No row.
- Projections at 10x drive photon number (about 70 % efficiency, about 2 GHz bandwidth; p.5): not entered.
- Setup lasers, EDFA and photoreceivers are setup equipment (rule 13).

Judgment calls for the auditor:

1. One `frequency_converter.sfg_dfg` row holds the resonator Qs and geometry, following the lit:guo2016 precedent (same group and ring design). There is no separate `resonator.ring` row. The alternative is D396: a separate ring row, which would also allow radius, bus width and gaps.
2. Subtype `sfg_dfg`: telecom probe (mode c) + telecom drive (mode a) -> visible (mode b) is sum-frequency conversion.
3. The 14 % value is waveguide-referenced (photons into the top bus, out of the bottom bus). The error bar comes from the fiber-to-chip insertion-loss uncertainty, but the IL values used are not printed.
   - Entered as `derived` (fraction x100) with `ref_plane on_chip`.
   - The raghunathan2025 precedent would make it `author_estimate` if the coupling-loss removal is judged not described.
4. The efficiency rows carry wavelength 1538.28 nm (mode c, from Fig. 1(b)) with `wavelength_inferred true`, because the conversion section names the mode, not a wavelength.
5. Drive power: 28.5 mW in the text vs 28.3 mW in the Fig. 3(a) legend. Noted on the row.

Missing orgs: none (Yale University and both Yale facilities are in the registry).

## delhaye2008: 3 components / 9 metrics

The 750 um diameter silica toroid is split into two rows (D396, cross-noted):

- `cmp_lit_delhaye2008_toroid_d750_comb_86ghz` (`laser.comb`), 5 rows:
  - `channel_spacing_ghz` 86, measured (mode spacing; D83b, no pulse characterization)
  - `pump_threshold_mw` 39, measured
  - `pump_threshold_mw` about 32, `simulated` (the authors' evaluation of a cited formula with stated constants, D82a)
  - `rf_linewidth_hz` <= 10 Hz (stabilized beat note, resolution-limited at 10 Hz RBW, p.3)
  - `comb_span_nm` about 19.6 nm, `extracted_from_figure`
    - Read from Fig. 1(b): about 1558.1-1577.7 nm, the lines above the about -20 dBm floor; level not stated.
    - Axis calibrated by the 1560 / 1570 / 1580 nm ticks; reading uncertainty about +/- 0.3 nm per edge.
- `cmp_lit_delhaye2008_toroid_d750` (`resonator.disk`), 3 rows:
  - `q_loaded` about 2e7, `author_estimate`
  - `linewidth_mhz` 10, `author_estimate`
    - Both are stated in one parenthesis with no spectrum, so the origin is not stated (carmon2004 precedent).
    - Wavelength 1570 nm is inferred from the pump of the same toroid.
  - `radius_um` 375, `derived` (D = 750 um halved)
- `cmp_lit_delhaye2008_toroid_comb_400ghz` (`laser.comb`): `channel_spacing_ghz` 400, measured. This "smaller cavity" is used for Fig. 2(b)-(c); its size, Q and pump are not stated.
- Platform `silica`. The toroids are chip-scale on Si, in scope (D411; delhaye2007 precedent).

Values not entered, and why:

- Stability metrology has no parameter:
  - Allan deviation of the mode spacing at 1 s gate: 4e-8 free-running, 7e-13 stabilized (p.3, Fig. 3)
  - out-of-loop beat standard deviation 1.24 Hz at 1 s gate (p.4, Fig. 5)
  - deviation from the expected position: -11 mHz +/- 20 mHz
  - in-loop counter standard deviations: 400 uHz (mode-spacing lock) and 5.7 mHz (pump lock) (Fig. 2 caption)
  - free-running drift about 60 kHz/h (p.3)
- Comb-control coefficients:
  - gamma_p about 20 kHz/mW (pump power)
  - gamma_nu about 650 Hz/MHz (pump frequency) (p.3, Fig. 4(a)-(b))
- Mode-spacing control 3-dB cut-off about 10 kHz, measured (Fig. 4(d)), vs a thermal estimate of 16 kHz (p.4). `bw3db_khz` is allowed only for phase_shifter / switch_fabric.
- Pump-power-induced resonance shift Gamma_p = -46 MHz/mW, measured (p.4). The actuator is optical pump power, not an electrical input, so `tuning_efficiency_pm_per_mw` (D80j) does not apply.
- Fiber-taper coupling efficiency > 95 % (p.2): the sentence cites refs. [17, 18] ("as detailed in prior work"), so it is not entered (rule 3, D80i).
- Generic statements are cited and not entered: combs up to 500 nm span and 1 THz spacing in ref. [9]; Q up to 1e9 in microspheres, refs. [19, 20].
- Initial disk diameter 800 um (a preform) and toroid minor radius about 3 um (used only in an estimate) have no parameter; they are in the notes.
- Setup instruments are not rows (rule 13): ECDL, EDFA, 50 GHz photodiode, harmonic mixer, reference fiber comb, maser.

Missing fab / facility orgs:

- None enterable. The toroid process is described with passive verbs (p.2), so fab is empty (D80b).
- The acknowledgment thanks J. Kotthaus "for access to clean room facilities for sample fabrication" (p.4). No facility or org is named, so facility is empty (delhaye2007 precedent).
- If the org round wants it: the clean room is not identified in the text.

Judgment calls for the auditor:

1. `comb_span_nm` 19.6 read from Fig. 1(b) on the plotted window. All edge lines stay inside the axis window (1555.75-1581 nm).
2. The calculated 32 mW threshold is entered as a `simulated` row next to the measured 39 mW. It could instead go in notes only.
3. Q / linewidth are `author_estimate` (carmon2004 / bino2018 precedent).
4. The 86 GHz FSR is kept only on the comb row, as `channel_spacing_ghz`, not repeated as `fsr_ghz` on the resonator row.

## Registry gaps (skipped value + locator + proposed definition)

1. Nonlinear cooperativity, or unit-power cooperativity (`frequency_converter`, `resonator`). Skipped: guo2016c C max 0.62 (p.4) and 0.97 +/- 0.17 at 28.5 mW (p.5); C/Pa 0.035 +/- 0.001 /mW (p.4).
   - Proposal: `cooperativity` (unit 1, drive power in condition) and `cooperativity_per_mw` (1/mW). Defined as C = |G|^2 / (kappa_b kappa_c) as defined by the paper.
2. Conversion bandwidth of a resonant frequency converter in GHz. Skipped: guo2016c 0.76 GHz (p.5, Fig. 3(c)).
   - Proposal: allow `bw_3db_ghz` / `bw_fwhm_ghz` on `frequency_converter`, with the width definition in condition. This joins the day-217 "phase-matching bandwidths" gap.
3. Ring geometry on `frequency_converter` (`radius_um`, `bus_width_nm`, `gap_nm`). Skipped: guo2016c R 30 um, bus 0.8 um, gaps 0.6 / 0.5 um (p.5). Same gap as lit:guo2016 and bruch2018.
4. Comb stability metrology. Skipped: delhaye2008 Allan deviation 4e-8 / 7e-13 at 1 s (p.3) and out-of-loop beat standard deviation 1.24 Hz (p.4).
   - Proposal: `allan_deviation` (unit 1, gate time and locked / free-running state in condition).
5. Comb-parameter tuning coefficients. Skipped: delhaye2008 gamma_p 20 kHz/mW and gamma_nu 650 Hz/MHz (p.3).
   - Proposal: `rep_rate_tuning_khz_per_mw` on `laser` (mode-spacing change per mW of pump power).
6. Resonance shift per mW of optical pump power (thermal self-heating by absorbed light). Skipped: delhaye2008 Gamma_p -46 MHz/mW (p.4).
   - Proposal: widen `tuning_efficiency_pm_per_mw` to optical pump power (actuator in condition), or add a MHz/mW form.
7. Actuation / control bandwidth of a comb or resonator. Skipped: delhaye2008 3-dB cut-off about 10 kHz (p.4, Fig. 4(d)).
   - Proposal: allow `bw3db_khz` on `laser` / `resonator` with the actuator in condition.
