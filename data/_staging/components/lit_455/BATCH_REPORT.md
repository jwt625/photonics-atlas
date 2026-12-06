# Batch lit_455 report (2026-12-05)

Papers: lit:zhou2023c, lit:kita2016, lit:shamsansari2022a. Page-1 titles match the source rows (shamsansari2022a: the
cached file is the arXiv v2 preprint 2003.04533, page-1 title "An integrated lithium-niobate electro-optic platform
for spectrally tailored dual-comb spectroscopy", same arXiv id as the source row; the registry title is the
Communications Physics title). No correction-only or wrong-paper file.
Validation: `merge_component_staging.py data/_staging/components/lit_455 --dry-run` -> +9 components, +39 metrics,
+0 attributes, 0 errors (the three duplicate-value warnings are on rows of other batches). No component_attributes.csv
(no modulator rows).

| paper | components | metric rows |
|---|---|---|
| zhou2023c | 0 | 0 |
| kita2016 | 7 | 30 |
| shamsansari2022a | 2 | 9 |

## lit:zhou2023c (eLight review, "Prospects and applications of on-chip lasers")

- 0 rows. Review article ("REVIEW", p.1). Every device value in the text and in Figs. 1-11 is credited to a numbered
  reference ("Adapted with permission from [..]" in the captions); Fig. 12 (p.20) is a conceptual schematic of QD-laser
  WDM / LiDAR chips with no values; no tables. The "In this work" on p.19 describes the cited Feldmann et al. tensor
  core. Nothing presented as new in this paper (rule 3; reviews, as for aspelmeyer2014 / vazimali2022).
- Missing orgs: none needed.

## lit:kita2016 (IEEE JSTQE 2016, invited paper; Tohoku University / The University of Tokyo)

| component | class | metrics |
|---|---|---|
| cmp_lit_kita2016_series_laser | laser.tunable | 11: threshold about 25 mA (25 C), SMSR 35 dB (< 150 mA) and > 30 dB (tuning map), max single-mode output 14.5 mW chip (author_estimate, 6.5 dB fiber-coupling correction of unstated origin), tuning range 55 nm, Ring1 heater range 60 mW, linewidth 55 kHz mean / < 38 kHz (derived, kHz -> Hz), about 90 kHz at about 3 mW (Fig. 12 read), 58 kHz calculated (simulated), R1 2 % (Table I, author_estimate) |
| cmp_lit_kita2016_loop_laser | laser.tunable | 1: max output 38.5 mW (Fig. 24, ref_plane unspecified) |
| cmp_lit_kita2016_ring_filter | resonator.ring | 9: design FSR 501.4 / 471.4 GHz (author_estimate), circumferences 136.4 / 145.0 um, kappa 15 % (author_estimate), Ring2 54.5 mW per 2 pi, footprint 0.8 x 0.6 mm (derived), heater 6 um / 110 nm |
| cmp_lit_kita2016_si_wire | waveguide_platform.straight | 4: ng 4.3 (FEM, simulated), neff 2.23 at 1.59 um (author_estimate), 400 x 220 nm |
| cmp_lit_kita2016_soa_si_butt | chip_chip_coupler.butt | 1: 4.5 dB per_interface, measured |
| cmp_lit_kita2016_loop_mirror | reflector.loop_mirror | 1: R2 85 % (Table I, author_estimate) |
| cmp_lit_kita2016_phase_heater | phase_shifter.thermo_optic | 3: longitudinal-mode phase within 4 pi at 90 mW (author_estimate), heater 6 um / 110 nm |

Fab / facility empty on all rows: no fabrication statement ("fabricated filters", p.4, passive; no acknowledgment of a
facility; funding only). Process not named. Platform: lasers `other` (SOA + Si hybrid, as in the merged
kobayashi2014 / valicourt2017 rows); Si parts `soi`; butt joint empty (double-core SSC cited to ref. [38], second
core material not stated).

Values not entered and why:
- Table I SOA and model parameters (lambda 1.59 um, hv 0.78 eV, nsp 0.2, alpha 3.0, L_SOA 1300 um, ng-SOA 3.4,
  alpha_SOA 20 cm-1): calculation inputs of the gain chip, no SOA row with an own measured performance; L_bus 790.4 um
  no parameter (notes).
- alpha_Si = 0.69 cm-1 (Table I): Eqs. (1)-(2) apply it as exp(-alpha L/4) to the field and exp(-alpha L/2) to the
  power, so field vs power loss (0.69 cm-1 -> 3.0 or 1.5 dB/cm) is ambiguous, origin not stated.
- 6.5 dB SOA-to-lensed-fiber coupling loss (p.5): measurement-path correction of unstated origin, not a component row
  (used only as the condition of the 14.5 mW row).
- Conclusion "spectral linewidth narrower than 60 kHz ... for the almost L-band" (p.11): no measurement vs wavelength
  is shown (Fig. 12 is vs output power, wavelength not stated); reads as a restatement of the 55 / 38 kHz results.
- Design statements: 70 nm tuning-range target (Fig. 4), linewidth < 100 kHz for L_filter > 2.4 mm (Fig. 5, calculated
  design curve), ring radius vs FSR curve (Fig. 4).
- Sec. IV nonlinear analysis: Table II (cited material constants and FEM effective areas), TPA loss < 0.1 dB
  (calculated), index-change threshold +/-2.4e-4, 178 ns calculated self-pulsation period, 44 mW calculated and 31 mW
  estimated (Eq. (21), uses the cited gSOA 13.4 dB [21]) cavity-power thresholds: model results / no parameter.
