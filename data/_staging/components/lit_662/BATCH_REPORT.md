# Batch lit_662 report (distill subagent, 2026-12-19)

Dry-run `batch lit_662: +13 components, +82 metrics, +6 attributes; errors 0` (the five warnings printed belong to
other batches: daldosso2004a, guo2024a, ni2025b, yang2018c). ASCII only, no e-mail or postal text, no internal ids in
notes. Page-1 titles of all three cached texts match their source rows; none is a correction notice (xie2019 carries a
"Corrected: 19 March 2019" line in the page-1 footer but is the full article). No garbled flag; xie2019 p.8 text is
interleaved two-column wrap around figures, read from the page render. Values checked on page renders: brasch2016a
p.3, 5; xie2019 p.8, 10, 11, 12, 14, 15, 18, 19. liu2007a has no page renders other than p.3-4 (figure text in the
text layer was enough; no figure value entered).

Helper script: `gen.py` in the session scratchpad (writes all three CSVs).

## Per paper (components / metric rows)

### lit:liu2007a (2 / 10), theory paper, design rows only

- `ge_dh_laser_strained` (laser.other, design): modeled edge-emitting n-Si / 0.25 % tensile-strained n+ Ge
  (7.6e19 cm-3) / p-Si DH laser: threshold current density 5.8 kA/cm2 -> 5800 A/cm2 (author_estimate: assumed
  structure, reflectivities, Si free-carrier absorption, defect lifetime and recombination coefficients cited from other
  works; moser2014 precedent for a converted estimate), confinement factor about 60 % (simulated), assumed facet
  reflectivities 95 % / 34 %, length 120 um, Ge thickness 200 nm (design_target).
- `ge_dh_laser_bulk` (laser.other, design): same structure with unstrained n+ Ge (1e20 cm-3): 21.1 kA/cm2 -> 21100
  A/cm2, confinement about 60 %, length, Ge thickness.
- Not entered (no parameter): material gain values (net about 400 cm-1 at 9e18 cm-3, direct-transition gain 930 cm-1
  at 1572 nm, > 800 cm-1 over 1545-1585 nm, bulk net about 40 cm-1), transparency injection 3.5e18 / 9.6e18 cm-3,
  threshold injection 7.0e18 / 1.3e19 cm-3, differential gain 8.0e-16 / 9.6e-17 cm2, mirror loss 45 cm-1 (p.5-6).
  Fig. 2(a) absorption of 0.2 % strained Ge on Si is a material measurement (not a component). Band-structure numbers
  (136 / 115 meV, 0.664 / 0.800 eV) are material data.
- Judgment calls: (1) platform `other` (stated Si / Ge / Si stack, no enum value fits) rather than empty, since the
  paper states the structure; (2) the confinement factor is stated once for the shared structure and entered on both
  design rows; (3) the 95 % "antireflection coating" reflectivity entered as printed (the wording is the paper's; the
  value is a high-reflection value), note says so.
- Fab / facility: none (no device). Registry gaps: `material_gain_per_cm` (net or modal material gain coefficient of a
  gain medium, cm-1; 400 cm-1 net at 9e18 cm-3, p.6; 930 cm-1 at 1572 nm, p.5), `transparency_carrier_density_per_cm3`
  (3.5e18 cm-3, p.6), `mirror_loss_per_cm` (45 cm-1, p.6).

### lit:brasch2016a (3 / 7)

- `sin_resonator_b` (resonator.other): sample B, subtractive process, 0.8 x 1.77 um: thermal relaxation time constants
  760 ns (-> 0.76 us, derived unit conversion of a measured fit) and 14 us (measured), double-exponential fit of
  pump-probe data at about 0.7 W pump (Fig. 3(a), p.5-6).
- `sin_resonator_189ghz` (resonator.other): the resonator of the worked example parameter set (p.9 Sec. 4): FSR
  189 GHz, average linewidth 300 MHz (mean), pumped-resonance linewidth 800 MHz, D2/2pi 2.6 MHz -> 2600 kHz. All
  author_estimate (origin not stated; cole2017 precedent), D2 derived as a unit conversion.
- `four_soliton_comb_190ghz` (laser.comb): Fig. 1(c) four-soliton state, repetition rate 190 GHz (caption).
- Not entered: sample A (photonic Damascene, nominal 0.85 x 1.5 um) has only soliton-step durations (0.1 ms to several
  ms), no parameter, so it is not a row (mentioned in the sample B notes); D3/2pi 28 kHz (no parameter); thermal
  relaxation velocity up to 10 GHz/us; Fig. 3(d) 499 of 500 sweeps reaching a soliton (no parameter, sample not named);
  comb span (Fig. 1(c) axis in THz only); pump / modulation settings kept in notes.
