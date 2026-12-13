# Batch lit_586: distill report (2026-12-12)

Papers: lit:lee2023, lit:mitchell2020, lit:mangal2018a, lit:okawachi2020, lit:xiang2018a, lit:kageyama2011.
Totals: 17 components, 95 metric rows, 0 attributes. `merge_component_staging.py data/_staging/components/lit_586 --dry-run`: 0 errors (the 5 warnings printed are pre-existing rows of other sources).
Page-1 titles of all six cached texts match their source rows; no erratum or wrong-paper cache. No existing component rows for these sources before this batch.

## Per paper

### lit:lee2023 (Optics Express 2023, polymer-SiN monolithic OPA): 6 components, 42 metrics
- `sin_polymer_taper_100um` / `_200um` / `_300um` (waveguide_platform.transition, platform other): measured transition loss 0.70 / 0.15 / 0.23 dB per transition (p.5, Fig. 5(b); slope vs number of transitions, method cutback, measured); simulated 0.23 dB (BPM, Lt 100 um, tox 0.3 um, p.3 Fig. 2(d)) on the 100 um row; taper length and shared design geometry (SiN 1.0 x 0.5 um, polymer 3.0 x 1.5 um, tip 0.2 um, interlayer 0.3 um) on each row.
- `polymer_to_phase_shifter` (phase_shifter.thermo_optic, test_structure true, MZI on the same wafer): P_pi 25.7 mW measured, 20.2 mW simulated; rise 74 us / fall 69 us (Fig. 6(b)); MZI IL label 2.3 dB (scope unspecified); heater 8 um x 1.5 mm; cladding 1.5 um.
- `sin_input_taper_uhna` (fiber_chip_coupler.edge): 1.2 dB/facet design statement (author_estimate), tip 0.2 um.
- `opa_32ch` (free_space_emitter.other): 32 channels, 3 um pitch, +/-15 deg steering, 5.0 dB throughput loss (device_total), side-lobe suppression 7.4 dB, divergence 0.8 deg (horizontal) / 6.8 deg (vertical, with cylindrical lens).
- Not entered: SiN 1.1 dB/cm and polymer 0.5 dB/cm propagation losses (p.5): the sentence ends with a citation of the authors' earlier work [36], read as restated values; simulated response time 61 us (definition not stated); simulated side lobes +/-31.1 deg / +/-15.0 deg FOV (design, measured FOV entered); 32 deg vertical divergence (cited [33]); 1.3 dB main-beam drop at 15 deg and 10 dB beam-to-background (no parameter); MZI null depths (15-26 dB, sampling-limited, varying); 1x32 MMI splitter (no performance value, not a row); SEM interlayer 223 nm (sample's taper length not stated: notes only).
- Fab / facility: none stated (passive fabrication; authors at Pusan National University and Kwangwoon University). Material suppliers (PI Advanced Materials, ChemOptics) and the Fisba cylindrical lens are notes.

### lit:mitchell2020 (ESTC 2020, flip-chip laser-bar tooling): 1 component, 6 metrics
- `dfb_bar_flip_chip_soi` (laser.heterogeneous, platform empty): SMSR > 40 dB after bonding (printed "over 40 dBm", Fig. 12(b)); lasing wavelength 1529 nm; expected threshold 30 mA (author_estimate); forward voltage about 2.5 V near 105-110 mA (Fig. 12(a) reading); z / pitch / roll error <= 0.3 um inferred from electrical-contact yield (author_estimate); 16 lasers per bar.
- Not entered: bonder placement accuracy on Vernier calibration quartz slides (y <= 0.5 um, x 0.5-1.0 um, p.4) and 0.7 um optical resolution: tool characterization, not this assembly (rule on measurement equipment); Finetech automated-tool 0.3 um 3-sigma spec (vendor spec of the tool); support-structure etch control +/-10 nm (process capability, no performance row); 100 % electrical-contact yield (no parameter); 2 um laser width in the Fig. 10 alignment image (role not stated); SOI output gratings 200 um long (geometry only, no performance: not a row). Coupling efficiency not measured in the paper.
- Fab / facility: none (laser maker not named; passive SOI fabrication; authors at University of Southampton ORC and Finetech).

