# Batch lit_573 report

Distilled 2026-12-11. Papers: orieux2016, aoki2006, xu2022b. Totals: 5 components, 30 metric rows, 0 attribute rows.
Validation: `merge_component_staging.py data/_staging/components/lit_573 --dry-run` -> +5 components, +30 metrics,
errors 0 (the 5 warnings printed belong to other merged papers). Page-1 titles of all three cached texts match their
source rows; no correction / erratum; no garbled-text flag. No paper had existing rows in `data/components/`.

## orieux2016 (J. Opt. 2016 review, integrated quantum communications; arXiv 1606.07346v1 cached)

- Components 0 / metrics 0.
- The 23-page review reports no new results of its own: every device, figure and number is attributed to cited work
  (Fig. 1 adapted from refs. [28, 29, 35-37], Fig. 2 from [61], Fig. 3 from [83, 84], Fig. 4 from [85, 86], Fig. 5
  from [47]). First-person sentences are review framing only. Nothing entered.
- Fab / facility orgs: none (no own devices).

## aoki2006 (Nature 2006, single-atom strong coupling to a silica microtoroid; arXiv quant-ph/0606033v2 cached)

- Components 1 / metrics 4.
  - `cmp_lit_aoki2006_silica_microtoroid` (resonator.disk, silica; toroid precedent of carmon2004 / delhaye2008 /
    delhaye2011): loaded linewidth 35.8 MHz (derived, 2 x printed field decay rate kappa/2pi = 17.9 +/- 2.8 MHz;
    Fig. 2 labels the dip full width as 2 kappa); normal-mode splitting 0.0098 GHz (derived, 2h with printed
    h/2pi = 4.9 +/- 1.3 MHz; Fig. 2 labels the splitting 2h); extinction about 23.0 dB (derived from printed
    P_F/P_in ~ 0.005 at critical coupling, p.2); major radius ~22 um (derived from D ~ 44 um; minor diameter ~6 um in
    core_material).
- Wavelength: no wavelength printed for the device; band `nir_below_o` with `wavelength_inferred: true`, reason in
  notes (resonance tuned to the cesium D2 transition named on p.1 and in Appendix C).
- Not entered and why: atom-cavity coupling rates g0/2pi 70 MHz (calculated), g0m/2pi 50 +/- 12 MHz (measured),
  effective 40 MHz (properties of the atom-cavity system, no component parameter); temperature tuning ~3 MHz per mK
  of the chip mount (frequency units; a pm/K conversion needs a wavelength the paper does not print); intracavity
  photon number 0.3, taper-to-detector efficiency 0.70 +/- 0.02, SPCM efficiency / dark counts (operating point and
  setup); Q 4e8 at 1550 nm, Q ~1e8 at 850 nm, ideality > 99.97 % (cited refs. [23, 26, 28]); no Q printed for this
  device and none computed (would need the unprinted wavelength).
- Judgment calls: (1) kappa is stated as a field decay rate and Fig. 2 marks the full dip width as 2 kappa, so the
  stored full width is doubled (white2024 HWHM-doubling precedent). (2) mode_splitting_ghz stores the actual splitting
  2h (Fig. 2 label) rather than the printed rate h; merged backscatter rows (dirani2019, pfeiffer2018a,
  dmitriev2022) store the printed rate. If the coordinator prefers the rate convention, change m2 to 0.0049 GHz.
  (3) Fabricated row; fab empty: "fabricated on Silicon wafers ... by standard lithographic techniques followed by a
  laser-reflow process [22]" names no org (all authors at Caltech, not inferred).
- Fab / facility orgs: none named; acknowledgments list funding only (NSF, DTO, ARO, DARPA, Caltech Lee Center,
  Marsden Fund).
- Registry gaps: (a) thermal tuning in frequency units, skipped value ~3 MHz/mK (p.6 Appendix A), proposed
  `thermal_drift_ghz_per_k` (resonance frequency shift per kelvin, sign as printed, for papers that print no
  wavelength); (b) single-emitter coupling rate g0/2pi (MHz) for cavity-QED resonators, skipped 50 +/- 12 MHz (p.5),
  proposed `emitter_coupling_g_mhz` only if more cavity-QED rows appear (emitter and transition in condition).

## xu2022b (Optics Express 2022, inverse-designed dual-mode 3 dB splitter, 1588-2033 nm, HIT Shenzhen)

- Components 4 / metrics 26. All rows `design` (3D FDTD only, nothing fabricated or measured), platform soi.
  - `cmp_lit_xu2022b_dual_mode_splitter_do` (final digital-optimized structure, 19 rows): excess loss < 0.83 dB for
    TE0 and TE1 over 1588-2033 nm; crosstalk < -22 dB (TE0) / < -23 dB (TE1); +/-10 nm pixel-size tolerance case:
    EL < 1.3 dB and CT < -15.4 dB over 1608-2033 nm, plus `width_tolerance_nm` 10 with that criterion; region
    5.4 x 2.88 um (mmi_length / mmi_width with "not an MMI" notes, chang2018c precedent), footprint 15.552 um2
    (derived), port width 1.2 um, output gap 480 nm (derived from 0.48 um), minimum feature rule 120 nm, pixel pitch
    120 nm, 220 nm Si / 2 um BOX / 0.6 um oxide cladding, 1 input / 2 outputs.
  - `cmp_lit_xu2022b_dual_mode_splitter_at` (intermediate analog-topology structure, 20 nm pixels): EL < 0.36 dB,
    CT < -19.6 dB, 1550-2100 nm; pixel pitch 20 nm.
  - `cmp_lit_xu2022b_dual_mode_splitter_dt` (intermediate digital-topology structure, 120 nm pixels before binary
    search): EL 1.0 dB (`le`) and CT -14.9 dB (`ge` magnitude), 1665-2050 nm; pixel pitch 120 nm.
  - `cmp_lit_xu2022b_dual_mode_splitter_dbs_only` (comparison run of direct binary search alone): EL < 1.5 dB,
    CT < -16.1 dB, 1628-1881 nm.
- Not entered and why: the 445 nm bandwidth as a separate number (it is the 1588-2033 nm range of the EL row; no
  registry parameter for an excess-loss-criterion bandwidth of a splitter); ~0.15 dB lower EL with a 100 nm minimum
  feature (relative change, p.4); 30 / 60 nm air-gap cases ("negligible impact", no number, Fig. 5(c)-(d)); 50:50
  split ratio (by symmetry, no computed value); 72 h / 110 h optimization times (not device properties); Table 1 rows
  of other works.
- Judgment calls: (1) the AT / DT / DBS-only structures are entered as sibling design rows (each has its own printed
  EL / CT and range; liu2020d comparison-design precedent). (2) DT values printed as "increased to 1.0 dB and
  -14.9 dB" are read as worst-case bounds (`le` / `ge`), wording quoted in notes. (3) AT "< 0.36 dB and -19.6 dB" read
  as a bound on both quantities. (4) AT range printed up to 2100 nm while the Fig. 4(a) axis ends at 2.05 um; printed
  range kept, noted.
- Fab / facility orgs: none (design only; funding list only).
- Registry gaps: splitter excess-loss bandwidth under a stated loss criterion (skipped value 445 nm, p.1 / p.6 Table
  1 "This Work"); proposed `il_bw_nm` = full wavelength width over which IL / EL stays below a stated level (level in
  condition), classes splitter, crossing, mode_converter, wdm. Low priority: the value is already the EL row's
  wavelength range.
