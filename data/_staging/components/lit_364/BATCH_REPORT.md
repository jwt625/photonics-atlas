# Batch lit_364 report

Distilled 2026-11-30 under the pic-component-distill skill (Contracts v4-v7, DevLog-007 rulings through D869).
Papers: lit:kues2017, lit:tsuchizawa2010, lit:baba2013, lit:wang2011, lit:simard2012. Page-1 titles match the source
rows. kues2017 is the accepted-manuscript repository copy of the listed Nature paper (kept, noted on its row). The
IEEE download stamp on tsuchizawa2010 / wang2011 / simard2012 pages was ignored.
Validation: `merge_component_staging.py data/_staging/components/lit_364 --dry-run` -> +15 components, +119 metrics,
0 errors (the two warnings are on rows of other batches).

| paper | components | metric rows |
|---|---|---|
| kues2017 | 1 | 1 |
| tsuchizawa2010 | 5 | 21 |
| baba2013 | 1 | 11 |
| wang2011 | 5 | 46 |
| simard2012 | 3 | 40 |
| total | 15 | 119 |

## kues2017 (On-chip generation of high-dimensional entangled quantum states, Nature 2017; repository copy)

1 component / 1 metric: `cmp_lit_kues2017_glass_microring` (`resonator.ring`, platform `glass`), FSR ~200 GHz
`author_estimate` (p.3 uncited, p.18 Methods "FSR = 200 GHz").

Not entered:
- p.15 Methods device sentence: FSR 200 GHz, Q-factor 235,000, mode converters to PM fibres with coupling loss
  < 1.6 dB per facet. The sentence carries ref. 17 = Reimer et al., Science 2016, the authors' own earlier paper on
  the same device: restated values (D259, D80i). This paper shows no ring characterization of its own.
- Photon spectral linewidth ~800 MHz and coherence time ~0.6 ns (p.4): photon-pair properties, not a measured
  resonance width (D250).
- Schmidt number bounds (9.4, 10.45 +/- 0.53), g2 1.92 +/- 0.03, Bell visibilities 83.6 / 86.6 / 86.4 %, tomography
  fidelities 88.5 / 80.9 / 76.6 %: quantum-state metrics, no parameter.
- Coherent-control setup losses (14.5 dB total: notch filter 1 dB, programmable filters 4.5 / 5.5 dB, EO phase
  modulator 3.5 dB) and fibre-link losses (20 km SMF ~4.5 dB, 4.2 km DCF 3.6 dB): purchased setup equipment (rule 13).
- Sideband power transfer 11 % / 8 % / 4 % (p.18): property of the bulk EO modulator drive, setup equipment.

Orgs: fab `org_city_university_of_hong_kong` + `org_xian_institute_of_optics_and_precision_mechanics` from the author
contributions "B.E.L. and S.T.C. designed and fabricated the integrated device" (p.12-13; xu2021e precedent). No
facility. No missing orgs.

## tsuchizawa2010 (Monolithic integration of Si-, Ge- and silica-based devices, JSTQE 2011, invited)

5 components / 21 metrics:
- `cmp_lit_tsuchizawa2010_siox_waveguide` (`waveguide_platform.straight`, `silica`, 5): cutback loss 0.57 dB/cm TE and
  0.82 dB/cm TM at 1545-1555 nm (Fig. 15), film indices 1.515 / 1.47 (`author_estimate`, wavelength not stated),
  3 um thermal SiO2 undercladding.
- `cmp_lit_tsuchizawa2010_rib_ssc` (`fiber_chip_coupler.edge`, `silica`, 8): 0.73 dB per facet (cutback, derived;
  see judgment call 2), Si taper 300 um / 80 nm tip, Si 200 nm, slab 100 nm, SiOx overlay 3 x 3 um (Fig. 16 labels),
  3 um BOX.
- `cmp_lit_tsuchizawa2010_rib_lensed_facet` (`fiber_chip_coupler.edge`, `soi_rib`, 2): 7.5 dB per facet without SSC
  (lensed fiber, core expanded to 3 um), facet width 3000 nm.
