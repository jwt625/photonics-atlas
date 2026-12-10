# lit_539 batch report

Distilled 2026-12-09. Papers: nomura2010, clementi2023, runge2012, barrios2004. Totals: 15 components, 68 metrics,
0 attributes.
Validation: `merge_component_staging.py data/_staging/components/lit_539 --dry-run` -> +15 components, +68 metrics,
+0 attributes, errors 0 (the 5 warnings belong to rows merged earlier, not to this batch).

Page-1 title check: nomura2010 = arXiv 0905.3063 preprint, same title as the registry row (Nature Physics 2010).
clementi2023 = arXiv 2307.00163 v2, same title (Light: Science & Applications 2023). runge2012 = Optics Express 20(26)
B250, title matches. barrios2004 = IEEE PTL 16(2) 506, title matches. None is a correction or another paper.
clementi2023 has `garbled_text_layer` (page 5): only figure labels are garbled there; values were taken from clean
passages and checked on page renders (pages 2-8 rendered into the scratchpad; Fig. 1-4 and Methods read from renders).
barrios2004 has inline math dropped from the text layer: every number (311 / 173 nm, 0.43 / 1 um, 1.553 um,
18.12e-4 cm, 1552.89 nm, 20 mW, 5.4 mA, 8.7e-5 1/K) was read from the page renders. runge2012 and nomura2010 figure
values read from renders / zoomed crops.

## barrios2004 (IEEE PTL 2004, Si tunable Fabry-Perot microcavity) - 4 components / 18 metrics

- `fp_dbr_cavity` (`resonator.photonic_crystal`, soi_rib): `bw_fwhm_nm` 1.54 at about 1553 nm (measured, p.2 Fig. 3);
  `finesse` 11.2 `derived` (paper computes FSR / FWHM, xu2007b-style "corresponding to" arithmetic); `fsr_nm` 17.2
  `derived` (11.2 x 1.54 = 17.25 nm; Fig. 3 peaks at about 1536 / 1553 / 1571 / 1589 nm agree);
  `center_wavelength_nm` ~1553 `derived` (printed 1.553 um); `period_nm` ~311 `design_target`; `length_um` ~20
  `design_target`.
- `fp_pin_thermal_modulator` (`phase_shifter.thermo_optic`, same physical cavity, one row per class): `extinction_db`
  3.28 `derived` from the defined 53 % modulation depth ((P_OFF - P_ON)/P_OFF, so ER = -10 log10(0.47)); `tuning_power_mw`
  20 (I = 5.4 mA) measured; `rise_time_us` 1050 / `fall_time_us` 1190 `derived` (printed 1.05 / 1.19 ms).
- `soi_rib_wg` (`waveguide_platform.straight`): `prop_loss_db_per_cm` 22 TE at about 1553 nm, Fabry-Perot fringe method
  with assumed facet reflectivity 0.3 -> measured (fringe-fit precedent, reflectance in condition), method `direct`;
  geometry: width ~1000 nm, etch depth ~430 nm, Si 1500 nm (all `derived` um -> nm), BOX 1 um, cladding 1 um.
- `polished_facet_lensed_fiber` (`fiber_chip_coupler.edge`): `coupling_efficiency_pct` ~8 measured and 20 simulated (BPM
  overlap), `per_facet`, C band inferred.
- Not entered and why: DBR scattering loss 7 dB (model fitting parameter; per mirror vs total not stated); cavity internal
  loss 0.04 dB (arithmetic on the 22 dB/cm, single pass); lossless-model FWHM 0.33 nm / finesse 57.3 and the 80 %
  modulation depth for a low-scattering device (hypothetical devices); dn_eff/dT +8.7e-5 1/K (no parameter, registry gap);
  trench length ~173 nm (no parameter on resonator; could become a reflector-row fill factor 0.444 if a DBR row is wanted);
  BPM effective index 3.3746 (only an input to the dn_eff estimate); Si thermo-optic coefficient 1.86e-4 (cited, ref. [2]).
- Fab / facility: `org_cornell_nanoscale_facility` as fab and facility on all 4 rows: acknowledgment "The device was
  fabricated at the Cornell NanoScience and Technology Facility (CNF)" (p.3) names the place of fabrication (same
  wording and handling as xu2007b / baehrjones2010; padmaraju2012 instead used org_cornell_university as fab).
