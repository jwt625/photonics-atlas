# lit_349 batch report (2026-11-29)

Papers: lit:bauters2013a, lit:fandino2016, lit:hosseini2010, lit:krasnokutska2018, lit:stone2018.
Totals: 18 components, 108 metric rows. `merge_component_staging.py --dry-run`: +18 / +108, 0 errors (the two
warnings are pre-existing rows of other batches). Page-1 titles match the source rows for all five papers.
fandino2016 and stone2018 are arXiv preprints of the listed journal works (Nature Photonics 2016, PRL 2018):
kept with a note on every row (D433); journal versions unread.

## bauters2013a (7 components / 45 metrics)

- Rows: ULLW 2.8 um with integration (600 nm upper cladding), ULLW 2.8 um without integration (15 um cladding),
  ULLW 6 um core, bonded Si spiral waveguide (2 um x 500 nm, 78 mm), two Si-to-ULLW taper transitions (wtip 400 / 700
  nm, s-bend test structures, `waveguide_platform.transition`, `si_sin_multilayer`), ULLW facet (1.3 dB per facet).
- Figure reads: Fig. 6(a) / 6(b) losses at 1550 nm and at the minima (+/-0.2 dB/m, converted to dB/cm, D610
  precedent); w700 transition minimum location near 1600-1610 nm from Fig. 12(a) (`wavelength_inferred`).