- `cmp_lit_tsuchizawa2010_rib_si_wire` (`waveguide_platform.straight`, `soi_rib`, 5): 3.96 dB/cm (set with SSCs) and
  2.63 dB/cm (set without), slopes printed in the Fig. 17 fit labels; 200 nm Si, 100 nm slab, 3 um BOX.
- `cmp_lit_tsuchizawa2010_rib_channel_step` (`waveguide_platform.other`, `soi`, 1): ~0.2 dB step loss, FDTD
  (`simulated`, fabricated row per D80e).

Not entered and why (D789 section-level reading of an invited progress review; D259 / D408):
- Sec. II-A Si wires and MMI: "recent propagation loss values around 1-3 dB/cm" (p.2, generic statement next to
  ref. [28]); MMI sizes 2.6 x 1.8 / 5.7 x 2.4 um and ~0.4 dB excess loss (ref. [1]).
- Sec. II-B Ge PD (introduced with ref. [25]): 60 nA at -1 V, 15 mA/cm2, -41 dBm minimum detectable power, 0.8 A/W,
  Fig. 4 cutoff frequencies.
- Sec. II-C Si VOA (refs. [32], [33]): > 30 dB attenuation, 2 ns rise / fall; VOA-PD integration (refs. [25], [35]):
  eight-PD responsivity / dark current (Fig. 7), reference losses 0.7 / 3.3 / 7 dB, 130 MHz synchronous cutoff.
- Sec. II-D feedback stabilization (2.7 dB output deviation over 22 dB input, 2 dB after a 9.4 dB step, 50 ns 3-dB
  recovery): system with an off-chip feedback circuit, no component parameter.
- Sec. III-A SiOx film index range 1.47-1.60 and deposition rate vs O2 flow (Fig. 14): material process data.
- Sec. III-C VOA-AWG (ref. [45]): 16 channels, 200 GHz spacing, 500 um minimum bend radius, 15 x 8 mm, < 15 ns.
- Rib width of the Fig. 17 waveguides: not stated in Sec. III (600 nm only in the reproduced Sec. II-C).
- SiOx test-waveguide core size printed "3 um2": not entered as width / thickness (the SSC overlay is labelled
  3 x 3 um in Fig. 16 and entered there).

Orgs: fab `org_ntt` on all rows (first-person "we made SiOx waveguides", p.6; "we etched the Si slab and fabricated
channel-type adiabatic tapers for the SSCs", p.7; all authors NTT Microsystem Integration Laboratories, alias in the
registry). The Ge growth "carried out at the Wada Laboratory, University of Tokyo" (Acknowledgment) applies only to
the Ge PD, which is not entered: no org needed. No missing orgs.

## baba2013 (50-Gb/s ring-resonator-based silicon modulator, Opt. Express 2013)

1 component / 11 metrics: `cmp_lit_baba2013_ring_sidewall_grating` (`resonator.ring`, `soi_strip`): Q 4300 (derived,
= 1548 nm / 0.36 nm), FWHM 0.36 nm, FSR 8.46 nm, resonance ~1548 nm, DC resonance tuning 1.15 nm/V at 0.92 V forward
bias (1150 pm/V, derived), corner radius 5 um, gap 200 nm, core 450 x 220 nm, 1 um SiO2 cladding, fin pitch 284 nm.

Not entered and why:
- Modulator metrics (rule 2): VpiL 0.011 V cm (DC) and 0.28 V cm (25 GHz), 50 / 44 Gb/s with 1.96 / 1.87 Vpp,
  dynamic ER 4.58 / 4.8 dB, IL 5.2 / 5.3 dB, small-signal responses (Fig. 3), off-resonance fiber-to-fiber loss
  "about 7 dB". No EO-atlas row exists for 10.1364/OE.21.011869: EO-atlas candidate.
- Coupling length 3 um and 13 % power coupling: design for critical coupling, but the measured device was the one
  of a 2-6 um coupling-length series that met critical coupling (p.3); its length is not stated (D159, notes).