- Measured intensity noise at 200 mA: 6.2 MHz fundamental, 161 ns period (Fig. 21); multi-mode above 160 mA / 15 mW:
  no parameter (notes on the laser row).
- Mode hop at 45 mW phase-heater power and the 13.1 nm/mW effective-length calibration: notes on the phase-heater row.
- Cited values: > 100 mW and < 100 kHz SHREC lasers [26], gSOA 13.4 dB [21], SiON filter footprint comparison [28].

Judgment calls for the auditor:
1. Invited paper and the earlier-work rule: Sec. II opens with "An external-cavity LD consists of a wavelength-tunable
   filter with double Si ring resonators, as illustrated in Fig. 1 [18]-[20]" (the authors' own 2012-2014 papers,
   none in the corpus). I read that sentence as citing the architecture, while the specific design (136.4 / 145.0 um
   rings, kappa 0.15, 790.4 um bus) is derived in Sec. II and the Sec. III results carry no citation, so the values
   were kept (journal paper presenting its own results). If the auditor treats this invited paper as an invited
   progress review whose device section is introduced by own-paper citations, all kita2016 rows would go.
2. Footprint conflict: abstract and conclusion say the 0.8 x 0.6 mm footprint is "the optical cavity including the
   SOA"; Sec. III says the filter including electrodes, and the Fig. 6 microscope labels (800 um x 600 um) frame the Si
   filter chip only. Entered on the filter row (the figure settles it), with both readings in notes.
3. Design FSR 501.4 / 471.4 GHz vs Eq. (3) with the stated ng 4.3 (about 511 / 481 GHz): kept as printed,
   author_estimate (design value not shown to be computed with ng 4.3), discrepancy in notes.
4. Ring2 "phase of resonant wavelength changed 2 pi by 54.5 mW" entered as tuning_power_mw per FSR, measured
   (read from the Fig. 11 data by the authors).
5. Phase heater: "phase of longitudinal mode was controlled within 4 pi by 90 mW" entered as phase_shift_pi 4,
   author_estimate (phase axis from the model calibration); a separate phase_shifter row next to the loop-mirror
   reflector row (one structure, two classes).
6. Loop-configuration laser 38.5 mW kept measured with ref_plane unspecified (Fig. 24 does not say whether the 6.5 dB
   correction of Fig. 8 applies).
7. Fig. 12 lowest-power point (about 90 kHz at about 3 mW) entered as extracted_from_figure.

Registry gaps: none with a clear definition (self-pulsation frequency of the intensity noise, 6.2 MHz at 200 mA,
p.9 Fig. 21, single value; not proposed).

Missing orgs: none (no fabrication or facility statement).

## lit:shamsansari2022a (arXiv v2 of the Communications Physics paper; Harvard, MPQ, HyperLight)

| component | class | metrics |
|---|---|---|
| cmp_lit_shamsansari2022a_eo_comb | laser.comb | 4: line spacing 10.453 GHz and 10.0 GHz (drive frequencies), 160 lines in the dual-comb spectrum, 162 lines per comb in the two-laser run |
| cmp_lit_shamsansari2022a_racetrack | resonator.ring | 5: loaded Q about 1e6, width 1.3 um, LN 600 nm, BOX 2 um, cladding 1 um |

Fab org_harvard_university, facility org_center_for_nanoscale_systems: "Device Fabrication is performed at the Harvard
University Center for Nanoscale Systems" (p.3 Acknowledgments), stated place (lit:shamsansari2022 / wang2014d
precedent). Platform lnoi_rib (partial etch stated, depth not). Class follows the merged lit:zhang2019b EO comb pair
(laser.comb + resonator.ring).

Values not entered and why:
- Comb spans 1.6 THz (53 cm-1) and 1.7 THz per comb, 6.6 THz separation: printed only in THz / cm-1 (comb_span_nm
  excludes these).
- r33 = 30 pm/V (material value); electrode spacing about 3.3 um from each side (p.1; electrode_gap_um is
  modulator-only, note on the comb row). No modulator row: no Vpi, EO bandwidth, ER or tuning result.
- Mutual coherence time 5 ms (p.2; limited by the two chips on separate optical benches, system-level), dual-comb SNR
  8e5 / 1e5, SNR slopes 0.46-0.54, refresh-rate settings 0.001-0.8 MHz, HITRAN residuals (< 10 %, std 3.4 % / 2 %):
  spectrometer results, no component parameter.
- Equivalent path length (F / 2 pi) L about 10 L (p.2): finesse about 63 would be arithmetic on an order-of-magnitude
  statement; not entered (note on the racetrack row).
- Supplementary Figs. S1-S3 (cross-section, Q fit, setup) are not in the cached arXiv text.

Judgment calls for the auditor:
1. Loaded Q: the text prints "loaded Q" + a missing glyph + "10^6" (p.1, render checked); entered 1e6 with qualifier
   approx, band c_band inferred from the pumps near 193 THz.
2. The racetrack is called "[17]" (Zhang et al. Nature 2019, lit:zhang2019b) for the device concept, but the geometry
   here differs (1.3 um width, 1 um cladding vs 1.4 um / 1.5 um) and the values are this paper's own; kept.
3. Channel spacing rows are the set drive frequencies (basis measured, method direct, as lit:zhang2019b).
4. n_channels 160 counts comb-line pairs resolved by the dual-comb interferometer (condition says so).

Registry gaps: comb span in frequency units (proposed `comb_span_thz`: full spectral extent of a comb printed in THz,
level in condition; value 1.6 THz p.1 Abstract / p.2, 1.7 THz p.2); electrode-to-waveguide spacing for laser.comb /
resonator rows of EO combs (3.3 um, p.1).

Missing orgs: none.
