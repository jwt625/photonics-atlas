# lit_325 batch report

Distilled 2026-11-29. Papers: lit:fang2017, lit:wang2014d, lit:tien2011a.
Result: 10 component rows, 55 metric rows; `merge_component_staging.py --dry-run`: +10 components, +55 metrics,
0 errors (the 2 warnings name merged rows of other batches, guo2024a and ni2025b). Page-1 titles match the source
rows. fang2017 is the arXiv preprint 1608.03620v1 (2016-08-11) of the listed Nature Physics paper (same title and
authors; values from the preprint only). wang2014d (Optics Express 22(25) 30924) and tien2011a (Optics Express 19(12)
11740) are the publisher PDFs. None is another paper or an erratum; `garbled_text_layer` false for all three; figure
values checked on the page renders. No modulator metrics (rule 2 not triggered). No existing rows for these sources in
`data/components/`.

## lit:tien2011a (Optics Express 2011, Si ring isolator with bonded Ce:YIG)

Components: 3. Metric rows: 19. Platform `soi` on all; fab and facility empty (passive "are fabricated" and bonding
steps with no org named, D80b; no facility acknowledgment, only discussion thanks and DARPA funding).
- `cmp_lit_tien2011a_ceyig_ring_isolator` (`nonreciprocal.isolator`, 6): isolation about 9 dB, TM, "1550 nm wavelength
  regime" (D393 stated; Fig. 5(b) spectra 1551.0-1551.4 nm), measured, p.5 / abstract / Fig. 5(b); geometry: Si
  width 600 nm, Si 295 nm, BOX 3 um (design_target), Ce:YIG 0.5 um as `cladding_thickness_um` (Fig. 4 prints 0.5 um),
  isolator diameter 1.8 mm -> `length_um` 1800 (derived; bi2011 / huang2016c device-length convention).
- `cmp_lit_tien2011a_bonded_si_ring` (`resonator.ring`, 7; D396 cross-note): FSR about 0.089 nm read off Fig. 5(b)
  (extracted_from_figure, +/- 0.003 nm); radius 900 um, gap 250 nm, width / bus width 600 nm, Si 295 nm, BOX 3 um.
- `cmp_lit_tien2011a_si_ring_unbonded` (`resonator.ring`, 6): same ring before bonding (air top cladding, separate row
  as in deotare2009a): FSR about 0.085 nm read off Fig. 5(c); same geometry rows minus bus width.

Values not entered and why:
- Maximum nonreciprocal resonance shift 0.1 nm with the magnet touching the garnet (p.5): no registry parameter
  (gap 1); in the isolator notes.
- Simulated resonance split vs Si thickness (Fig. 2(b), FEM and perturbation): no parameter; design discussion only.
- Ce:YIG loss 10-15 dB/cm (p.3, origin not stated), Faraday rotation 4500 deg/cm (cited ref. [19]), saturation
  magnetization ~40 emu/cm3 and ~50 Oe saturation field (SQUID, p.4): material properties, no component.
- Extinction of the unbonded ring: three Fig. 5(c) dips reach the -46 dBm axis floor (clipped), so no reliable read.
  Extinction / insertion loss of the bonded ring: spectra are absolute dBm with no reference; not entered.

Judgment calls:
- Fig. 5 has four panels (a)-(d) but the caption lists (a)-(c) (caption text shifted by one panel). The p.5 text
  references match the panel labels (5(a) field sweep, 5(b) half-FSR offset, 5(c) before bonding); locators follow the
  panel labels, noted on all three rows.
- Two resonator rows (bonded and unbonded) rather than one: different top cladding changes the guiding stack; the
  bonded one is the D396 resonator view of the isolator.
- Isolation wavelength entered as 1550 nm (printed regime) rather than a figure-read 1551.2 nm; the figure range is in
  the notes.

## lit:wang2014d (Optics Express 2014, high-Q LN microdisks)

Components: 3. Metric rows: 20. Platform `suspended_lnoi` (disk undercut onto a silica pedestal, luo2017 precedent).
Fab `org_harvard_university` + facility `org_center_for_nanoscale_systems`: "Fabrication was performed at the Center
for Nanoscale Systems (CNS) at Harvard University" (p.10 Acknowledgments; stated place, D448; deotare2009 / he2019
precedent; all authors Harvard SEAS). Wafer supplier NANOLN in notes only.
- `cmp_lit_wang2014d_ln_microdisk_d28um` (`resonator.disk`, 11): loaded Q 1.02e5 / 8.8e4 / 4.4e4 for the 1st / 2nd /
  3rd radial TE-like modes (TE94,01 / TE88,02 / TE80,03; Lorentzian fits, measured) with the Fig. 2 linewidth labels
  14.8 / 17.0 / 35.3 pm (measured); resonance wavelengths 1507.35 / 1503.83 / 1540.65 nm read off the Fig. 2(b-d) axes
  (`wavelength_inferred` true, noted); FSR near 13 nm (1500-1545 nm span); radius 14 um (derived from 28 um
  diameter); thickness ~300 nm (design_target, approx); sidewall 50-55 deg to the film plane (derived from the printed
  35-40 deg to the substrate normal, typical); BOX / pedestal 1 um.