- Missing org alias: "Cornell NanoScience and Technology Facility (CNF)" (p.3 Acknowledgment) is not an alias of
  `org_cornell_nanoscale_facility` (aliases cover "Cornell NanoScale Science and Technology Facility" and "Cornell
  Nanofabrication Facility"); facility role (and fab). Proposed alias, printed variant.
- Judgment calls: (1) class split: the electrically driven cavity is a thermo-optic actuator (paper: red shift, ms
  response, no free-carrier effect), so `phase_shifter.thermo_optic` rather than `modulator` (EO / EA class); (2)
  "height of the rib ~0.43 um" entered as `etch_depth_nm` (step height above the slab in a 1.5 um layer); (3) fsr_nm is my
  arithmetic from two printed values; (4) coupling efficiency band inferred (C band; laser 1520-1620 nm).

## nomura2010 (Nature Physics 2010, arXiv copy; single-QD PhC nanocavity laser) - 2 components / 4 metrics

- `l3_phc_nanocavity` (`resonator.photonic_crystal`, platform empty): `q_loaded` ~35000 measured (printed "estimated Q
  ~35,000" from the 6 K PL spectrum; Fig. 2 caption calls it experimentally obtained), wavelength 917.0 nm inferred from
  the Fig. 1(b) cavity peak; `mode_volume_lambda_n3` ~0.7 simulated (FDTD, n = 2.9 named by the paper).
- `sqd_phc_nanolaser` (`laser.other`, platform empty; PhC nanocavity lasers are laser.other in the merged data):
  `pump_threshold_mw` ~9e-5 `derived` (printed about 90 nW irradiated at the sample surface); `center_wavelength_nm`
  916.70 `extracted_from_figure` (Fig. 3(c), highest-pump lasing point, +/- 0.01 nm).
- Not entered and why: g = 68 ueV coupling strength and the 38 ueV cavity decay (whether full or half width not stated;
  ueV units); g2(0) values and > 90 % SQD purity (model comparison); measured linewidths (detection-system broadened,
  p.4); absolute mode volume 0.02 um3 (not converted); pump rates 310 / 652 GHz (model quantities); QD density (material).
- Platform: slab material (GaAs is likely) is not printed anywhere in the paper, so platform is empty and core_material
  says so. Lattice constant / hole radius not printed.
- Fab / facility: none (acknowledgment thanks named individuals for technical support only; no fabrication statement).
- Judgment calls: (1) Q basis `measured` despite the word "estimated" (fit of own PL data); (2) Q wavelength from the
  6 K detuned spectrum (Fig. 1(b)) differs from the lasing point (Fig. 3(c), ~10 K) by about 0.3 nm, as expected from
  temperature tuning; (3) temperature of the threshold measurement put in condition only ("around 10 K").

## runge2012 (Optics Express 2012, monolithic InP coherent receiver) - 3 components / 13 metrics

- `rx_wg_pin_pd` (`photodetector.other`, inp, InP-native waveguide PD): `responsivity_a_per_w` 0.12 C-band chip and
  0.12 L-band chip (fiber-referred through taper and hybrid, n = 4), `dark_current_na` < 1 at -3 V (printed reverse
  3 V), `bw3db_ghz` 56 (n = 4, on chip) and 47.5 (packaged module, differential response of a balanced pair).
- `hybrid90_cband`, `hybrid90_lband` (`splitter.hybrid_90`): `power_uniformity_db` < 0.75 per chip (printed once "for the
  C-band and L-band, respectively"), `imbalance_db` <= 0.15 (C, 1530-1565 nm) and <= 0.10 (L, 1565-1610 nm)
  `extracted_from_figure` (Fig. 4 left; the text only says "excellent"), `n_inputs` 2, `n_outputs` 4.
- Not entered and why: CMRR > 21 dB (chip, Fig. 5) and > 15 dB at 40 GHz (module, Fig. 9): no parameter (common-mode
  rejection was rejected earlier as system-level); 0.2 ps maximum skew (no parameter); chip size 3.5 mm2 (receiver PIC,
  not one component); module PER > 30 dB (Fig. 8): measured through the hybrid-integrated free-space PBS of the package,
  a bulk micro-optic, not entered (bulk part scope; flag for the auditor); spot-size fiber tapers: no value.
- Fab / facility: none. "A chip prototype has been fabricated on a 3 inch InP wafer" (p.2) is passive with no org;
  authors at Fraunhofer HHI and u2t Photonics (the package photo shows a u2t label, not a fabrication statement).
- Judgment calls: (1) one PD row for both chips (the paper describes one photodiode; only the hybrid has C / L designs),
  dark current and bandwidth not tied to a chip; (2) uniformity 10 log(max/min) over 4 PDs entered as
  `power_uniformity_db` (exact definition match) rather than `imbalance_db` (santini2017 used imbalance_db for the spread
  among 4 PD outputs); the paper's own "imbalance" (signal vs LO input at one output) went to `imbalance_db`;
  (3) printed uniformity bound kept although Fig. 4 shows the C-band LO uniformity at about 0.8 dB at 1530 nm (noted).

## clementi2023 (Light Sci. Appl. 2023, arXiv copy; SIL DFB + all-optically poled Si3N4 SHG) - 6 components / 33 metrics

- `sin_ring_r900` (`resonator.ring`, sin): `q_loaded` 2.5e6 measured, `q_intrinsic` 9.7e6 `author_estimate` (printed
  "estimated"; "slightly overcoupled" stated but the regime determination is not shown), `fsr_ghz` 25.6 (mean TE00),
  `prop_loss_db_per_cm` ~0.04 `author_estimate` (printed "we estimate approximately 4 dB/m"), radius 900 um, gap 550 nm,
  width 2000 nm / thickness 550 nm nominal and 2150 / 572 nm SEM-measured. Q wavelength 1550 nm inferred (Fig. 1(c)
  spans 1549-1551 nm).
- `aop_shg_ring` (`frequency_converter.shg`, same physical ring): CE 280 %/W best (SIL, on-chip bus powers), > 100 %/W at
  all hotspots, 250 %/W best at hotspot A 1552.8 nm (tunable laser, 14 mW); SH output 2.3 mW best (SIL, ~33 mW pump),
  net efficiency ~7 % `derived` (printed eta = P_SH/P_FH); SH > 20 mW at AOP-map hotspots (tunable laser).
- `sil_dfb_sin_ring` (`laser.sil`, sin): intrinsic linewidth 41 Hz best and 113 Hz `derived` (printed delta nu = pi S0),
  white frequency-noise floors 13 (best) and 36 Hz2/Hz measured, free-running ~1 MHz `derived` (MHz -> Hz), SMSR > 60 dB.
- `dfb_to_sin_butt` (`chip_chip_coupler.butt`, sin): `insertion_loss_db` ~5 typical `per_interface` measured.
- `dfb_cband_400um`, `dfb_lband_800um` (`laser.dfb`, inp): output power up to 60 / 90 mW (room temperature), tuning
  range ~5 nm, 0.9 nm per degree C (-> 900 pm/K, `author_estimate`, origin not stated), ~50 degree C/W heating
  (`thermal_resistance_k_per_w`, `author_estimate`), cavity length 400 / 800 um.
- Not entered and why: chi(2) ~0.54 pm/V (no parameter, registry gap); grating pattern period ~2.47 um (TPM) vs simulated
  Lambda/2 = 2.45 um: the poling period itself is never printed (the pattern period appears to be Lambda/2), so
  `poling_period_um` not entered; predicted SH intrinsic linewidth 163 Hz (prediction; no frequency_converter linewidth
  parameter); locked heterodyne linewidth < 50 kHz (reference-laser limited); locking bandwidth ("GHz range", no number);
  linewidth narrowing 35 / > 39 dB (no parameter); free-running plateau label "111 kHz" in Fig. 4(c) (unit unclear vs the
  text's Hz2/Hz); 8.3 nm doubly-resonant spacing (calculated); SH power slope 2.05 (Fig. 2(e)); 2,500 %/W and TFLN values
  (cited); chip size 5 x 5 mm2.
- Fab / facility: none. Si3N4: "fabricated at wafer-scale through the photonic Damascene process" (p.2, p.7-8), passive,
  no org -> `process_name` "photonic Damascene process", fab empty. DFB lasers: no maker stated (three authors at Almae
  Technologies) -> fab empty. Acknowledgment lists only an ERC grant.
- Judgment calls: (1) one ring row for the C-band and L-band samples (same wafer, same nominal geometry, p.2) while Fig. 2
  calls sample #1 "designed to operate in the C band"; (2) shared DFB statements (5 nm tuning, 0.9 nm/C, 50 C/W) entered on
  both batch rows with "stated for both DFB batches" in condition (could instead be notes only, as for family-typical
  values); (3) 0.9 nm/C is large for a DFB but entered as printed (render checked, p.7); (4) hotspot labels inconsistent in
  the paper (Fig. 2(e)/(f) B 1559.85 nm, C 1553.05 nm vs Fig. 2(c)/3(b) 1589.85 / 1583.05 nm), noted on the SHG row; (5) the
  "> 20 mW generated power" read as SH power although the Fig. 2(b)-(c) SH colour scale ends at 10 dBm (noted); (6) the
  5 dB DFB-chip loss kept `measured` / `per_interface` (paper attributes it to the facet; output-side handling not stated);
  (7) laser.sil and chip coupler platform `sin` per merged precedent.

## Registry gaps (skipped value + locator + proposed definition)

- `thermo_optic_coefficient_per_k` (phase_shifter, waveguide_platform): effective-index change per kelvin of the guided
  mode; barrios2004 +8.7e-5 1/K (p.3, `author_estimate` from a 1-D thermal model).
- `chi2_pm_per_v` (frequency_converter): effective second-order susceptibility of the device; clementi2023 ~0.54 pm/V
  (p.5, p.7; derived in the uncached Supplementary Note 3).
- `coupling_strength_ueV` or `g_coupling_ghz` (resonator / laser): emitter-cavity coupling rate g; nomura2010 68 ueV (p.3).
- `cmrr_db` (photodetector, hybrid): common-mode rejection ratio of a balanced receiver; runge2012 > 21 dB (p.3, Fig. 5),
  > 15 dB at 40 GHz (p.5, Fig. 9). Rejected once as system-level; listed again because it is a standard coherent-receiver
  component spec.
- `locking_bandwidth_ghz` (laser.sil): only qualitative here (clementi2023 p.5, p.7), no value; no proposal.