- Sidewall-grating stopband "expected around 1460 nm" (design expectation); doping levels (notes).

Orgs: fab `org_national_institute_of_advanced_industrial_science_and_technology` and facility
`org_tia_super_clean_room` from "fabricated in the Super-Clean-Room at AIST Tsukuba west" (p.4; D448; judgment
call 4). Acknowledgment is JSPS FIRST funding only. No missing orgs.

## wang2011 (Uniform and sampled Bragg gratings in SOI strip waveguides, PTL 2011)

5 components / 46 metrics: one `reflector.bragg` row per designed corrugation width 10 / 15 / 20 / 25 / 30 nm
(`soi_strip`, fab `org_imec` + `org_epixfab`, process "IMEC ePIXfab, 193 nm DUV lithography, single mask"):
- Bandwidth as `stopband_width_nm`, level not stated (D714 / D771): 0.8 nm (10 nm, text), 1.8 nm (20 nm, Fig. 4
  label), 1.4 / 2.4 / 3.5 nm (15 / 25 / 30 nm, Fig. 4 measured points, `extracted_from_figure`).
- Stopband centers 1497.6 / 1495.3 / 1492.5 nm and transmission-dip depths ~20.5 / ~24.5 dB (10 / 15 nm) read off
  Fig. 3(b); the 20 nm dip is too noisy for a depth.
- Fabricated corrugation ~20 nm (SEM, Fig. 1) on the 25 nm-design row (`measured`).
- Geometry on every row: corrugation (design), period 310 nm, fill factor 0.5, length 620 um, width 500 nm, Si 220 nm,
  BOX 2 um.

Not entered and why:
- Sampled gratings (Sec. III, Fig. 6; designed corrugation 20 and 40 nm; Z1 6.2 um = 20 periods, Z0 62 um, sampling
  duty 0.1, 10 sampling periods in 620 um): reflection-peak spacing ~4.2 nm, group index ~4.32 from that spacing,
  10 peaks in the 3-dB envelope, "10 usable peaks over more than 40 nm" (p.3). No `reflector` parameter holds a comb
  peak spacing, peak count or group index, so the two sampled designs would be geometry-only rows (not rows, D49).
  Registry gap below.
- Simulated bandwidths of ideal square / sinusoidal / triangle corrugations (Fig. 4) and the 5 nm "effective
  corrugation" (design analysis); "loss introduced by the gratings is negligible" (qualitative).

Orgs: CMC Microsystems thanked "for making this project possible" (p.3): not a fabrication statement (wang2012 /
simard2013 precedent), not entered. No missing orgs.

## simard2012 (Apodized silicon-on-insulator Bragg gratings, PTL 2012)

3 components / 40 metrics (`reflector.bragg`, platform `soi`, fab empty):
- `cmp_lit_simard2012_ibg_unapodized` (9): SLSR ~8 dB measured and ~12 dB design (8 + 4 dB, `simulated`), retrieved
  mean Bragg wavelength ~1539.4 nm (Fig. 2(b)), geometry.
