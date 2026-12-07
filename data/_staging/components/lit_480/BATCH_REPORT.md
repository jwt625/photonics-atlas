# lit_480 batch report (distill, 2026-12-06)

Papers: lit:notaros2022, lit:coratozanarella2023, lit:yanikgonul2019, lit:watts2008. Page-1 titles match the source
rows for all four. Texts not flagged garbled; watts2008 (IEEE copy, institutional stamp) has a poor OCR-like text layer,
so every watts2008 value was read from the page renders `page_01.png`, `page_02.png` and the page-3 embedded image
`img_p03_1.png` (no `page_03.png` render exists). yanikgonul2019 is the arXiv v1 preprint of the JSTQE paper (noted on
every row). No supplements are cached (coratozanarella2023 refers to its Supplement 1; the others have none).

Validation: `uv run --offline python scripts/merge_component_staging.py data/_staging/components/lit_480 --dry-run`
-> +17 components, +103 metrics, +7 attributes, 0 errors (the three warnings name rows of other papers already merged).

Files: `components.csv`, `component_metrics.csv`, and `component_attributes.csv` (categorical facts of the one
modulator row, as the skill requires for modulators).

## Counts

| paper | components | metric rows | attributes |
|---|---|---|---|
| notaros2022 | 9 (7 fabricated, 2 design) | 24 | 0 |
| coratozanarella2023 | 3 | 31 | 0 |
| yanikgonul2019 | 4 (all design) | 37 | 0 |
| watts2008 | 1 | 11 | 7 |
| total | 17 | 103 | 7 |

## notaros2022 (MIT / SUNY Poly, LC phase modulator on SiN at 632.8 nm)

Components (class `phase_shifter.other`, LC precedent iseghem2022 / dutta2025, unless noted):

- `lc_ps_w420_t5` (headline): 41 pi within 4.8 Vpp (measured, p.9 / p.10 / abstract); length 500 um, width 420 nm,
  Si3N4 160 nm, SiO2 gap 10 nm (target after in-house etch), BOX 2 um (design_target).
- `lc_ps_w420_t8`: 41 pi within 7.1 Vpp (measured, p.10); length, width.
- `lc_ps_w295`: 21 pi within 2.8 Vpp (measured, p.9); length, width.
- `lc_ps_w320`, `lc_ps_w370`: end points of the Fig. 5(a) curves, about 26 pi at about 3.2 Vpp and about 36 pi at about
  4.2 Vpp (`extracted_from_figure`, +/- 1 pi, +/- 0.1 Vpp); widths from the legend. Length / trench not stated.
- `lc_ps_fig4`: device of Fig. 4(c), 36 pi within 6 Vpp (measured, p.9), MZI fringe contrast about 22 dB read off
  Fig. 4(c) (`extinction_db`, +/- 2 dB), length 500 um.
- `lc_clad_wg` (`waveguide_platform.straight`): loss of the LC-clad cross-section about 1 dB/mm -> 10 dB/cm `derived`
  (printed 1 dB/mm and 0.001 dB/um), method unspecified ("a suite of loss test structures"), 632.8 nm inferred.
- `lc_ps_sim_gap10`, `lc_ps_sim_gap60` (`row_kind design`): simulated delta n 0.02 / 0.01 (LC index 1.53 -> 1.62,
  TE0, p.3, Fig. 2(a)) and the gap.