- Not entered: TM loss 25 dB/cm (cited from the authors' ref. [13], rule 3); simulated added scattering loss ~0.05
  dB/m and Fig. 5 (a contribution, not a device loss); simulated s-bend transmissions 91 % / 10 % and the 2 dB / 9 dB
  / 9.6 dB multimode effects (no fitting parameter); "> 85 % of TE power in the cladding" (simulated, would need
  arithmetic into confinement_factor_pct); taper end widths wend (in condition / notes only).
- Judgment calls: transition losses `derived` + `loss_breakdown` (the authors subtract their own measured Si loss and
  facet loss); 3-dB bandwidths (20 / 100 nm) are of the whole s-bend structure, entered on the transition rows as the
  abstract assigns them to the coupler designs (condition says so); Si spiral platform `soi` (bonded crystalline Si on
  SiO2 over the ULLW die); Fig. 6(b) upper cladding unstated, so the 6 um row carries no cladding (its 2.8 um curve
  reads like the 15 um curve of Fig. 6(a); not used). Text conflicts noted: second taper design printed wtip 600 nm
  (p.7) vs 700 nm (p.8, p.11, Fig. 9); p.4 names the 460 nm thermal oxide t2 while p.3 / p.5 define it as t1.
- Fab / facility: empty on all rows. The ULLW die comes from an unnamed "CMOS foundry" (200 mm, 248 nm stepper, p.3);
  bonding / transfer described with passive verbs (D80b). No facility acknowledged.

## fandino2016 (3 components / 7 metrics)

- Rows: RAMZI filter (`wdm.other`, D-precedent catalalahoz2026), deep-etched InP waveguide (5.5 dB/cm platform
  data, author_estimate), angled SSC (< 1 dB estimated, author_estimate). All fab `org_oclaro`, process_name
  "Oclaro non-insulating InP generic platform, PARADIGM MPW run" (p.9: "manufactured in a non-insulating InP platform
  offered by the company Oclaro").
- FSR: design 20 GHz (author_estimate, "designed to be") and the measured E/O resonant peak near 20 GHz (approx).
- Not entered: MWP filter -3 dB bandwidths 5.5 / 5 / 3 GHz and 5.5 -> 2.5 GHz (system RF response set by the
  laser-filter detuning, not a filter passband); dual-drive MZM SSB suppression ~14 dB at -8 V and its frequency
  dependence (modulator metric, EO-atlas scope, rule 2); tunable DBR laser TL1 frequency shift 0-4 GHz for 0-150 uA
  phase-section current (registry gap, below); 4 rings / MMIs / PDs without quantitative results. The paper states no
  operating wavelength anywhere: loss rows carry `band: unspecified`.
- Missing org (packaging, no component row uses it): "Linkra (Italy)", p.9, role packaging / assembly (not in
  `organizations.csv` / `org_aliases.csv`). PARADIGM is an FP7 programme (not an org role).

## hosseini2010 (3 components / 26 metrics)

- Rows: pulley-coupled Si3N4 microdisks R = 20 um, g = 400 nm, l = 30 um with W = 470 nm (TE1) and W = 390 nm (TE2),
  and the W = 340 nm add-drop disk (TE3); `resonator.disk`, `sin`.
- Measured FSR 1.632 / 1.658 nm; Q label "Q=600k" in both Fig. 6 insets -> q_loaded approx (unqualified label); the
  text calls the TE2 value intrinsic (Qo = 6e5) -> extra q_intrinsic row `author_estimate` (D403: regime from the
  simulated Qc, not the data). Simulated Qc 3.0e6 (TE2) / 1.37e6 (TE3) as q_external `simulated`; TE3 FSR ~1.68 nm read
  off the Fig. 6(c) drop peaks (extracted_from_figure).
- Not entered: Fig. 6 dip depths (vary per resonance); add-drop peak levels (normalization unstated); single-point
  coupled disk of Fig. 3(a) (geometry only: g = 100 nm, W = 400 nm, ~4 um coupling length; no metric); the items in
  the registry gaps below.
- Judgment: printed W values entered as `design_target` although fabricated guides are 90 +/- 10 nm narrower than the
  written patterns (p.3) and the paper does not say which width W denotes (note on every row). Cladding not stated
  (empty).
- Fab / facility: empty ("our current fabrication facility" unnamed; passive fabrication verbs; D80b).

## krasnokutska2018 (3 components / 22 metrics)

- Rows: Z-cut LNOI rib waveguide (0.41 / 0.93 dB/cm TE / TM by Fabry-Perot, D394 `measured`), R = 15 um ring (FSR
  10 / 9.5 nm, Q ~1000, neff 2.00 / 2.05 derived), polished facet pair (15 dB fiber-to-fiber incl. 5 mm propagation;
  2 um lensed-fiber MFD `specification`, D591 precedent from krasnokutska2019).
- Judgment: "neff = lambda^2 / (Lc FSR)" is the group-index expression; stored as printed in `effective_index` with
  a note (auditor may prefer `group_index`). SEM-extracted widths (810 nm / 1 um) and FIB etch / sidewall `measured`.
  Min bend radius ~80 um `simulated` ("numerically estimated").
- Fab `org_rmit_university` (first-person fabrication, all authors at RMIT); facilities Melbourne Centre for
  Nanofabrication, Nanolab at Swinburne, AMMRF (same ids as the merged krasnokutska2019 rows). The ANFF Victorian Node
  is named only as the parent of MCN (not entered separately, as in krasnokutska2019). NanoLN wafer: note only.

## stone2018 (2 components / 8 metrics)

- Rows: silica wedge resonator (`resonator.disk`, `silica`) with linewidth ~1.1 MHz, D2/2pi 14 kHz and finesse
  20,000 (all `author_estimate`: stated model inputs, origin not stated); single-soliton Kerr comb (`laser.comb`):
  repetition rate 21.98 GHz, phase noise at 10 kHz / 100 kHz / 1 MHz read off Fig. 4 (-85 / -107 / -128 dBc/Hz,
  +/-3 dB), comb power ~0.3 mW after pump band-stop (derived from the printed 300 uW).
- Not entered: FSR 22 GHz and Q 180 million (printed with ref. [24], rule 3); Aeff 60 um2 (cited [24]); n2 (material
  constant); fitted coupling efficiency 0.62 (no parameter); Allan deviation < 1e-16 of the stabilized comb
  (system-level); 26 dB sideband ratio and 100 GHz/us scan rate (setup).
- Fab `org_caltech` borderline: the authors thank Caltech researchers "for fabricating the resonator" (p.5; D84b).
  No facility.

## Missing fab / facility orgs

- "Linkra (Italy)", fandino2016 p.9, packaging service (no component row uses it; listed for the org round).
- All other orgs used exist: org_oclaro, org_rmit_university, org_melbourne_centre_for_nanofabrication,
  org_nanolab_at_swinburne_university_of_technology, org_australian_microscopy_and_microanalysis_research_facility,
  org_caltech.

## Registry gaps (skipped value + locator + proposed definition)

1. `width_tolerance_nm` for `resonator`: hosseini2010 3-dB Qc tolerance of the pulley-waveguide width +/-26 / +/-16 /
   +/-14 nm (TE1 / TE2 / TE3, g = 400 nm, l = 30 um, simulated), p.8-p.9 Fig. 5. Proposal: widen the class list.
2. Radial-mode selectivity of a multimode resonator coupler: hosseini2010 "> 20 dB suppression of the other radial
   modes", p.1 Abstract. Proposal: `mode_suppression_db` (resonator): power coupled to the unwanted radial / transverse
   mode families relative to the target mode, positive dB.
3. `refractive_index` for `resonator`: hosseini2010 Si3N4 n ~2.07 at 655 nm (ellipsometry, Cauchy fit), p.4.
4. Static laser frequency tuning in GHz: fandino2016 TL1 shift 0-4 GHz for 0-150 uA phase-section current, p.7
   Fig. 3(c). Proposal: `tuning_range_ghz` (laser) or allow GHz/mA static in a new `tuning_efficiency_ghz_per_ma`.
5. Comb repetition-rate actuation coefficients: stone2018 frep -9.7 kHz/MHz of detuning and -1.53 kHz/mW of launched
   pump power (Fig. 2(b), 2(c), p.3), and resonator thermal tuning 50 MHz/W (p.3). Proposal: `frep_tuning_khz_per_mw`
   (laser) and `thermal_tuning_mhz_per_w` (resonator), sign as printed.