- Judgment calls (coordinator questions): (Q1) the example parameter set (p.9) is not tied to sample A or B; I put it
  on its own resonator row rather than dropping it (D159 forbids assigning it to either sample; a separate row assigns
  nothing). Its 210 ns fast modulation equals Fig. 5(c). Recommendation: keep. (Q2) Fig. 1(c) comb likewise not tied
  to a sample; separate comb row with no host resonator stated. Recommendation: keep. (Q3) Resonator subtype `other`
  because the text says only "microresonator" (the Fig. 1 schematics draw rings); switch to `ring` if the coordinator
  accepts the schematic as evidence.
- Fab / facility: `org_epfl` fab and `org_center_of_micronanotechnology` facility on all three rows ("fabricated in
  the EPFL center of MicroNanoTechnology (CMi)", p.9 Acknowledgments; gyger2020 / ji2022a / guo2018 precedent). No
  missing orgs.

### lit:xie2019 (8 / 65), invited overview of the authors' heterogeneous III-V/Si sensing work

- `sin_si_stripline_grating`, `sin_si_fishbone_grating` (free_space_emitter.other): 60 nm SiN grating on an 800 nm Si
  ridge; measured steering efficiency 0.133 deg/nm (1520-1580 nm), FWHM beam width 0.008 / 0.01 deg at 1550 nm;
  simulated 0.0065 deg; simulated emission-strength profiles read off Fig. 6(c) (5.4-12.9 / 3.8-15.4 dB/cm, +/- 0.3);
  period 560 nm, width 800 nm, 10 mm design length, SOI geometry.
- `si_shallow_grating` (free_space_emitter.other): 14 nm shallow-etched Si grating: 0.138 deg/nm measured and
  0.139 deg/nm theoretical (1450-1650 nm), steering about 28 deg, FWHM 0.02 deg at 1550 nm, emission angle 24.5 deg at
  1550 nm read off Fig. 11(d), emission strength about 28 dB/cm (author_estimate, origin not stated), period, duty cycle
  0.5 (fill_factor), AFM-measured grating depth 14 nm and ridge height 231 nm, SOI geometry.
- `star_coupler_1x240` (splitter.other): excess loss < 1 dB (derived: Gaussian fit of every 10th channel summed over
  240 channels vs a reference waveguide; printed as "insertion loss", entered as excess_loss_db because it is the total
  over all outputs), 1 x 240 ports, 1 mm x 1 mm footprint, 800 nm input width.
- `mmi_2x2` (splitter.mmi): split ratio about 50 % extracted from the test-MZI spectrum, SOI geometry.
- `mod_ps_5mm` (modulator.phase, test_structure, 6 attributes): III-V/Si MQW PN-diode phase shifter, 5 mm: Vpi 0.45 V
  at 1550 nm and 0.175-0.7 V over 1450-1650 nm (derived, V2pi / 2: the paper prints V2pi 0.9 V and 0.35-1.4 V), VpiL
  0.225 V cm (derived), zero-bias III-V section loss 0.3-0.6 dB (per_component, measured with the authors' earlier
  extraction method applied to this paper's spectrum), static MZI extinction about 30 dB (tested) and 23-30 dB (all
  working devices), > 23 dB at 1550 nm in the bias sweep, 3-dB bandwidth about 1.65 GHz, length, Si width 600 nm, SOI
  geometry. Attributes: eo_material inp_mqw, integration wafer_bonded_iii_v, drive single_ended, vpi_convention
  per_arm_phase_shifter, substrate, electrode_metal. eo_effect, electrode_type and temperature_class not entered (the
  paper names no single mechanism for the index change, does not call the electrode lumped, and states no temperature).
- `opa_32ch_4um` (free_space_emitter.other): psi steering about 22 deg, FWHM 0.78 deg, "SMSR" 16 dB within one
  grating-lobe region (slsr_db), 32 channels, 4 um pitch, 10 mm grating array.
- `opa_2um_grating` (free_space_emitter.other): 4 um phase-shifter pitch tapered to 2 um grating pitch: psi steering
  about 51 deg, FWHM 1.75 deg, pitch 2 um, 10 mm grating array.
- Not entered and why:
  - Sec. 3 gyroscope driver chip (IOD): Fabry-Perot laser, photodiodes (< 5 nA at -3 V, about 0.7 A/W, about 6 GHz),
    phase shifters (< 1 dB over the C band, about 2 GHz), adiabatic 3-dB couplers, 4.5 mm2 front-end (p.4, abstract).
    The section presents the IOD of the authors' earlier paper ref. [19] ("we have developed a first prototype ...
    [19]"); the values restate that work (D259 / D259a). Coordinator question (Q4): the value sentences themselves do
    not carry the citation (D408 scope); recommendation: keep out, as the whole subsection summarizes ref. [19]. The
    3 m SiN coil is ref. [22] (no values).
  - Fig. 22 theta steering of an OPA (about 28 deg, 0.138 deg/nm, 0.02 deg at 1550 nm, p.19): the paper does not say
    whether the 4 um or 2 um grating-pitch OPA was measured (D159); in notes of both OPA rows.
  - SiN/Si gratings: about 10 dB lower through-transmission than a reference waveguide (p.9-10), attributed mainly to
    emission; no parameter for a through-transmission drop of an emitter (insertion_loss_db would read as emitter
    loss). Effective apertures 6.1 / 7.5 / 2.5 mm (derived from beam widths or simulated; no parameter).
  - Phase shifter: bias-induced absorption at a 2pi shift (residual amplitude modulation) 0.1-0.15 dB over 1530-1650
    nm and about 0.15 dB in the C band (p.15, abstract); dark current 3 nA at -2 V; static power < 3 nW; MQW confinement
    factor 27 % (simulated); III-V mesa width 2 um; array pitch 4 um (no parameter on `modulator`).
  - OPA: phase-shifter dark current 1-3 nA at -1 V (32 channels), 240-channel OPA diode yield about 90 % (no beam data),
    2 um phase-shifter-pitch OPA (low yield, no data), theoretical 0.1 deg beam width for 240 channels, convergence in 5
    iterations.
  - Star coupler: about 95 % of the input coupled into the array and a 10-13 dB power taper (design statements, p.12);
    32- and 480-channel star couplers (designed, no values).
  - SiN grating design: minimum feature 120 nm (fabrication constraint; `min_feature_rule_nm` is not allowed on
    `free_space_emitter`); SiN layer thickness 60 nm (`layer2_thickness_nm` not allowed on this class; in core_material).
- Judgment calls: (1) the phase shifter is an EO (reverse-biased III-V MQW diode) device, so `modulator.phase`, not
  `phase_shifter`; (2) Vpi = V2pi / 2 derived with the linear-phase assumption stated in notes (Coordinator question
  Q5: alternatively keep only V2pi in notes; recommendation: keep the derived rows, the paper notes V2pi hardly changes
  with bias); (3) the phase-shifter design is credited to the authors' arXiv ref. [52], but the values are presented
  as this paper's own measurements (Figs. 15-16), so they stay (D408: only values attributed to the other paper are
  removed); (4) the star coupler design follows ref. [50] (same group), measured device is this paper's (Fig. 12);
  (5) gratings and OPAs as `free_space_emitter.other` (1D waveguide gratings / OPAs, acoleyen2009 / acoleyen2011a
  precedent; `grating_emitter` is the focusing-emitter subtype); platform `soi_rib` for the Si-guided parts, `other`
  for the heterogeneous phase shifter and the OPAs.