### lit:mangal2018a (ECTC 2018, ball lens in through-package via): 3 components, 14 metrics
- `input_gc_fiber_attached` (fiber_chip_coupler.grating, fab org_imec, process "imec 200 mm Si Photonics pilot line"): 3.5 dB peak (near 1290 nm read off Fig. 9) and 5 dB at 1310 nm, per_coupler, derived (normalization, Measurement A).
- `ball_lens_via_interface` (micro_optics.other, platform other): 3.4 dB per_interface at 1310 nm (author_estimate, see judgment call 1); 12 dB fiber-to-fiber full link (Fig. 11, measured); 71 % ray-trace (simulated); 1-dB lateral tolerance 7 um (printed 14 um full width halved, derived) and 6 um simulated (12 um halved); ball-lens radius 150 um; rms roughness 16.7 nm (Wyko) / 18.3 nm (AFM) of the mirror plug and 15-20 nm of the polished chip backside.
- `polymer_mm_waveguide` (waveguide_platform.straight, polymer, fab org_ghent_university borderline): 0.8 dB/cm at 1310 nm cutback; 20 x 24 um cross-section (text) with the Fig. 7(a) 25 um label noted.
- Not entered: loss of the downward output grating with metal reflector alone (the paper says it was determined from a reference measurement but prints no number); output-grating geometry (period 490 nm, fill factor 0.5, 2 um oxide, 10 deg) has no performance row of its own, so it is listed in the interface row's core_material / notes (no fiber_chip_coupler row created); 4 mm SOI waveguide 3 dB/cm (Fig. 11 loss-budget term of unstated origin).
- Fab / facility: org_imec (pilot-line wafers, p.2-3); org_ghent_university borderline on the polymer waveguide (first-person "we fabricated" plus thanks to the Ghent support team for fabrication assistance, same treatment as the merged mangal2020 row); no facility.

### lit:okawachi2020 (Optica 2020, TFLN f-2f self-referencing): 2 components, 9 metrics
- `ln_f2f_waveguide` (frequency_converter.other, lnoi_rib): overall IL 17.5 dB (author_estimate, scope unspecified); SHG peak 760 nm at 20 pJ and dispersive wave 840 nm (Fig. 3); film 800 nm, etch 450 nm, slab 350 nm, top width 1250 nm, length 5 mm.
- `input_facet` (fiber_chip_coupler.edge): input coupling loss 10.3 dB per_facet (author_estimate; input coupling optics not stated).
- Not entered (registry gaps below): supercontinuum 700-2200 nm at 107 pJ; fCEO SNR > 20 dB (1490-1530 nm) and 40 dB at 1530 nm; > 70 nm pump range; 107 pJ pulse energy for fCEO lock (an input energy); simulated GVD and 130 fs/mm group-velocity mismatch; projected 1.7 / 3.4 dB with a mode-size converter (rests on ref. 47); in-loop beat 3-dB width 1 Hz (resolution-limited, system property); phase-noise reduction > 100 dB/Hz (locking system).
- Fab org_harvard_university + facility org_center_for_nanoscale_systems ("Device fabrication is performed at the Harvard University Center for Nanoscale Systems", p.5 Acknowledgment; stated place, same treatment as merged Harvard CNS rows, e.g. shamsansari2022a). NANOLN wafer = supplier note.

