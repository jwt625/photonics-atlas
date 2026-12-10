# lit_536 batch report (2026-12-09)

Papers: lit:lukashchuk2022, lit:zhang2021i, lit:dong2012a, lit:colace2007. Page-1 titles checked against the source
rows: all four cached texts are the stated papers (dong2012a = "High-speed low-voltage single-drive push-pull silicon
Mach-Zehnder modulators", Opt. Express 20(6), 6163). lukashchuk2022 and zhang2021i are arXiv v2 copies (noted on
every row). Validation: `merge_component_staging.py data/_staging/components/lit_536 --dry-run` -> +20 components,
+102 metrics, +27 attributes, 0 errors, no warnings on this batch.

| paper | components | metrics | attributes |
|---|---|---|---|
| lukashchuk2022 | 6 | 19 | 0 |
| zhang2021i | 3 | 8 | 0 |
| dong2012a | 5 | 52 | 27 |
| colace2007 | 6 | 23 | 0 |

## lukashchuk2022 (Nat. Commun. 2022, arXiv 2101.03952v2)

Rows: two 100 GHz Si3N4 damascene rings (`resonator.ring`, R 228.43 / 227.27 um) and the four soliton combs
(`laser.comb`: 98.90 GHz signal, 99.39 GHz LO, two ~35 GHz combs R 645 / 648 um). Ring and comb of the same physical
device are separate rows with cross-notes (one row per class).

- Entered: FSR 98.9 / 99.35 GHz, kappa_0/2pi 15 MHz, kappa_ex/2pi 130 MHz, loaded linewidth ~150 MHz, D2/2pi
  1.13 MHz (1130 kHz, signal ring only), radius, width 1.5 um, height 0.82 um (p.10 Methods); comb repetition rates
  98.90 / 99.39 GHz (p.2 Fig. 1 caption, p.3), ~35 GHz (p.5, p.10).
- Basis: all Methods resonator values `author_estimate` (no extraction method or fit shown; FSR "results in" from the
  radius). kappa values carry C band `wavelength_inferred` from the pump near 193 THz on Fig. 2(c).
- Not entered: D3/2pi = 576 Hz (no parameter, see gaps); chirp nonlinearity < 5 MHz rms and the linearization
  procedure (cited from ref. 6); channel frequency excursion 1.3-1.8 GHz / 500-950 MHz (FM transduction, system
  value); "3 dB modulation frequency cutoff at least 40 MHz" of the comb FM response (no parameter); ~2 W on-chip
  pump (condition only, not a threshold); comb spectra (Fig. 2(c), axis in THz, no level); all LiDAR system values
  (pixel rates, precision, velocities); double inverse tapers (cited ref. 61, no values).
- Fab / facility: fab org_epfl + org_center_of_micronanotechnology (J. Liu fabricated the samples, author
  contributions p.8; samples fabricated in CMi, acknowledgements p.8), facility CMi. process_name "photonic damascene
  process" (printed, p.10, cited).
- Judgment calls: (1) D2 put on the signal ring only (the paper states it for the cross-section just before the signal
  radius; LO ring "similar cross-section", not entered there); (2) the 35 GHz combs: which radius is signal is not
  stated, so the rows are labelled by radius, each with the printed round 35 GHz (`author_estimate`, approx);
  (3) Methods LO FSR 99.35 GHz vs main-text LO repetition rate 99.39 GHz treated as two quantities, not a conflict.

## zhang2021i (Nat. Nanotechnol. 2021, arXiv 2008.06659v2)

Rows: binary reflective GSST metasurface (`phase_shifter.phase_change`), multi-state GSST metasurface
(`phase_shifter.phase_change`), Huygens' beam deflector (`micro_optics.metalens`, as the shalaginov2021 GSST metalens).
Scope: lithographic chip-scale free-space metasurfaces over an on-chip heater, in scope like the merged metasurface
rows.

- Entered: binary device ER 6.99 dB derived from dR/R "up to 400 %" at 1.43 um (qualifier le, statistic best),
  40 switching cycles (endurance), heater resistance ~20 ohm (200 um aperture devices, Methods p.8); multi-state device
  n_levels 10 (Fig. 4(b): amorphous + 10.5-11.3 V), GSST thickness 250 nm, meta-atom width 630 nm (design);
  deflector efficiencies 24.8 % (0th order, crystalline) and 8.3 % (+1 order, amorphous) at 1550 nm, TE/TM both.
