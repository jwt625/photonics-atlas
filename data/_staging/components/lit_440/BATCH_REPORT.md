# lit_440 batch report

Distilled 2026-12-04. Papers: lit:levy2024, lit:phare2018, lit:song2024c, lit:lin2018, lit:valicourt2017. Totals: 27
components / 102 metric rows / 11 attribute rows (two modulator rows: levy2024 MRM, valicourt2017 ring modulator).
`merge_component_staging.py data/_staging/components/lit_440 --dry-run`: 0 errors (the 3 warnings are pre-existing
merged rows of other papers). No existing component rows for these sources.

Page-1 title checks: all five cached texts are their papers. levy2024 = JSSC 59(3) 2024; phare2018 = arXiv 1802.04624 v1
(preprint, listed as is); song2024c = arXiv 2403.01107 v2, the preprint of the listed Light Sci. Appl. paper (CC BY);
lin2018 = IEEE Photonics J. 10(3) 2018 (page 1 is a cover page, abstract on p.2); valicourt2017 = JLT 35(8) 2017 (title
matches; the 0.89 score is the ligature "Reﬂectivity"). No text is garbled; levy2024 has no page renders on disk (the
figures index lists them), so Table I (p.8) and Fig. 11 were read from a scratch render of `source.pdf` p.8 and Fig. 3 /
4 / 12 / 13 from the embedded images `img_p03_*`, `img_p09_*`.

## levy2024 (3 components / 17 metrics / 6 attributes)

Journal expansion of the authors' CICC 2023 paper (ref. [25]); its 32 Gb/s results are attributed to ref. [25] and not
entered. Fab `org_intel` on all rows ("fabricated in Intel's 300-mm hybrid silicon-photonics platform", p.2; ack.
"Intel Silicon Photonics Product Division and Intel Fab11x for PIC fabrication", p.9; Fab11x is an alias of
`org_intel`). `process_name` "Intel 300-mm hybrid silicon-photonics platform".

- `cmp_lit_levy2024_mrm` `modulator.ring`, `soi`: eye ER > 4.5 dB on all 8 channels at 50 Gb/s NRZ (measured), 50 Gb/s
  data rate x 8, drive 1.8 Vpp (design swing, author_estimate), EO bandwidth > 50 GHz at 1 V reverse bias
  (author_estimate, no curve), heater power 6.25 mW mean per ring at lock (measured), radius 6 um (nominal), FSR 11.3 nm
  (author_estimate; 11.5 nm printed in Sec. II-C / Table I, noted). Channel wavelengths 1307.325-1315.235 nm from the
  Fig. 13 labels. Attributes: silicon_plasma_dispersion, plasma_dispersion, foundry_native, single_ended, format,
  driver.
- `cmp_lit_levy2024_dfb_array` `laser.heterogeneous`, platform `other`: 8 channels, 200 GHz nominal spacing
  (author_estimate), channel wavelengths 1307.325-1315.235 nm (Fig. 13, measured), mean spacing 1.13 nm (derived),
  13 dBm per laser at 100 mA / 80 C, power difference < 0.5 dB (22-62 C), drift about 86 pm/K (Fig. 4(a) label),
  threshold about 28-31 mA at 80 C (Fig. 4(c) read), forward voltage 1.45 V at 100 mA (author_estimate, from the
  energy formula).