- `cmp_lit_simard2012_ibg_superposition_apod` (15) and `cmp_lit_simard2012_ibg_phase_apod` (16): Table I per sample
  (#1-#3): Rmax converted to `reflectivity_pct` (`derived`, printed dB in notes) and SLSR (`measured`); the Table I
  "Design" row (-9.0 dB -> 12.6 %, 33.3 dB) as `simulated` on both rows; retrieved mean Bragg wavelength of sample #1;
  geometry (period 858.24 nm, fill factor 0.25, 30 nm recess, 2000 um, 1200 nm, 220 nm); phase-modulation period
  17.5 um as a second `period_nm` row (17500 nm, derived).

Not entered and why:
- Table I BW3dB / BW5dB in GHz (design 25.4 / 32.1; superposition 34.5 / 45.3, 48.2 / 61.8, 30.7 / 40.7; phase
  25.8 / 32.6, 24.9 / 31.5, 25.8 / 33.2 GHz): `bw_3db_ghz` is not allowed on `reflector` and there is no 5-dB width
  parameter; converting to nm would need the unstated absolute wavelength. Registry gap below; values in notes.
- Delta n profiles (Figs. 2(c)-4(c)), satellite peaks at about +/-15 nm (not shown), grating couplers (70 nm etch,
  no performance), tapers (no performance).

Orgs: fab empty ("The devices were fabricated on a 220 nm thick silicon layer wafer using a 193 nm DUV
photolithography equipment", p.2, names no org; authors at Universite Laval / COPL and TeraXion, D80b). No facility
(funding acknowledgments only). No missing orgs.

## Judgment calls for the auditor

1. kues2017 FSR ~200 GHz kept as `author_estimate`: the p.3 and p.18 statements carry no citation, but the paper
   never measures the ring and its p.15 device sentence (same 200 GHz, plus Q 235,000 and < 1.6 dB per facet) cites
   the authors' own Science 2016 paper (ref. 17). Alternative: delete the row (0 rows for kues2017) under D259.
2. tsuchizawa2010 Fig. 17 conflict: the text calls 0.73 dB and 7.5 dB "the coupling loss for two connections", but
   the printed fit intercepts are 1.47 and 15.07 dB, i.e. 0.73 / 7.5 dB are per connection. Entered 0.73 / 7.5 dB
   `per_facet`, `derived` (halving), with the conflict in notes (D417). Alternative: scope `unspecified`.
3. tsuchizawa2010 section-level reading (D789): Sec. II and III-C out (introduced with refs. [1], [25], [32], [33],
   [35], [45]); Sec. III-A (SiOx waveguides) and III-B (rib SSC) kept because no attribution is printed. The SSC fab
   statement used for org_ntt sits in Sec. III-C (the [45] section); it is a process description, not a value.
4. baba2013 facility: "Super-Clean-Room at AIST Tsukuba west" mapped to `org_tia_super_clean_room` (konoike2020 /
   konoike2022 equate AIST SCR with the TIA Super Clean-Room of AIST); fab AIST as the stated place (D448).
5. baba2013 DC resonance tuning 1150 pm/V kept on the ring row (D643 / D835), although it is the input of the
   authors' DC VpiL.
6. wang2011 bandwidths entered as `stopband_width_nm` "level not stated" (D714 / D771); the Fig. 4 15 / 25 / 30 nm
   points are figure reads. Sampled-grating designs have no row (registry gap).
7. simard2012 Table I Design row entered on both apodized rows (the same Gaussian design for both schemes, not one
   representative row of a family).
8. simard2012 platform `soi` (strip / rib not stated); tsuchizawa2010 rib-channel step `soi` (dai2012 precedent).

## Registry gaps

- `bw_3db_ghz` on `reflector` (simard2012 Table I, 7 values incl. design; p.3) and a 5-dB width (`bw_5db_ghz`,
  "full width 5 dB below the peak reflection, in frequency"; 7 values, p.3 Table I).
- Comb-peak spacing of a sampled grating on `reflector` (wang2011 ~4.2 nm, p.3; proposed: allow `fsr_nm` on
  reflector, "spacing of the reflection peaks of a sampled / superstructure grating"), the number of usable peaks
  (allow `n_channels` on reflector, 10 peaks in the 3-dB envelope, p.3) and `group_index` on reflector (wang2011
  ~4.32 derived from the peak spacing, p.3).
- Index contrast of a silica-type waveguide (`index_contrast_pct`, tsuchizawa2010 SiOx ~3 %, p.6-7): single value,
  low priority (the core / cladding indices are entered).

## Missing orgs

None. Every fab / facility org named for an entered row is in the registry (org_ntt alias "NTT Microsystem
Integration Laboratories", org_imec, org_epixfab, org_city_university_of_hong_kong,
org_xian_institute_of_optics_and_precision_mechanics, AIST, org_tia_super_clean_room).