### lit:xiang2018a (GFP 2018, Si3N4 triple / quad ring reflectors): 4 components, 11 metrics
- `trr_pulley` (reflector.other, sin): side-mode suppression > 12 dB (results) and > 15 dB over > 45 nm (abstract / conclusion), both entered with conditions; minimum 3-dB width 2.6 pm = 0.0026 nm (derived, best, near 1554 nm per Fig. 2(d)); peak reflection loss 5.5-12 dB over 1527-1566 nm (Fig. 2(a) reading, de_embedded); waveguide 2800 nm x 90 nm, 1.6 um cladding.
- `qrr_pulley`: > 20 dB; peak reflection loss 3-15.5 dB over 1526-1567 nm (Fig. 2(b) reading). `trr_racetrack`: > 7 dB. `qrr_racetrack`: > 12 dB.
- Not entered: single-peak reflection over > 80 nm and full C-band tuning (no tuning-range parameter for reflector); TRR-pulley ring circumferences 6283 / 6304 / 6956 um and design kappa 0.3 (no reflector parameter; in notes); waveguide loss < 4.6 dB/m (from test structures of the authors' earlier paper, ref. [5]: cited value); < 5 dB/m platform loss (intro, refs. [2,3]); 15 Hz linewidth of ref. [1] lasers (cited).
- Fab / facility: none stated (authors at UCSB, Morton Photonics, Johns Hopkins; acknowledgment is funding only).

### lit:kageyama2011 (CLEO/Europe 2011, 220 C CW QD laser): 1 component, 13 metrics
- `qd_ridge_laser_1200um` (laser.other, gaas): thresholds 15 / 27 / 55 mA at 30 / 125 / 200 C; T0 170 K; maximum CW lasing temperature 493.15 K (220 C, derived); > 2 mW up to 210 C; about 1.1 mW peak at 220 C (Fig. 1 reading); lasing wavelength 1268 nm (30 C) and 1359 nm (220 C); wavelength drift 479 pm/K (derived from the two wavelengths) and 490 pm/K expected gain shift (author_estimate); 2 um mesa, 1200 um cavity.
- Not entered: slope-efficiency change -1.1 dB (30-125 C); modal gain 54 / 35 /cm at 25 / 100 C (broad-area lasers, separate devices); PL FWHM, QD density, energy separation (material properties); HR reflectivity not printed.
- Fab / facility: none (passive "were fabricated"; authors at QD Laser, Fujitsu Laboratories, University of Tokyo).

## Missing fab / facility orgs
None: every fab / facility statement in this batch names an org already in the registry (org_imec, org_ghent_university, org_harvard_university, org_center_for_nanoscale_systems). Papers without a fab statement are listed above.

## Judgment calls (for the auditor)
1. mangal2018a is the ECTC conference original of the merged journal paper mangal2020 (same 3.4 dB, 14 um, 71 % values; extension keeps its values, this paper keeps its own). Two basis choices differ from the merged mangal2020 rows: (a) the 3.4 dB interface loss is `author_estimate` here because its Fig. 11 breakdown subtracts a 3 dB/cm SOI waveguide loss whose origin this paper does not state (mangal2020 has `derived`); (b) the 1-dB tolerance 7 um is `derived` (printed 14 um full width halved; mangal2020 has `measured`). Coordinator may align either way.
2. lee2023 transition losses printed as "dB/cm" (p.5) entered as dB per transition (Fig. 5 axis, Fig. 2(d) "dB/trans", abstract "0.15 dB"); three taper lengths = three sibling rows; wavelength 1550 nm inferred from the design wavelength; `lower_tip_width_nm` 200 from "tip width is limited by the i-line stepper's resolution limit of 0.2 um" (SiN is the stepper-patterned layer).
3. lee2023 SiN / polymer propagation losses (1.1 / 0.5 dB/cm) not entered: the measurement sentence carries a citation of the authors' earlier paper [36] (read as restated); if the coordinator reads them as measured in this work, they would go on two new waveguide_platform.straight rows (p.5 Sec. 3).
4. xiang2018a reflector side-mode suppression entered as `slsr_db` (merged tran2019 triple-ring mirror precedent); the paper's 12 dB (results) vs 15 dB (abstract / conclusion) for the TRR-pulley are both kept with their stated ranges; reflection-peak loss read off Fig. 2(a) / 2(b) as `insertion_loss_db` scope `de_embedded` (normalized to a reference waveguide).
5. kageyama2011 platform `gaas` from the printed GaAs barriers and AlGaAs claddings (substrate not printed); T0 "as high as 170 K" entered without a statistic (one device); max operating temperature without qualifier (the paper presents 220 C as the lasing limit).
6. mitchell2020 bonded bar = `laser.heterogeneous` (merged hatori2014 flip-chip LD precedent); SMSR printed in "dBm" entered in dB; the 300 nm bound entered as `placement_error_um` `author_estimate` (inferred from contact yield, not measured).
7. okawachi2020 waveguide = `frequency_converter.other` (SHG + supercontinuum in one guide; merged guo2018 supercontinuum precedent); the input-coupling row is classed `fiber_chip_coupler.edge` although the input optics are not printed (label says so).

## Registry gaps (skipped value, locator, proposed definition)
- `tuning_range_nm` for `reflector`: xiang2018a single-peak reflection over > 80 nm, full C band (p.2 Sec. III). Proposed: allow tuning_range_nm for reflector = wavelength range over which the reflection peak is tuned with the stated criterion (single peak, SMSR level) in condition.
- Reflector ring geometry (`radius_um` / circumference, `power_coupling_pct`) for `reflector`: xiang2018a ring circumferences 6283 / 6304 / 6956 um, kappa 0.3 (p.2 Fig. 2(a)). Proposed: allow radius_um and power_coupling_pct for reflector (ring-based mirrors), ring index in condition.
- Slope-efficiency temperature change: kageyama2011 -1.1 dB between 30 and 125 C (p.1). Proposed `slope_efficiency_change_db` (laser): change of slope efficiency between two stated temperatures, sign as printed. Single value; defer unless more appear.
- Modal gain: kageyama2011 maximum ground-state modal gain 54 / 35 /cm at 25 / 100 C (p.1, broad-area lasers). Proposed `modal_gain_per_cm` (laser, amplifier): maximum modal gain of the stated state / mode, method in condition.
- Supercontinuum span: okawachi2020 700-2200 nm (p.4 Fig. 4(a)); same gap as merged epping2015a. Proposed `supercontinuum_span_nm` (frequency_converter, waveguide_platform) with level and pulse energy in condition.
- f-2f beat-note SNR: okawachi2020 fCEO > 20 dB (1490-1530 nm), 40 dB at 1530 nm, RBW 300 kHz (p.4 Sec. 3, Fig. 6(a)). Proposed `fceo_snr_db` (frequency_converter): fCEO beat-note SNR at the stated RBW and pump.
- Pump operating range: okawachi2020 > 70 nm of pump wavelengths with an fCEO beat (p.1, p.5). Could widen `tuning_range_nm` definition for frequency_converter to an operating pump range with a criterion.
- OPA steering loss: lee2023 1.3 dB main-beam power drop at 15 deg (p.7). Proposed `steering_loss_db` (free_space_emitter): main-beam power drop at the stated steering angle.