- `cmp_lit_wang2014d_ln_microdisk_d30um` (`resonator.disk`, 7): loaded Q 4.6e4 near 636.8 nm and 2.6e4 near 637.1 nm
  (Fano fits, measured, D80a); fundamental TE FSR ~6 nm at 770-780 nm; radius 15 um (derived); same thickness /
  sidewall / BOX rows.
- `cmp_lit_wang2014d_ln_microdisk_shg` (`frequency_converter.shg`, 2; D396 with the 30 um disk): normalized internal
  SHG efficiency >= 10.9 %/W (printed 0.109 W^-1) and absolute >= 0.0199 % (printed 1.99e-4, -37 dB) at 1.83 mW
  coupled pump near 1546 nm, both `author_estimate` with qualifier `ge` (internal SH "at least 0.365 uW", lower
  bound; rests on the assumed isotropic emission / 2 % collection, datasheet QE scaling and even taper-loss split;
  D256a keeps author_estimate through the unit conversion).

Values not entered and why:
- Sec. 3.4 bistability: thermal time constant "on the order of ~10 us", hysteresis onset at detuning > 80 pm,
  on-resonance coupling near 50 %, taper loss ~5 dB, EO modulator ~5 dB (p.9-10): the device is not identified by
  diameter (D159), and the losses are setup parts; bound in the disk-row notes.
- "Nearly all devices" with Q > 5e4 (p.6) and Q ~5e4 "common in our devices" (p.10): population statements over many
  devices (D254), notes only.
- Fig. 3(a) visible linewidths: OSA-resolution-limited lower bounds (p.6), no values printed.
- Simulated n_eff 1.53 / 1.63 / 1.42 (Fig. 2(e-g)): no parameter (not a group index).
- Sidewall RMS roughness < 5 nm (AFM on "other similarly etched samples") and film surface roughness < 1 nm (p.4): no
  parameter, and not measured on these disks.
- Etch rate ~30 nm/min, first etch ~300 nm leaving ~100 nm (p.3): intermediate process values; the final disk has no
  slab after the blanket etch.
- SHG slope 1.99 +/- 0.02 (Fig. 4(b)): no parameter. Literature comparison values (GaN, SiN, GaAs, refs. [16], [24],
  [34], [35], [41]) and the 0.28 GHz/V tunability (ref. [21]) used in the outlook: cited work (rule 3).

Judgment calls:
- The SHG device is the 30 um disk ("the single crystal LN microdisk resonator shown in Fig. 3(a)", p.7); Fig. 3(b-d)
  are "from the same microdisk resonator as in Fig. 3(a)" (p.6), so the visible Qs and the SHG share one physical disk.
- Thickness kept `design_target` approx: the ~300 nm follows from the process (400 nm film minus ~100 nm blanket etch)
  and is not stated as SEM-measured.
- `ref_plane` `on_chip` for the SHG rows ("internal conversion efficiency"), assumptions in condition.
- Polarization of the 637 nm Q rows left empty (TE and TM both supported in the visible; not stated per resonance).

## lit:fang2017 (Nature Physics 2017, arXiv preprint; optomechanical nonreciprocity)

Components: 4. Metric rows: 16. Platform `soi` with `cladding` air (released nanobeams; deotare2009 precedent). Fab
empty: "Here we design and fabricate" (p.1) is first person but the authors span Caltech, McGill, Princeton, MPL and
FAU Erlangen (not unambiguous, D154); App. A is passive. Facility empty: the Kavli Nanoscience Institute appears only
in the funding sentence (D80c / D83e; papp2014 / yi2015 precedent).
- `cmp_lit_fang2017_omc_nanobeam_cavities` (`resonator.photonic_crystal`, 10): post-tuning resonances 1534.502 (L) /
  1534.499 (R) nm (measured); total loaded decay kappa/2pi 1030 / 750 MHz (`linewidth_mhz`), intrinsic 290 / 310 MHz,
  external 740 / 440 MHz (phase-response fit; GHz -> MHz, derived); Si 220 nm, BOX 2 um (removed under the device).
- `cmp_lit_fang2017_om_isolator` (`nonreciprocal.isolator`, 2): isolation 35 dB (maximum forward / backward probe
  power-transmission contrast near M+, flux 0.34 pi, blue-detuned pumps -14.2 / -10.8 dBm, ncL 1000 / ncR 1420;
  measured, statistic best); passive port-to-port insertion loss about 11 dB (calculated from Eq. (A2) with fitted
  parameters, no pump; `author_estimate`, scope `per_component`, couplers excluded).
