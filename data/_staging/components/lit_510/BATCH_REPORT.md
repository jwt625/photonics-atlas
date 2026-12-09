# lit_510 batch report (distill, 2026-12-08)

Papers: lit:krause2012, lit:pelc2011, lit:alloatti2011, lit:bhandare2005, lit:zhang2021h. Page-1 titles match their
source rows; krause2012 and zhang2021h are arXiv preprints of the listed journal works (kept, noted on the rows;
krause2012 preprint title "A microchip optomechanical accelerometer" vs journal "A high-resolution ..."). No garbled
text layer flagged; alloatti2011 superscripts are lost in the text layer (PRBS "2311", BER "3 x 1010", read as 2^31-1
and 3 x 10^-10, noted on the row).

Totals: 12 components, 78 metric rows, 10 attribute rows (`component_attributes.csv` for the one modulator row, as in
lit_500 / lit_502). `merge_component_staging.py data/_staging/components/lit_510 --dry-run`: +12 / +78 / +10,
0 errors (the only WARN lines are pre-existing duplicates in other batches: daldosso2004a, guo2024a, ni2025b,
yang2018c). Helper script: scratch `lit_510/gen.py`.

## lit:krause2012 (SiN zipper-cavity optomechanical accelerometer, arXiv preprint, 16 p) - 1 component / 5 metrics

- `cmp_lit_krause2012_zipper_phc_cavity` (`resonator.photonic_crystal`, `sin`): optical Q 9,500 at 1537.36 nm (q_loaded,
  unqualified Q), notch 0.56 dB derived from Td = 0.88, mechanical mode 27.5 kHz (`mech_frequency_mhz` 0.0275, derived),
  mechanical Q 1.4e6 (vacuum, autocorrelation ring-down), SiN 400 nm.
- Not entered (no registry parameter): acceleration resolution about 10 ug/Hz^0.5 (p.3), thermal-noise NEA 2.0 measured
  / 1.4 calculated ug/Hz^0.5, bandwidth > 20 kHz, linear dynamic range (41 dB for this device in App. J; main text
  "> 49 dB" and abstract "50 dB" belong to a second device per App. J: conflict noted), DC sensitivity 329 pm/g
  (calculated), g_OM = 2 pi x 5.5 GHz/nm (13.5 simulated), displacement imprecision 4 fm/Hz^0.5, mechanical linewidth
  about 2 Hz at 116 uW, Teff about 3 K / 1 K, mechanical-Q damping factor about 200-280 vs power (Fig. A3). Test-mass
  series of Fig. 4 (calculated a_th per device, unlabelled points; D156 / D159): not entered. Tether width 150 nm /
  length 560 um and test-mass size: in core_material (no role-specific parameter).
- Fab empty: App. B passive; the one first-person "we have fabricated a series of devices" (p.3) has authors at Caltech
  and Rochester (D154 / D433). No facility acknowledged.

## lit:pelc2011 (RPE PPLN upconversion single-photon detector, OE 2011, 12 p) - 4 components / 13 metrics

- `rpe_ppln_sfg` (`frequency_converter.sfg_dfg`, platform `other` as kasture2016 / carpenter2020): internal photon-number
  conversion 86 % (best, 1554 nm signal -> 834 nm), eta_nor 68 %/W/cm2 (fit of own data, measured), phase-matched signal
  1554 nm (Fig. 4(c) caption), thermal tuning 270 pm/K (derived from 0.27 nm/degC), poling period 18.8 um, length
  52 mm (derived).
- `rpe_ppln_wg` (`waveguide_platform.straight`): < 0.2 dB/cm (Fabry-Perot, C band inferred), 0.17 dB/cm at lambda1
  (measured, "observed"), 0.1 dB/cm at lambda2 (`author_estimate`: "a value of", used as a simulation input), length.