- Not entered: absolute reflectance contrast 40 % at 1.49 um and cycle-to-cycle variation 3.5 % (no parameter);
  resonance tuning 1190-1680 nm (no tuning-range parameter for phase_shifter, see gaps); switching contrast ratio
  8.6 dB measured / 14.0 dB simulated and 32 deg design deflection angle (no micro_optics parameter; same treatment as
  shalaginov2021); simulated heater temperatures (550-630 K, 1020 K, 4 K uniformity); crystalline fractions (EMT fit);
  pulse amplitudes / durations (notes); switching energy not printed (not computed from V^2/R t); period p 800 nm and
  s 200 nm (no period parameter for phase_shifter; s not defined in text). Supplement (meta-atom dimensions of the
  binary and deflector devices) not in this copy.
- Fab / facility: fab org_mit (Y.Z. and J.L. fabricated, author contributions p.9, both MIT DMSE); facility
  org_mit_microsystems_technology_laboratory + org_center_for_nanoscale_systems (fabrication facility support) +
  org_materials_research_laboratory_at_mit (characterization facility support), p.9. Silicon Quest International =
  wafer supplier (note only). Lincoln Laboratory co-authors measured the multi-state devices (not fab).
- Judgment calls: (1) class choice: phase_shifter.phase_change for the two amplitude / resonance devices (PCM
  actuator family, amplitude-only PCM precedent), micro_optics.metalens for the deflector (GSST metalens precedent);
  an auditor may prefer free_space_emitter.metasurface or switch_fabric.other for the deflector; (2) the 200 um
  aperture / 20 ohm Methods statement attributed to the Fig. 3 binary device (the Methods paragraph describes its
  Raman / FTIR characterization); (3) "up to 400 %" stored as le + best.

## dong2012a (Opt. Express 20, 6163, 2012)

Rows: three single-drive push-pull Si depletion MZMs (`modulator.mzm`, 2 / 4 / 6 mm phase shifters, each a sibling
design with its own results), the doped pn rib phase-shifter waveguide (`waveguide_platform.straight`, 12 dB/cm), the
MMI 3-dB coupler (`splitter.mmi`). No EO-atlas row exists for this paper (no host device ids).

- Per MZM: dc Vpi (12 / 5.2 / 3.1 V), VpiL (2.4 / 2.08 / 1.86 V cm, Table 1, measured as printed), on-chip IL
  (4.1 / 6.6 / 9.0 dB, scope de_embedded, normalized to a reference waveguide), static dc ER (20 / 16 / 12.5 dB),
  FSR ~14.5 nm (author_estimate), data rates and eye ER (6 mm: 20 and 30 Gb/s, 10 / 8.5 dB, 3.5 Vpp; 4 mm: 30 and
  40 Gb/s, 6 dB at 40 Gb/s; 2 mm: 40 and 50 Gb/s, 4.7 dB at 50 Gb/s), drive swing, EO bandwidth > 20 GHz (6 mm only,
  bias > 2 V, analyzer limit), geometry (length, 0.5 um rib, 90 nm slab, 220 nm Si, 3 um BOX, 2 um Al, 60 um strips).
- Attributes: eo_material silicon_plasma_dispersion, eo_effect plasma_dispersion, integration monolithic,
  electrode_type tw_cps, drive series_push_pull, vpi_convention mzm_series_push_pull, electrode_metal, substrate,
  modulation_format.
- Not entered: junction capacitance 0.3-0.4 fF/um and doping-related values cited from ref. 26; doping ~5e17 cm-3
  (no parameter); Table 1 values of other works; EO response at 0 / 1 V bias (curves only in Fig. 4(a), not read);
  0.2 V forward-diode drop (note); 40 um arm-length difference (note).
- Fab: org_astar_ime as borderline fab (thanks to two named IME staff "on fabrication", p.7; "a CMOS-compatible fab"
  with no org named, p.3) with a note; process_name empty (only generic "CMOS-compatible fab, 248 nm DUV"). No
  facility.
- Judgment calls: (1) IME fab from staff thanks (borderline rule) - auditor to confirm; (2) MMI excess loss 0.9 dB
  `author_estimate`: the 1.8 dB for two MMIs is the zero-length intercept of a fit extrapolated beyond the 2-6 mm data,
  halved assuming equal couplers; (3) 12 dB/cm propagation loss `measured` (slope inside the data range); (4) EO
  bandwidth bias left empty (the dc bias is across the series diode pair, not a junction voltage); (5) Vpi / ER / data
  rows carry C band `wavelength_inferred` (spectra 1530-1565 nm), IL rows 1550 nm ("around 1550 nm" stated).