Fab / facility: `org_suny_polytechnic_institute` (wafer "fabricated by SUNY Poly", p.4, p.6 Fig. 3 caption) +
`org_mit` (back-end thinning etch, spacer, glass chip, LC injection "done in house at MIT fabrication facilities",
p.5; foundry chip post-processed by the authors -> both fab); facility `org_albany_nanotech` (wafer process "at ...
Albany NanoTech Complex", hossain2026 / piggott2020 precedent). `process_name` = printed process wording with the org.
Design rows: fab empty. INSTEC (glass alignment chip supplier) in notes only.

Not entered / why:
- 2 pi lengths 24.4 / 28 / 47.6 / 34 / 66 um (no registry parameter; in notes).
- LC trench width 5 / 8 um (no registry parameter; in labels / notes).
- Fig. 2 35 nm gap curve (not in the text; a figure read of a third simulated design was not added).
- Response time / bandwidth: not measured (future work, p.10); LC response times in the conclusion are cited works.
- Edge couplers, MMIs, escalator transitions: no values.
- Values from refs [8-36]: cited.

## coratozanarella2023 (Columbia, visible LPCVD SiN loss limits)

Components (`resonator.ring`, platform `sin`):

- `ring_w4_r300` (Si/N 0.82): Fig. 5(b) / p.7 best intrinsic Q and loss at 780 nm (2.07e7, 3.62 dB/m -> 0.0362
  dB/cm), 644 nm (1.51e7, 6.0 dB/m -> 0.060 dB/cm), 532 nm (5.7e6, 0.20 dB/cm), 488 nm (1.05e6, 1.2 dB/cm); TE0,
  `statistic best`, +/- s.d. in notes; process-level sidewall roughness 1.5 nm (`author_estimate`, NPL fit over the
  whole ring set); geometry (width 4 um, R 300 um, SiN 275 nm as deposited, BOX 2 um, LTO 1 um, Pt 100 nm heater).
- `ring_w4_r115` (Si/N 0.82): 461 nm Q_i 5.6e5, 2.4 dB/cm; geometry.
- `ring_w4_r300_sin091` (Si/N 0.91 film, Fig. 1(b) only): Q_i about 1.4e6 (532 nm) and about 4.2e6 (780 nm) from the
  figure labels; geometry.

Basis: intrinsic Q `author_estimate` (D403: the paper designs under-coupled point coupling and measures small
extinctions, but the extraction is in the uncached Supplement 1 section 3 and the regime is not determined from data
in the main text); losses `author_estimate` (computed from Q_i, group index not stated; D76). dB/m values converted to
dB/cm keep `author_estimate` with the printed value in notes (D256a).

Fab / facility: `org_columbia_university` (first-person fabrication p.8, all authors at Columbia, two with second
affiliations; miller2019 / gordillo2019 precedent); facilities `org_advanced_science_research_center_nanofabrication_facility`,
`org_columbia_nano_initiative`, `org_cornell_nanoscale_facility` (p.9 "fabrication was done in part at ...").

Not entered / why:
- TE / TM losses of the other widths (400-2000 nm) and radii (30, 55 um): only plotted in Fig. 2(b) (488 nm) without
  per-point labels readable as identified devices; full data in the uncached Supplement 1 section 4.
- Film absorption coefficients (Fig. 4(a)), optical bandgap 4.63 eV, Urbach slope 5.07 / eV: film properties
  (confinement-corrected), not modal `absorption_loss_db_per_cm`.
- Correlation length 90 nm and power-law exponent 2.3: no registry parameter.
- Fig. 4(c) per-cross-section scattering / absorption losses: model products.
- Ellipsometry n / k of the two films (Fig. 1(a)): curves only, and `refractive_index` is not allowed on resonator.
- Fig. 5(c) comparison points: other works.

## yanikgonul2019 (A*STAR IMRE / IHPC, simulated Si waveguide SPADs at 640 nm)

All rows `row_kind design`, basis `simulated` unless noted; reverse biases stored negative with the printed magnitude
in notes.

- `spad_pin_dw400` (`photodetector.spad`, optimum): saturated PDE 52.4 % at -31.5 V (`quantum_efficiency_pct`,
  condition says PDE per absorbed photon, input coupling excluded), FWHM jitter 10 ps, DCR < 5 cps at 243 K, DCR
  < 4 kcps at 300 K, absorption > 99 % (`absorbed_fraction_pct`, `author_estimate`: origin not stated), geometry
  (16 um, 0.9 um wide, 340 nm, 270 nm etch, 70 nm slab from the Fig. 1 label, BOX / cladding 3 um).
- `spad_pin_dw900`: FWHM 18 ps and FWTM 32 ps at -41 V (Fig. 5(b) labels), DCR < 5 cps (243 K) and < 4 kcps (300 K),
  absorption, geometry.
- `spad_pn_dj400`: saturated PDE 48.4 % at -26.5 V, FWHM jitter 9 ps, DCR 11 kcps (243 K) and 21 kcps (300 K) at
  -31.5 V, absorption, geometry.
- `sin_si_endfire` (`waveguide_platform.transition`, platform `si_sin_multilayer`, alexander2026 precedent): coupling
  efficiency > 90 % (3D FDTD), scope per_component, 640 nm inferred.

Fab / facility: none (simulation; the National Supercomputing Centre is a compute resource, not entered).

Not entered / why:
- Saturation biases 18.5 / 23.7 / 26.5 / 28.2 V (Fig. 2 caption) of the -50 / 100 / 400 nm p-n+ and 300 nm p-i-n+
  designs: no registry parameter for a saturated-PDE bias; the -50 / 100 nm and 300 nm designs have no printed
  performance value, so no rows.
- Fig. 6 saturated PDE / jitter of the other junction displacements and intrinsic widths: plot-only family sweep, not
  read (no printed values; the paper states no clear PDE dependence above 400 nm).
- Simulator-optimization values (Fig. 4, Sec. IV), simulation parameters (Table I): method, not device performance.
- Ref. [17] earlier PDE 45 % and commercial SPAD numbers: cited.

## watts2008 (Sandia, Si microdisk modulator, GFP 2008)

- `microdisk_mod` (`modulator.ring`, platform `soi`): 85 fJ/bit -> 0.085 pJ/bit `derived` (authors' 1/4 x 340 fJ
  TDR-measured switching energy; unit conversion); 10 Gb/s NRZ data result (BER < 1e-12 at 2^15-1, 1e-9 at 2^31-1)
  `measured`; drive 1.8 V generator output (`measured`) and about 3.5 V across the junction (`author_estimate`, origin
  not stated); static ER 8 dB between 0 and -3.5 V (`measured`, 1578 nm inferred); resonance-dip depths about 7.4 dB
  (0 V) and 9.7 dB (-3.5 V) read off Fig. 1(c); tuning efficiency -47.5 pm/V `derived` from the printed -20 GHz shift at
  3.5 V reverse bias (lambda^2 df / c at 1578 nm = 166 pm, / -3.5 V; sign convention as daudlin2025); radius 2 um,
  SOI 250 nm, BOX 3 um (`design_target`).
- Attributes: eo_material silicon_plasma_dispersion, eo_effect plasma_dispersion, integration monolithic (watts2010
  precedent), electrode_type lumped and drive single_ended (`derived`, not named by the paper), modulation_format,
  driver. No vpi_convention / temperature_class rows (no Vpi entered, temperature not stated).

Fab / facility: empty. "All of these devices were fabricated on a CMOS fabrication line using optical lithography"
(p.1) names no org; all authors at Sandia (watts2010 precedent: fab empty). `process_name` empty (generic wording).

Not entered / why:
- 340 fJ measured switching energy (0-to-1 transition) and 230 fJ finite-element prediction: `switching_energy_pj` is
  not allowed for `modulator` (registry gap below).
- Dark current < 100 pA: `dark_current_na` is photodetector-only (registry gap below).
- 10 fJ/bit at 2.5 V "potential" from simulations: design not specified.
- Bandpass switch of Fig. 3 (> 16 dB thru / 20 dB drop extinction, about 2.4 ns switching, 1533 nm, 0 V / 1 V
  (400 uA) forward-bias responses): the text calls it "a fabricated and previously demonstrated [6] structure" and the
  introduction attributes the switch demonstration to ref. [6] (Watts, Trotter, Young, OFC 2008 PDP14, the authors'
  own earlier paper) -> D259 / D408, values only in the component notes. See judgment call 1.
- Insertion loss, Q, bandwidth: not stated.

## Judgment calls for the auditor

1. watts2008 bandpass switch left out under D259 / D408 (structure and switch demonstration attributed to the authors'
   ref. [6]). If the auditor reads Fig. 3(b)-(c) as new data of this paper, a `switch_fabric.other` (or
   `resonator.coupled_rings`) row with thru ER > 16 dB, drop ER 20 dB, switching time about 2.4 ns (1533 nm, p.3) is
   the alternative.
2. watts2008 tuning efficiency entered as a two-point average (-47.5 pm/V, derived) from a frequency shift; the paper
   gives no linearity statement. Alternatively leave it in notes.
3. watts2008 static ER 8 dB `measured` (stated as the extinction the shift provides between the two states, from the
   measured spectra); probe wavelength not printed.
4. notaros2022 Fig. 4 device kept as its own row (36 pi / 6 Vpp matches none of the Fig. 5 devices; width not stated)
   rather than dropped under D159.
5. notaros2022 fab = SUNY Poly + MIT (D440 post-processing), facility Albany NanoTech; "MIT fabrication facilities"
   not mapped to a named facility (MIT.nano / MTL not printed).
6. notaros2022 loss row as a separate `waveguide_platform.straight` component (measured on loss test structures of the
   same cross-section) instead of a metric on the phase-shifter row (`prop_loss_db_per_cm` is not allowed for
   phase_shifter; `excess_prop_loss_db_per_cm` is a different quantity).
7. coratozanarella2023 Q_i and losses `author_estimate` per D403 / D76 although they are the paper's headline
   measured results (extraction in the uncached supplement). Sidewall roughness (process-level fit) placed on the
   R 300 um Si/N 0.82 ring row only.
8. yanikgonul2019 joint DCR bounds (< 5 cps at 243 K, < 4 kcps at 300 K, printed for the 400 and 900 nm p-i-n+ devices
   together) entered on both rows: an upper bound printed for both holds for each (not a "typical" value, D254).
   Absorption > 99 % (stated once for the shared 16 um rib) entered on all three SPAD rows for the same reason.
9. yanikgonul2019 platform `soi_rib` (rib stated) for the SPADs; alexander2026 used `soi` for its slab SPADs.

## Missing fab / facility orgs

None: all orgs used are in the registry. Not entered as orgs: "MIT fabrication facilities" (notaros2022 p.5,
unnamed facility; fab org_mit used), National Supercomputing Centre Singapore (yanikgonul2019 p.7 Acknowledgment,
compute resource).

## Registry gaps

- `switching_energy_pj` for `modulator`: watts2008 340 fJ measured by TDR for a 0-to-1 transition at 3.5 V and 230 fJ
  finite-element prediction (p.2, Fig. 2(a) caption). Proposed: allow `switching_energy_pj` on modulator ("electrical
  energy per state change of a modulator, transition in condition").
- `leakage_current_na` (or allow `dark_current_na`) for `modulator`: watts2008 dark current < 100 pA (p.3). Proposed:
  "reverse-bias leakage current of a junction modulator at the stated bias".
- Phase-shifter length for 2 pi / pi (`l_2pi_um`): notaros2022 24.4 / 28 / 47.6 um measured-derived, 34 / 66 um
  simulated (p.1, p.3, p.9); also iseghem2022 L_pi. Proposed: "length needed for a 2 pi (or pi, in condition) phase
  shift at the stated drive, as printed".
- LC trench / electrode spacing for LC phase shifters: notaros2022 5 / 8 um (p.10). Proposed: allow `electrode_gap_um`
  on phase_shifter.
- Sidewall-roughness correlation length: coratozanarella2023 (90 +/- 10) nm (p.5, Fig. 4(b)). Proposed
  `roughness_correlation_length_nm` (waveguide_platform, resonator).
- SPAD saturated-PDE bias: yanikgonul2019 18.5-31.5 V (Fig. 2 caption, Sec. V). Proposed `saturation_bias_v`
  (photodetector, "bias at which the stated efficiency criterion saturates; criterion in condition").
- SPAD design geometry: intrinsic-region width (400 / 900 nm) and junction displacement (400 nm), yanikgonul2019 p.2.
  Proposed `intrinsic_width_nm`, `junction_offset_nm` (photodetector).
