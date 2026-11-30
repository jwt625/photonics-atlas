# lit_346 batch report

Distilled 2026-11-29. Papers: `lit:estevez2011` (46 pages), `lit:silverstone2013` (5 pages).
Totals: 4 components / 15 metric rows. Validation: `merge_component_staging.py data/_staging/components/lit_346
--dry-run` -> +4 components, +15 metrics, 0 errors (the 2 warnings are pre-existing rows of other batches).

Page-1 title check: both cached texts match their source rows (estevez2011: accepted version of the Laser & Photonics
Reviews review; silverstone2013: arXiv 1304.1490v3 of the Nature Photonics work, same title).

## estevez2011 - 0 components / 0 metrics

Review article ("This review provides an extended overview", p.2). Every device value is attributed to a cited work
(rule 3; D259 / D408 for the authors' own earlier papers): TIR and ARROW MZIs (refs. [41], [43]-[46]), bimodal
waveguide geometry and 2.5e-7 RIU (ref. [61]), microcantilever readout (ref. [186]), rings, photonic crystals, slot
waveguides, commercial instruments (Sec. 4). Empty patch precedents: D781, D793.

Values not entered:
- p.13 Sec. 3.1: bimodal-waveguide immunosensing 30 pg/mL "(Lechuga et al., unpublished results)": an analyte
  concentration detection limit, no registry parameter and no component metric; the device geometry next to it is
  cited from ref. [61].
- Table 1 (LOD comparison, p.7) and Figures 1-9 are not in this accepted-version text (only the abstract figure and
  author photos are embedded; page renders p.8 / p.24 are text pages); the table compiles cited works in any case.
- Bulk sensitivities (nm/RIU), Q factors and LODs throughout Sec. 3 are cited values (rule 3).

Missing orgs: none (no rows). Registry gaps: none.

## silverstone2013 - 4 components / 15 metrics

arXiv preprint text of the listed journal work: kept, note on every component row (D433).

| component | class | metrics |
|---|---|---|
| `si_wire` | waveguide_platform.straight | prop loss 4.1 dB/cm (cut-back, measured), width 470 nm, core 220 nm, BOX 3 um (Fig. 1(c) label, derived) |
| `ssc` | fiber_chip_coupler.edge | combined MMI + facet loss 7.3 dB (scope unspecified, author_estimate), taper 300 um, tip 200 nm, overlay 4 x 4 um, core 220 nm |
| `mmi_2x2` | splitter.mmi | split ratio about 50 % (author_estimate), 2 inputs / 2 outputs |
| `to_heater` | phase_shifter.thermo_optic | phase shift >= 2 pi (Fig. 2(b) axis, extracted_from_figure), heater resistance 63.9 ohm at full drive (derived) |

Judgment calls:
- 4.1 dB/cm `measured`: cut-back test structures on the same wafer; the paper's word "estimate" quoted in notes
  (skill rule 4). Wavelength not stated with it: C-band inferred (1549.6 nm pump, channels within 9.6 nm).
- 7.3 dB "combined MMI and facet loss" (p.4) entered on the SSC row with `includes` = MMI loss, scope `unspecified`
  (number of facets / MMIs in the figure not stated), `author_estimate` (calculation and off-chip terms not shown).
  Alternative: D159-style note only (the paper cannot separate the two components). Combined-path precedent:
  hu2026a rows with `includes`.
- BOX 3 um from the Fig. 1(c) label "3000" (no unit printed; nm by the adjacent 220 nm / 470 labels), `derived`.
- MMI "reflectivity ~50 %" -> `split_ratio_pct` 50 approx `author_estimate` (origin not stated; port not specified).
- Phase shifter: `phase_shift_pi` 2 with qualifier `ge` from the Fig. 2(b) phase axis (pi/2 to 5pi/2, data across
  the span). Heater resistance 2.3 V / 36 mA = 63.9 ohm `derived` (hot resistance at the stated maximum load). The
  maximum electrical power (2.3 V x 36 mA = 82.8 mW) is not entered as `tuning_power_mw`: the phase range at that
  power is not printed (note only). "Fuse voltages around 2.7 V" of similar devices: other devices, note only.
- Platform `soi_strip` on the waveguide and heater rows (Fig. 1(c) strip cross-section, D824); `soi` on the MMI and
  SSC rows (cross-section not shown; polymer-overlay SSC precedents roelkens2005 / shoji2002).
- Spiral SFWM sources (2 x 5.2 mm): no row (photon-pair metrics only; same cross-section as `si_wire`, noted there).

Values not entered:
- Photon-pair source: brightness 2.7 +/- 0.4 and 2.5 +/- 0.6 kHz/nm/mW2, CAR 290 / 45 (p.4), spurious-pair ratios
  2.5 % / 2.1 % and the length ratio 2.0 % (p.3): no registry parameter (deferred photon-pair list, D250 / D813).
- Bright-light MZI visibility 99.6 +/- 0.3 % / 99.9 +/- 0.2 % (Fig. 2(b)) and quantum visibilities (Fig. 2(c)-(e),
  p.3-4): no registry parameter; not converted to an extinction ratio (the conversion is unbounded at 99.9 +/- 0.2 %).
- Channel efficiencies -24.2 / -25.5 dB (p.4): system-level paths incl. off-chip filters and detectors.
- Setup equipment (rule 13): SNSPDs (8 % efficiency, 1 kHz dark counts, 650 ps gate), off-chip WDMs, 50 dB pump
  filter, fibre beamsplitter (R = 50.2 %), EDFA, lensed fibres (2.5 um beam waist, kept as condition on the SSC row).

Orgs:
- Fab `org_toshiba` on all 4 rows: author contributions (p.5) name the five fabricating authors, all at "Corporate
  Research & Development Center, Toshiba Corporation" (p.1 affiliation 2). Missing alias / sub-unit (fab, lit:silverstone2013
  p.5 author contributions + p.1 affiliation): "Corporate Research & Development Center, Toshiba Corporation" and
  "Toshiba Corporation" -> `org_toshiba` (no alias rows exist for org_toshiba).
- Facility: none stated.

Registry gaps (proposals):
- `fringe_visibility_pct` (splitter / switch_fabric / phase_shifter): classical interferometer fringe visibility
  (Imax - Imin) / (Imax + Imin) as printed, light source and wavelength in condition. Skipped: silverstone2013
  99.6 / 99.9 % (p.2 Fig. 2(b)).
- Photon-pair source metrics (already on the deferred D250 list): pair brightness in Hz/nm/mW2 and CAR. Skipped:
  silverstone2013 2.7 / 2.5 kHz/nm/mW2, CAR 290 / 45 (p.4).