## colace2007 (IEEE PTL 19, 1813, 2007)

Rows: one set row (`photodetector.vertical`, all 20 samples / unnamed typical devices) and five per-size rows (20, 30,
40, 60, 80 um square mesas). Platform `other` (normal-incidence Ge-on-Si mesa, as huang2006a).

- Set row: dark-current density 1-2 mA/cm2 at -1 V (20 samples), 1.7 mA/cm2 fit slope (bias -1 V by text context,
  note), series resistance 9-200 ohm, responsivity 0.15-0.20 A/W at 1550 nm, ~0.3 A/W in the second window (O band),
  0.01 A/W at 1700 nm (derived from 10 mA/W), saturation > 3.0 dBm (linear to 2 mW at 0 V and -1 V; derived),
  intrinsic Ge 1000 nm.
- Per-size rows: 20 um: dark current ~7 nA at -1 V (measured, printed); 30 / 40 / 60 / 80 um: capacitance at -1 V
  read from Fig. 2 (~140 / 220 / 520 / 920 fF, +/- 20 fF, extracted_from_figure); width and thickness design.
- Not entered: parallel resistance up to 100 Mohm, > 20 Mohm for 0-2 V (no parameter, see gaps); RC cutoff "beyond
  10 GHz" (calculated electrical limit, not a bandwidth); per-size dark currents of Fig. 1(b) (bias not printed in the
  caption; the 20 um value is printed); responsivity curves of individual devices (not identified).
- Fab: empty. "We designed and fabricated" (p.3) spans Roma Tre University and AdvanceSis Ltd. authors with no
  contribution statement; AdvanceSis staff thanked for help with the samples (p.3).
- Judgment calls: (1) set row plus per-size rows (set-wide statistics are not attributable to one size);
  (2) the paper says "mesa diameters" but gives square areas (20 x 20 um2) and side lengths L; absorber_width_um =
  side length; (3) saturation bound from the linearity range.

## Missing organizations (not in organizations.csv / org_aliases.csv)

- "AdvanceSis Ltd." (UK; co-author affiliation p.1 and acknowledgment p.3, lit:colace2007): candidate fab
  (borderline: staff thanked for help with the samples; co-authors' company). Fab left empty in any case (two-org
  first-person statement).

All other orgs resolved: org_epfl, org_center_of_micronanotechnology, org_mit,
org_mit_microsystems_technology_laboratory, org_center_for_nanoscale_systems, org_materials_research_laboratory_at_mit,
org_astar_ime ("Institute of Microelectronics, Singapore").

## Registry gaps (skipped values, proposed definitions)

1. `d3_hz` (resonator, laser): third-order integrated dispersion D3/2pi, Hz, sign as printed. Skipped: 576 Hz,
   lukashchuk2022 p.10 Methods.
2. `tuning_range_nm` widened to phase_shifter (or a `resonance_tuning_range_nm` for free-space PCM metasurfaces):
   wavelength span over which an actuated resonance is moved. Skipped: 1190-1680 nm (490 nm), zhang2021i p.6, Fig. 4(b).
3. `reflectance_contrast_pct` (phase_shifter, micro_optics, modulator.free_space): absolute reflectance difference
   between two states at a stated wavelength, percentage points. Skipped: 40 % at 1.49 um, zhang2021i p.5.
4. `switching_contrast_db` for reconfigurable metasurface optics (micro_optics, free_space_emitter): ratio of the
   wanted to unwanted order / focus powers across the two states, positive dB. Skipped: 8.6 dB measured, 14.0 dB
   simulated, zhang2021i p.7 (shalaginov2021 has the same gap).
5. `deflection_angle_deg` for micro_optics metasurface deflectors: design or measured angle of the deflected order
   from the surface normal. Skipped: 32 deg (design), zhang2021i p.6.
6. `shunt_resistance_ohm` (photodetector): parallel (shunt) resistance from the reverse-bias I-V slope, bias range in
   condition. Skipped: up to 100 Mohm, > 20 Mohm for 0-2 V reverse, colace2007 p.2.
7. Comb FM transduction bandwidth (laser.comb): 3-dB modulation frequency of the pump frequency modulation reproduced
   by the comb. Skipped: >= 40 MHz, lukashchuk2022 p.10.