- `cmp_lit_fang2017_om_directional_amplifier` (`amplifier.other`, 2; D396): internal gain 12 dB above the
  photon-hopping background (measured, best) and port-to-port net gain 1 dB (author_estimate: consistent with 12 dB
  minus the calculated 11 dB; absolute transmission not measured, p.9).
- `cmp_lit_fang2017_omc_cavities_j1p4ghz` (`resonator.photonic_crystal`, 2): reciprocal control circuit (App. D):
  bare cavity wavelengths 1535.051 / 1535.060 nm (`author_estimate`: how the uncoupled values were obtained is not
  stated).

Values not entered and why:
- Mechanical modes: hybridized M+ / M- 5788.4 / 5779.1 MHz, waveguide mode MW 5818.3 MHz (Fig. 2(f)); g0/2pi 0.76 /
  0.84 MHz; intrinsic mechanical damping 4.3 / 5.9 MHz (Fig. 6(c-d) fits): no registry parameter for resonator
  mechanical modes (gap 3); in the cavity-row notes.
- Fitted hopping rates J/2pi 110 MHz and V/2pi 2.8 MHz (design ~100 / ~3 MHz); control circuit J/2pi 1.4 GHz: no
  coupling-rate parameter (gap 4; `mode_splitting_ghz` would be 2J, not printed).
- Isolation bandwidth (Fig. 3(b)) and Fig. 3(e) amplification / attenuation vs pump power: plot only.
- Single-mechanical-mode configuration (Fig. 4, ncL 770 / ncR 1090): lower contrast, no number printed.
- Design values lambda ~1530 nm, omega_m/2pi ~6 GHz (p.4): approximate design statements; the measured values are
  entered.
- Adiabatic fiber-to-chip couplers (ref. [31]): no performance value in this paper; not a row.
- App. C noise analysis (Fig. 7): theory.

Judgment calls:
- Conflict in the source: the main text (p.4) lists kappa, kappa_i "after nano-oxidation tuning" next to the
  post-tuning wavelengths, while App. A (p.9-10) and the Fig. 6 caption say the decay rates were measured before
  nano-oxidation. Values as printed, conflict in condition / notes; wavelength 1534.5 nm with `wavelength_inferred`
  true.
- kappa_i / kappa_e kept `derived` (unit conversion of a measured fit): the phase-response fit separates the intrinsic
  and external rates, so the coupling regime comes from the data (D403); the auditor may prefer author_estimate if
  the phase fit is not judged sufficient.
- L and R cavities are one design: one row with the cavity in condition (rule 9).
- Amplifier row added as a separate class view of the circuit (D396), since the paper presents it as a directional
  amplifier with its own gain numbers.
- The 11 dB insertion loss is placed on the isolator row (passive circuit transmission, no pump) with scope
  `per_component`; `author_estimate` because it is a model calculation that assumes the pre-tuning decay rates hold
  after tuning.

## Missing fab / facility orgs

None. All orgs used exist (`org_harvard_university`, `org_center_for_nanoscale_systems`). Not entered by rule:
Kavli Nanoscience Institute at Caltech (fang2017 p.6, funding list only, `org_kavli_nanoscience_institute` exists).

## Registry gaps (proposed)

1. `nonreciprocal_shift_nm` (nonreciprocal; resonance-wavelength split between opposite field / propagation
   directions, measured shift): tien2011a 0.1 nm maximum, magnet in contact (p.5). Earlier precedents only in notes
   (bi2011 18.2 pm, huang2016c 0.16 nm).
2. `radius_um` and `gap_nm` allowed for `nonreciprocal` (ring / racetrack isolators): tien2011a R = 900 um, gap 250
   nm (p.4); held on the D396 resonator rows here, isolator keeps the 1.8 mm diameter as `length_um`.
3. Optomechanical resonator parameters for `resonator`: `mech_frequency_ghz` (mechanical mode frequency), `mech_linewidth_mhz`
   (intrinsic mechanical damping gamma_i / 2pi), `g0_mhz` (vacuum optomechanical coupling rate g0 / 2pi): fang2017
   5.7884 / 5.7791 / 5.8183 GHz (Fig. 2(f)), 4.3 / 5.9 MHz and 0.76 / 0.84 MHz (p.4, p.9 App. A, Fig. 6(c-d)).
4. `coupling_rate_mhz` (resonator; inter-resonator hopping rate J / 2pi as fitted or designed, distinct from the
   observed supermode splitting): fang2017 110 MHz fitted (p.5), 1.4 GHz control circuit (p.18).