- `cmp_lit_levy2024_soa` `amplifier.soa`: SOA power 350 mW as 0.35 W (author_estimate).
- Not entered: Q 4300 (ref. [40]) and about 5 K (ref. [31] analysis); SOA 4 dB gain at -1.3 dBm and NF 8 dB (ref. [39]);
  laser-to-ring walk-off 30 pm/C (ref. [8]); link-budget allocations (6 dB MRM IL, 4 dB ER, 4 dB coupling, ...); Fig. 3
  ER / OMA curves (origin, measured or modelled, not stated); thermo-optic bandwidth about 30 kHz; Table I tuning range
  11.5 nm (no modulator tuning-range parameter, gap below); energy 1.17 pJ/bit (EIC data path 0.56 + clocking 0.61),
  SOA 0.9, laser 0.36 and OTX total 2.5 pJ/bit (include serializer / clocking / shared-laser assumptions; see judgment
  call 2); relative laser spacing constant within 20 GHz and 1.5 dB power drop from 22 to 62 C (no parameters); Ge-PD
  responsivity 0.85 A/W (receiver assumption in the noise analysis, receiver not part of this chip's measurement).

## phare2018 (3 components / 18 metrics)

arXiv preprint (v1). Fab empty: the contributions name one author as designer and fabricator (p.7), who lists Columbia
University and Cornell University (p.1); no fabrication site is tied to either. Facility
`org_advanced_science_research_center_nanofabrication_facility` ("performed in part at the City University of New York
Advanced Science Research Center NanoFabrication Facility", p.7). Platform `soi` on all rows (judgment call 4).

- `cmp_lit_phare2018_opa_64ch` `free_space_emitter.other`: grating-lobe-free FOV 180 deg (beams formed to +/-80 deg),
  peak-to-sidelobe 11.4 dB (broadside) and 11.0 dB (70 deg), beam FWHM 1.6 deg (broadside) and 2.9 deg (60 deg), total
  phase-shifter power about 0.6 W, 64 channels, 0.775 um pitch (derived from 775 nm), all at 1550 nm.
- `cmp_lit_phare2018_superlattice_array` `waveguide_platform.other`: neighbour crosstalk > 17 dB (simulated, "as shown in
  Figure 1d", an eigenmode-expansion simulation), widths 300-400 nm, 250 nm thick, parallel length up to 680 um, bend
  radius 200 um.
- `cmp_lit_phare2018_pt_heater_ps` `phase_shifter.thermo_optic`: phase range > 2 pi (author_estimate, DAC capability, no
  data), Pt heater 300 um x 0.7 um x 50 nm on 1 um oxide.
- Not entered: 72 % of the emitted power in the main 0 deg beam / "more than 72 percent" up to 60 deg (p.1, p.5; registry
  gap below); theoretical 90 % and 13 dB; Fig. 1(d) "less than 3 %" simulated coupling (note); "all but the nearest
  sidelobes below 17 dB" (Fig. 3(b) caption, note on the emitter row); MMI splitter tree (no values).

## song2024c (10 components / 19 metrics)

Fab `org_harvard_university` + facility `org_center_for_nanoscale_systems` on all rows (first-person "we fabricated",
p.5 / p.7, Methods p.10; "All devices in this work were fabricated at the Harvard Center for Nanoscale Systems", p.11;
all authors Harvard). Wafer supplier NanoLN in core_material. Platform `lnoi_rib` (600 nm z-cut film, shallow-etched,
p.7, p.10). Resonator and comb of one physical ring are separate rows with a cross-note (one device in two classes).

- Rings (`resonator.ring`): `ring_r50_pulley` (FSR about 410.6 GHz, R 50 um, sidewall 72 deg measured on SEM, ring width
  1620 nm / bus 850 nm / gap 1060 nm as author_estimate simulation inputs), `ring_r40_fsr` (FSR about 491.7 GHz, R 39.84
  um), `ring_r30_large_d` (658.45 GHz), `ring_r30_reduced_d` (659.05 GHz), `ring_r30_octave` (658.89 GHz) (R 30.3 um
  each), `ring_pulley_octave` (491.85 GHz, radius not printed).
- Combs (`laser.comb`, `channel_spacing_ghz`, the paper's "comb spacing", no pulse characterization): `comb_r50_pulley`
  about 410.15 GHz at about 100 mW on chip; `comb_r30_octave` 658.89 GHz at about 363 mW; `comb_pulley_octave` 491.85 GHz
  at about 375 mW.
- `cmp_lit_song2024c_cleaved_facet` `fiber_chip_coupler.edge`: 6 dB per facet, mean (measured, D167-type direct
  statement), C band inferred.
- Not entered: comb spans 110 / 112.4 THz and the octaves 131-263 / 126-252 THz (printed only in THz; `comb_span_nm`
  excludes THz-only spans; registry gap below); intrinsic Q 1-2 million (stated once for the whole ring family, notes);
  Fig. 1(c) "Qi about 1 million" reference line; D2/2pi = 3.26 MHz label in Fig. 1(b) (not tied to the simulated or the
  measured curve); pulley angle 45 deg and "waveguide height 0.33 um" (simulation inputs, the height is not defined as
  etch depth or rib height); DKS yield up to 96 % / > 88 % (registry gap below); Raman / Kerr gain coefficients
  (material values, partly cited); inverse-taper 1.7 dB per facet (ref. 72); Fig. 3 average FSRs per radius group.

## lin2018 (2 components / 10 metrics)

Journal extension of the authors' OFC 2018 paper (ref. [11]); values kept; the 16-QAM 12.5 GBd result attributed to
ref. [11] not entered. Fab empty: no fabrication statement; `process_name` "TriPleX" as printed (named platform with no
named org in the text; raptakis2021 / TriPleX precedent). Packaged in a butterfly with TEC at 23 C (temperature_k
296.15).

- `cmp_lit_lin2018_mrr_ecl` `laser.tunable`, platform `other`: threshold about 13 mA, tuning > 50 nm (1530-1580 nm),
  SMSR > 50 dB, about 10 dBm fiber output at 200 mA, RIN < -130 dB/Hz at 70 mA, DSH linewidth 40 kHz (derived by the
  authors as the -20 dB width / 20), < 80 kHz over the tuning range, lowest about 35 kHz (best), intrinsic linewidth
  < 10 kHz from the white FM-noise level (derived).
- `cmp_lit_lin2018_inp_triplex_interface` `chip_chip_coupler.other`: < 1 dB per interface, author_estimate (judgment
  call 8).
- Not entered: switching time about 100 us (adjacent) / about 250 us (non-adjacent) (p.7, Fig. 9; registry gap below);
  64-QAM OSNR penalty about 5.5 dB (system result); TriPleX loss < 0.1 dB/cm (general platform statement in the
  introduction); ring radii / FSRs (in refs. [7], [9]); Fig. 8(b) best linewidth at 80 mA (same about 35 kHz).

## valicourt2017 (9 components / 38 metrics / 5 attributes)

Journal extension of the authors' OECC 2016 / ECOC 2016 papers (refs. [11], [17]); values kept. Fab empty on all rows:
Si chips from an unnamed commercial foundry with 243 nm lithography (p.3); RSOA maker not stated (ref. [18]); assembly
maker not stated. `process_name` "commercial foundry, 243 nm lithography (180 nm minimum feature), 220-nm SOI on
8-inch wafers" on the passive / laser rows (printed wording with no foundry, kept as printed); empty on the ring
modulator (designed "on a standard silicon photonic platform", process of that chip not named).

- Lasers (`laser.tunable`, platform `other`): `double_ring_laser` (design 2: tuning about 32 nm 1545-1577 nm, threshold
  69-102 mA, output -19 to -3 dBm, Vernier ring FSRs 2.45 / 2.62 nm author_estimate); `single_ring_laser` (design 1,
  butt-coupled: 16 nm without mirror bias, up to 31 nm with the asymmetric mirror, threshold 73-88 mA, output -17 to -2
  dBm, 0.6 mW at 175 mA, ring FSR > 20 nm author_estimate); `single_ring_laser_ball_lens` (1.4 mW at 175 mA, threshold
  42 mA best, up to 2 dBm best, linewidth about 180 kHz to 14 MHz and RIN -139 to -118 dB/Hz at 1.5 GHz read from Fig.
  5(c) / 5(d)); `tx_laser` (> 20 nm 1551-1572.6 nm ring only, up to 30 nm with the mirror, SMSR 30.1-50.5 dB, about
  -5 dBm). Output powers in the output waveguide are `derived` (the paper normalizes by the grating-coupler loss, p.5).
- `cmp_lit_valicourt2017_ring_modulator` `modulator.ring`, `soi`: static ER 20 dB (standalone) and about 11 dB (in the
  transmitter), Q 1.4e5 (loaded, unqualified), small-signal bandwidth > 23 GHz, dynamic ER 6-8 dB, 40 Gb/s and 25 Gb/s
  (1550-1570 nm) below HD-FEC, extra 4.3 dB loss under modulation, R 20 um, slab 90 nm. Attributes:
  silicon_plasma_dispersion, plasma_dispersion, foundry_native, format, driver (no drive / electrode / Vpi convention
  stated, not entered).
- Mirrors (`reflector.loop_mirror`, MZI-loaded Sagnac, `test_structure` true): symmetric 2.3-63 % and asymmetric 10-63 %
  reflectivity at 1550 nm (measured, Fig. 2(c)); mirror IL about 2 dB author_estimate on the symmetric row only
  (judgment call 12).
- `cmp_lit_valicourt2017_vgc` (about 4 dB per coupler, 3-dB bandwidth > 45 nm) and `cmp_lit_valicourt2017_si_waveguide`
  (about 2.5 dB/cm, 220 nm Si, 3 um BOX).
- Not entered: tilted inverted taper (150 um, mode match to the 3 x 4 um RSOA mode; geometry only, no performance value);
  WPE variation -100 % to > +80 % and +185 % (relative to an average, no absolute WPE); output-power extinction > 15 dB
  via the mirror (laser-level); RSOA gain peak about 1585 nm under saturation (no amplifier centre-wavelength
  parameter); doping about 5e17 cm-3 (estimate); transmission results (100 km at 10 Gb/s, 15-20 km at 25 Gb/s); chirp
  (ref. [20]); footprints 0.2 x 1 mm2 RSOA, 0.3 x 1.8 mm2 Si chip (notes).

## Missing fab / facility orgs

None. All named orgs resolve: Intel Fab11x (alias of `org_intel`), CUNY ASRC NanoFabrication Facility, Harvard
University + Center for Nanoscale Systems. "Intel Silicon Photonics Product Division" (levy2024 p.9 acknowledgment,
fab) is covered by `org_intel` through the Fab11x statement; a unit-level alias (registry has "Intel Silicon Photonics
Solutions Group") could be considered in the org round.

## Registry gaps (value skipped + locator + proposed definition)

1. `main_beam_power_pct` (free_space_emitter): fraction of the total emitted power in the main beam (between its first
   nulls) at the stated steering angle. phare2018 72 % at 0 deg and "more than 72 percent" up to 60 deg (p.5, p.1).
2. `switching_time_us` (laser): time for a tunable laser to settle on the destination wavelength after the tuning
   signal edge (adjacent / non-adjacent channel, actuator and criterion in condition). lin2018 about 100 us and about
   250 us (p.7, Fig. 9).
3. `tuning_range_nm` for modulator: thermal resonance tuning range of a ring modulator. levy2024 Table I 11.5 nm (p.8).
4. Comb span in THz (`comb_span_thz`, laser / frequency_converter): full span of a comb printed only in frequency.
   song2024c 110 / 112.4 THz (p.2), 131-263 THz (p.2, p.6-7), 126-252 THz (p.3, p.6-7).
5. `soliton_yield_pct` (laser.comb / resonator): fraction of pumped modes giving a soliton state. song2024c 96 % (50 um
   pulley rings), > 88 % (other dissipation-engineered radii) (p.6, Fig. 3).

## Judgment calls for the auditor

1. levy2024 laser Fig. 4 values entered (D408: the figure and value sentences are not attributed to ref. [38]), although
   the section opens with "We have recently demonstrated ... [38]" and the Fig. 4(a) wavelengths differ from the Fig. 13
   transmitter spectrum. Alternative: D159 / D789-style removal of the four Fig. 4 rows (m5-m8 of the laser row:
   output power, uniformity, drift, threshold).
2. levy2024 energies (1.17 / 0.56 / 2.5 pJ/bit) not put on the MRM row: they include serializer and clocking or shared
   laser / SOA estimates (registry: totals including control electronics are not `energy_pj_per_bit`). The 0.56 pJ/bit
   data-path figure (driver + serializer) could be argued as driver-inclusive (daudlin2025 precedent).
3. levy2024 bandwidth > 50 GHz and 1.8 Vpp kept as author_estimate (stated, no data shown).
4. phare2018 platform `soi`: the paper states Si waveguides 250 nm thick under 1 um cladding oxide but does not print
   the substrate / buried oxide (D422 reading). Fab empty (two-affiliation fabricator, "performed in part at" CUNY ASRC
   used as facility only).
5. phare2018 beam FWHM 1.6 deg `measured`: printed as the beam width "limited by the diffraction from the 49.6 um wide
   aperture", which equals the diffraction-limit value; could be read as computed.
6. phare2018 emitter-array crosstalk as a separate `waveguide_platform.other` row with a simulated value (fabricated
   structure, D80e); phase-shifter row whose only performance value is the > 2 pi capability (author_estimate).
7. song2024c: one design row for the Fig. 1 and Fig. 2(c) 50 um pulley rings (identity not stated; 410.15 vs 410.6 GHz);
   Fig. 1(b) simulation-input geometry entered as `author_estimate` (not design_target: the Methods say simulations use
   a width 0.1 um below the design); 72 deg sidewall `measured` (SEM); three 30.3 um rings kept as three rows (different
   dispersion); no comb rows for the Fig. 4(b)-(c) and Fig. 2(b) rings (no comb value printed beyond the FSR).
8. lin2018 < 1 dB InP-TriPleX coupling entered as author_estimate although the sentence cites ref. [9] for the
   spot-size converters (D80i borderline: the value is stated for this laser's interface).
9. lin2018 40 kHz and < 10 kHz linewidths `derived` (the authors' conversion of the -20 dB width and of the white FM-noise
   level); < 80 kHz and about 35 kHz `measured`.
10. valicourt2017 output powers "into the output waveguide" `derived` (normalized by the measured grating-coupler loss);
    transmitter -5 dBm `measured` with ref_plane unspecified.
11. valicourt2017 "extra 4.3 dB loss under modulation" entered as modulator `insertion_loss_db` (device_total, condition
    explains it is a modulation loss relative to the unmodulated laser output).
12. valicourt2017 mirror IL about 2 dB placed on the symmetric mirror only (stated in the symmetric-mirror paragraph;
    coverage of the asymmetric mirror not stated); 0.6 mW butt-coupled reference placed on the single-ring laser row.
13. valicourt2017 Fig. 4 panel assignment: the text and the caption disagree; the printed per-design numbers are used.