- Fab / facility: `org_ucsb` fab on all rows: first-person fabrication in Sec. 2 ("we pattern the Si ridge waveguide
  layer", "we have developed a triple-layer process for metal lift-off", p.2) with all authors at UCSB. No facility
  named (a person thanked for wafer-bonding help, p.21, is staff thanks). No missing orgs. No process_name (none
  printed).
- Registry gaps (proposed): `ram_db` (modulator / phase_shifter: residual amplitude modulation, bias-induced loss
  change over a 2pi or pi phase swing, positive dB; 0.1-0.15 dB over 1530-1650 nm, xie2019 p.15 Fig. 16(c));
  `confinement_factor_pct` on `modulator` (27 % MQW, p.13); `ridge_width_um` and `pitch_um` on `modulator` (2 um mesa,
  4 um array pitch, p.13); `dark_current_na` on `modulator` (3 nA at -2 V, p.14); `effective_aperture_mm` or
  `aperture_length_um` on `free_space_emitter` (6.1 mm measured from beam width, 7.5 mm designed, p.7 and p.9);
  `layer2_thickness_nm` and `min_feature_rule_nm` on `free_space_emitter` (60 nm SiN, 120 nm, p.7); `d3_khz` on
  `resonator` (brasch2016a 28 kHz, p.9).

## Missing fab / facility orgs

None (org_ucsb, org_epfl, org_center_of_micronanotechnology are in the registry).