- `input_pigtail` (`fiber_chip_coupler.edge`): about 0.8 dB per coupler, measured (D167: stated directly), C band inferred.
- `upconversion_spd` (`photodetector.other`, system): PDE 37 % (best, fiber-referred at the WDM input, pump 1810 nm),
  excess noise count rate 1e3 counts/s (best; SPCM's 480 counts/s excluded).
- Not entered: phase-matching FWHM 0.57 nm / 74 GHz (no frequency_converter bandwidth parameter), Pmax 151 mW (fit),
  41 dB signal depletion, 50 dB rejection of upconverted 1567 nm noise, phase-matching trajectory 1.51-1.557 um vs pump
  1.796-1.859 um (Fig. 7(b), figure only; could be `tuning_range_nm` about 47 nm extracted_from_figure if the auditor
  wants it), projected 94 % / 45 % (hypothetical), Fig. 8 NEP (calculated from datasheet PDE), OPO / Tm amplifier (pump
  setup; OPO values cited to ref. 24), Oplink C/L WDM 0.45 dB and optics 92 % (Table 1; purchased setup parts, D855
  precedent), SPCM 57 % vs 55 % datasheet.
- Fab empty on all four rows: first-person "We fabricated" (p.5) with authors at Stanford, NIST and USTC (D154 / D433,
  kasture2016 precedent). Crystal Technology, Inc. acknowledged for "support" (role not stated): note only.

## lit:alloatti2011 (SOH slot phase modulator, OE 2011, 11 p) - 4 components / 26 metrics / 10 attributes

- `mod_soh_slot_phase` (`modulator.phase`, `soi_slot`): VpiL 0.9 V cm low-frequency and 5.8 V cm at 60 GHz (derived,
  printed 9 / 58 V mm), Vpi 5.3 V / 34 V (printed, measured), roll-off < 3 dB from 2 to 60 GHz (`eo_rolloff_db`), 42.7 Gb/s
  with BER < 3e-10, 4.1 Vpp, IL 40 dB fiber-to-fiber, 170 dB/cm (`author_estimate`, budget remainder), r33 20 pm/V
  (`author_estimate`, "we estimate"), geometry (1.7 mm, slot 120 nm, rails 240 nm, strips 60 nm, 220 nm / 2 um BOX,
  150 nm etch, 4 um GS gap, 50 ohm nominal, 0.6 um metal). Attributes: eo_polymer, pockels, polymer_backfill, tw_cps
  (derived), single_ended, per_arm_phase_shifter, substrate, electrode_metal, modulation_format, driver.
- `gc` (`fiber_chip_coupler.grating`): 5 dB per coupler (`author_estimate`, half of the printed 10 dB budget term for two
  couplers), 70 nm etch, 220 nm Si. `strip_slot_converter` (`mode_converter.converter`): 0.5 dB (half of 1 dB for two,
  `author_estimate`), 67 um. `test_wg` (`waveguide_platform.straight`, test_structure): < 35 dB/cm (printed
  < 3.5 dB/mm, derived).
- Not entered: gate-induced loss increase < 1 dB, gate leakage < 10 nA / < 3 uW, five-fold modulation increase vs gate
  field (no parameters); M1 material r33 70 pm/V, n 1.67, eps_r 3.3 / 3.1 (material / vendor values); 16 dB IL of the
  unprocessed reference wafer's waveguides (length not stated); Fig. 4 curves at other gate fields (no printed values);
  sheet resistance < 1500 ohm/sq (simulated); "anticipated" 1 dB per facet / < 1.5 dB/mm (cited refs. 29 / 30).
- Fab `org_cea_leti` + `org_epixfab` (p.9 "fabricated within the ePIXfab framework by CEA-LETI"; D398 broker rule);
  facility `org_karlsruhe_nano_micro_facility` ("technological support by KNMF", p.11). KIT not added as fab: the
  polymer deposition / poling sentence is passive. `process_name` "ePIXfab LETI3 MPW shuttle (ref. 37)" from the
  reference the fabrication sentence cites.

## lit:bhandare2005 (TW single-sideband isolator in GaAs/AlGaAs, JSTQE 2005, 5 p) - 1 component / 9 metrics

- `tw_ssb_isolator` (`nonreciprocal.isolator`): isolation 30 dB at 1550 nm (2.0 or 4.0 GHz, 3.5 Vpp), 25.5 / 20 / 14 dB
  at 6 / 8 / 10 GHz, 16-33 dB over 1530-1560 nm (Fig. 6, extracted_from_figure +/- 1 dB), IL 23.8 dB fiber-to-fiber
  (driven), 15.8 dB fiber-to-fiber (no RF), 8 dB on-chip excess (derived: the paper's own 23.8 - 15.8), length 24 mm.
- Not entered: polarization suppression > 37 dB (per_db not allowed on nonreciprocal), rms ripple 7 %, 4 GHz frequency
  shift, RZ-DPSK penalty 0 dB measured / 0.2 dB estimated, receiver sensitivity -31.9 dBm (system), backward loss
  53.8 dB (= IL + isolation; in notes).
- Fab `org_bookham`: the DUT is a pigtailed Bookham TW DQPSK modulator lent by Bookham (p.2, Ack.); rule 12 vendor
  clause applied to a loaned rather than purchased device. Platform empty (GaAs-AlGaAs named, guiding layer not stated;
  D422 / D423).

## lit:zhang2021h (Er:LNOI Vernier coupled-ring laser, arXiv preprint, 4 p) - 2 components / 25 metrics

- `er_lnoi_vernier_laser` (`laser.other`, `lnoi_rib`; luo2020 / liu2020f precedent): threshold about 0.2 mW (derived:
  printed "estimated to be 200 uW"), SMSR 26.3 dB at 900 uW pump, lasing 1531.1-1531.4 nm (pump-power dependent),
  main mode -44.0 dBm on the OSA (ref_plane fiber), radii 85.02 / 100 um, 600 nm film, 2 um BOX, 300 nm etch.
- `er_lnoi_photonic_molecule` (`resonator.coupled_rings`; D396 one row per class): pump-mode Q_L 2.97e5 at 979.6 nm
  (under-coupled), mode splitting 0.85 GHz, supermode spacing about 11 nm (`fsr_nm`), double resonance 1531.6 nm, full
  geometry (radii, ring width 1.2 um, gaps 0.65 / 0.65 / 0.4 um, bus widths 1.0 / 0.6 um, etch, film, BOX, sidewall
  about 60 deg).
- Not entered: signal linewidth (OSA-resolution limited, D250), simulated 1531.8 nm at R = 84.96 um and the designed
  ~11 nm, Fig. 4(b) power / linewidth curves (no printed values beyond the threshold).
- Fab `org_nankai_university`: first-person "we designed and fabricated" / "we fabricated" with all authors at Nankai
  (luo2020 precedent; the collaborative-innovation-center co-affiliations are not separate fabricators).

## Judgment calls for the auditor

1. pelc2011 `upconversion_spd` as `photodetector.other`: a fiber-input detector system (PPLN waveguide + free-space
   filtering + purchased Si SPCM). D155 covers fiber-coupled detector chips at the module input; this system has bulk
   optics inside. Delete if the coordinator holds it out of scope (D411); the converter, waveguide and pigtail rows stand
   alone.
2. pelc2011 86 % internal photon-number efficiency stored in `power_conversion_efficiency_pct` with the definition in
   condition (guo2016c / wang2026b precedent), against the kasture2016 note that called photon-number ratios a registry
   gap (that case was a single-photon-level ratio at about 0.02 %).
3. alloatti2011 bandwidth: `eo_rolloff_db` < 3 dB referenced to 2 GHz instead of `bw3db_ghz` > 60 GHz, because the
   response falls from 9 to 58 V mm between the low-frequency limit and 60 GHz (no 3-dB bandwidth referenced to dc is
   printed). Printed Vpi values kept `measured`; VpiL rows `derived` only for the V mm -> V cm conversion (D256).
4. alloatti2011 GC and converter losses halved from two-element budget terms (`author_estimate`, per_coupler /
   per_component); `process_name` taken from the cited shuttle reference; KNMF as facility (not only a funding line:
   "technological support").
5. bhandare2005 fab = Bookham for a loaned device; platform empty rather than `gaas` / `algaas`; 8 dB `derived` although
   printed, since the paper shows it as 23.8 - 15.8.
6. zhang2021h threshold `derived` (uW -> mW, D256) while the merged luo2020 row from the same group kept `measured`
   for a printed uW value; geometry `design_target` (stated with the SEM images, "as designed", not called measured).
7. krause2012 extinction 0.56 dB derived from the printed relative transmission Td = 0.88 (0.87 for the Fig. 2 / 3 data,
   noted).

## Missing organizations

None needed for entered fields. Named but not entered (no fab / facility role): Crystal Technology, Inc. (pelc2011
p.12 Ack., "support"), Light Technology Institute (KIT-LTI) and KIT-LEM (alloatti2011 p.11 Ack., technological support /
nano-inspection by named staff), GigOptix (alloatti2011 M1 material vendor, p.5 ref. 25; material supplier, note level).

## Registry gaps (value, locator, proposed definition)

| Value | Locator | Proposal |
| --- | --- | --- |
| g_OM = 2 pi x 5.5 GHz/nm (13.5 simulated) | krause2012 p.2, p.9 App. E | `optomech_coupling_ghz_per_nm` (resonator): optical frequency shift per unit displacement g_OM / 2 pi, method in condition |
| mechanical linewidth about 2 Hz at 116 uW | krause2012 p.3 | `mech_linewidth_hz` (resonator): full width of the mechanical resonance, optical power / damping in condition |
| acceleration resolution about 10 ug/Hz^0.5, dynamic range 41 dB, bandwidth > 20 kHz | krause2012 p.3, p.16 App. J | sensor metrics; likely out of atlas scope (no proposal unless sensors become a class) |
| phase-matching FWHM 0.57 nm (74 GHz) | pelc2011 p.6 Fig. 3(a), p.9 | widen `bw_fwhm_nm` / `bw_fwhm_ghz` to frequency_converter (already a D429 candidate) |
| pump power for maximum conversion Pmax 151 mW | pelc2011 p.6 | `pump_power_max_conversion_mw` (frequency_converter): pump power at which the fitted conversion peaks |
| signal depletion 41 dB | pelc2011 p.6, p.12 | `signal_depletion_db` (frequency_converter) |
| polarization suppression > 37 dB | bhandare2005 p.2 | widen `per_db` to nonreciprocal |
| rms output ripple 7 % | bhandare2005 p.3 Fig. 4 / 6 | `residual_ripple_pct` (nonreciprocal, time-modulated isolators) |
