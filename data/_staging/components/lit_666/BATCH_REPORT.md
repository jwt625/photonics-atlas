# lit_666 batch report

Distilled 2026-12-19. Papers: lit:fontaine2012, lit:sekoguchi2014, lit:liu2014b, lit:qiu2013, lit:hummon2018,
lit:savchenkov2007. All six cached texts match their source rows (page-1 titles checked; savchenkov2007's title differs only
by the "fi" ligature in "finesse"). No existing rows for any of the six papers in `data/components/`. Totals: 17 components,
104 metrics, 0 attributes (no modulators). Validation: `merge_component_staging.py data/_staging/components/lit_666
--dry-run` -> +17 components, +104 metrics, 0 errors, no warnings on this batch's rows. Helper script: scratchpad
`lit_666/build.py`. Notes grepped for decision ids, rule numbers, batch ids and e-mail addresses: none.

## fontaine2012 (Opt. Express 2012, photonic-lantern geometry for SDM) - 6 components / 20 metrics

Pure simulation paper (scalar BPM, modal analysis, transfer-matrix SVD); all rows `row_kind: design`,
`mode_converter.mdm_mux` (birks2012 / chen2014e lantern precedent), platform empty (fabrication by fiber bundling or laser
inscription only proposed, p.6; no material fixed; indices n0 1.435 / n1 1.44 / n2 1.445 in core_material).

- `_pl_3core_triangle_adiabatic`: CPL 0 dB and MDL 0 dB (approx; "rounded to within 0.1 dB numerical error", p.8, Fig. 4),
  10 mm taper (0.012 rad), n_inputs 3, n_outputs 1.
- `_pl_3core_triangle_diabatic`: CPL 1.5 dB, MDL 0.5 dB (0.12 rad, 1 mm; Fig. 5).
- `_pl_3core_linear`: CPL 1.76 dB (throughput 2/3, modal analysis, Fig. 3(b)).
- `_pl_12core_a` (3 + 9 cores): CPL and MDL < 0.5 dB at 37 um effective diameter (p.10); < 0.1 dB at 26 um (Fig. 6(c)
  panel labels).
- `_pl_12core_b` (4 + 8 cores): best CPL 0.37 dB (11/12; Fig. 6(c) label rounds to 0.4 dB).
- `_pl_51core_d` (21, 16, 8, 5, 1): CPL 0.086 dB.
- Wavelength: the paper never states a simulation wavelength. Three-core rows: `c_band` inferred (Sec. 4.3 names the
  C-band as the three-core lantern's operating range); 12- and 51-core rows: `band: unspecified` with note.
- Not entered: infinite MDL of the linear, 12-core B and 51-core D lanterns (no finite value); 51-core lantern C ("can be
  lossless", no number; mentioned in the D note); 15-core arrangements (Fig. 2, mode pictures only); the 60-port example
  (59/60 = 0.07 dB) is an illustrative calculation, not a design.
- Fab / facility: none (no device).

## sekoguchi2014 (Opt. Express 2014, Si heterostructure nanocavity Q ~9 million) - 2 components / 21 metrics

- `_hetero_qdes58m` (a1 425 nm, delta a 3 nm, ~1630 nm): q_loaded at four humidity steps (Table 1: 4.86 / 5.09 / 4.48 /
  5.08 million, measured, photon-lifetime method), design Q ~58 million and Qin ~1.4e8 (simulated), lattice constant 425 nm,
  hole diameter 220 nm (derived from r 110 nm), slab 220 nm.
- `_hetero_qdes20m` (a1 410 nm, delta a 4 nm, ~1570 nm): Table 2 ranges before DHF (2.02-4.04 million, n 9) and after DHF
  (3.42-7.04 million, n 6), record 9.05 million with photon lifetime 7.54 ns (best; another DHF-treated chip of the same
  Qdes ~20 million design, wavelength 1570 inferred), design Q ~20 million and Qin ~1.4e8 (simulated), three `q_absorption`
  rows (author_estimate: 8.06e6 from 1/Q_abs 1.24e-7 before DHF; 7.69e7 from 0.13e-7 after DHF; 7.2e6 for standard air at
  RH 40 %), geometry as above.
- Judgment calls: (1) unqualified Qexp entered as `q_loaded` (it includes the excitation-waveguide coupling), method
  `direct`, as asano2017 / taguchi2011; (2) the 9.05 million cavity kept on the Qdes 20 million row (the paper names that
  design; exact chip not identified); (3) platform empty: 220 nm Si slab, air-bridge or oxide support not stated
  (taguchi2011 precedent); (4) Q_abs values `author_estimate` (rest on the FDTD disorder model and stated assumptions).
- Not entered: Avg(1/Q_imp) 2.89e-7 / 1.78e-7 and S.D. values (reciprocal loss, Q ranges entered instead); Avg(1/Q_scat)
  1.65e-7 (scattering-limited Q, no parameter); hole disorder sigma_hole 0.47 nm (fit of an FDTD model, no parameter); humidity
  increase of 1/Q_imp 2.68e-8 between RH 5 % and 74 % and the derived water-layer thickness / molecule counts (no
  parameter); Fig. 1 history of L3 / DH / MH cavities (earlier work of the authors, refs. 2-8).
- Fab: empty ("fabricated using the procedure previously reported in [9]", passive, no org; authors at Kyoto University
  and Osaka Prefecture University). Facility: none.

## liu2014b (Optica 2014, mode coupling in normal-dispersion SiN rings) - 4 components / 22 metrics

- `_sin_ring_25ghz` (resonator.ring, sin, 5.92 mm finger-shaped path): q_loaded ~1e6 / ~0.3e6 (modes 1 / 2, measured),
  q_intrinsic ~1.7e6 / ~0.35e6 (author_estimate: coupling regime not shown to be determined from data), wavelength
  1546.1-1546.5 nm read from the Fig. 2(b) inset axis (inferred); FSR ~24.8 / ~24.4 GHz; D2/2pi ~474 kHz (derived, printed
  without sign while the paper states normal dispersion; entered as printed with note); local |D2| < 20 MHz at the 1562 nm
  crossing (derived); linewidth ca. 200 MHz (author_estimate, origin not stated); path 5920 um, width 2000 nm, thickness
  550 nm.
- `_lensed_fiber_coupling` (fiber_chip_coupler.edge): fiber-to-fiber ~5 dB (measured, scope fiber_to_fiber, C band
  inferred from the Fig. 2(b) spectrum).
- `_sin_ring_75ghz` (resonator.ring, drop-port, 1.97 mm): FSR ~74.7 / ~72 GHz; local D2 > 200 MHz near 1563 nm
  (author_estimate); geometry.
- `_type1_comb_75ghz` (laser.comb, same physical resonator, one row per class): repetition rate < 75 GHz ("slightly under
  75 GHz"), > 20 comb lines (1.6 W at 1562.62 nm), pulse ~2.7 ps FWHM (derived, from the autocorrelation of 15 filtered,
  EDFA-amplified lines; deconvolution not stated).
- Not entered: simulated dispersion D ~-156 / -160 ps/nm/km and the local D > 5000 ps/nm/km (no ps/nm/km parameter;
  gvd_ps2_per_km does not convert D); mode-coupling strengths |kappa| 6.50e9 / 8.25e9 / 1.65e9 / 1.50e10 1/s at 1532 /
  1542 / 1552 / 1562 nm (Table 1; no parameter); mode-coupling model inputs of Fig. 1 (model, not a device; its Q values
  repeat the measured ones); 1.75 W pump (setup input; no threshold stated); L-L simulation autocorrelation 4.53 ps vs
  3.6 ps (model); Fig. 8 230 GHz resonator (re-examined data of the authors' earlier paper, ref. 20); comb intensity noise
  (below the setup floor, no number).
- Fab: empty (passive "fabricated"; Birck Nanotechnology Center appears only as an affiliation, not as a facility
  statement). Facility: none.

## qiu2013 (Opt. Express 2013, Si mode (de)multiplexer from multimode grating-assisted couplers) - 3 components / 33 metrics

- Design only: `_mgacc_te1` / `_te2` / `_te3` (mode_converter.mdm_mux, soi, SiO2 clad), one row per grating design
  (period 303 / 314 / 333 nm, coupling length 250 / 150 / 90 um). Each: single-multiplexer drop 3-dB bandwidth (4 / 7.6 /
  12.8 nm), channel insertion loss (0.2 / 0.34 / 0.21 dB, device_total = mux + bus + demux), channel 3-dB bandwidth (3.7 /
  7.6 / 11.8 nm), demux crosstalk (26.8 / 22.6 / 30.3 dB), through-port extinction ~18 dB, and geometry (period, coupling
  length, gap 300 nm, access width 450 nm and bus width 1700 nm as two `width_nm` rows with the waveguide named in
  condition, Si 220 nm). All simulated, TE, 1550 nm.
- Judgment call: crosstalk assignment conflict. Body p.7 ties 22.6 dB to the channel 2 demultiplexer (Fig. 8, consistent
  with the figure) and 26.8 / 30.3 dB to channels 1 / 3; the conclusion p.8 lists 22.6 / 26.8 / 30.3 dB for channels 1 / 2 /
  3. Body entered, conflict in the notes of the TE1 and TE2 rows.
- Not entered: spacing between adjacent coupling centre wavelengths > 40 nm (channel_spacing_nm not allowed on
  mode_converter); coupling coefficients vs corrugation width / position (Fig. 4, plots only); 3D FDTD runs with 28 um
  length (qualitative); 200 nm corrugation width (no fitting parameter: it is a grating bar in the gap, not a sidewall
  corrugation; kept in core_material); MMI splitter, modulator array and adiabatic taper of the link schematic (no values).
- Fab / facility: none (no device).

## hummon2018 (Optica 2018, SiN photonic chip for Rb laser stabilization) - 2 components / 8 metrics

- `_emc_grating` (free_space_emitter.grating_emitter, sin): beam 1/e2 diameter 120 um at the chip surface (measured,
  camera image 8 mm above the chip), design target ~100 um (author_estimate), divergence 4 mrad -> 0.229 deg (derived),
  emission angle ~3 deg (author_estimate, design or measurement not stated), waveguide 300 x 250 nm.
- `_edge_coupler` (fiber_chip_coupler.edge, sin): best -3 dB per facet from the loopback (derived, loopback_half; 780-795 nm
  inferred), fiber MFD ~5 um (specification).
- Not entered: ~50 % of the diffracted power in the main beam (no parameter); guided mode 1/e2 diameter ~500 nm in the
  waveguide (no waveguide performance row; geometry-only waveguide not a row); back-reflection "several percent" with a
  flat array and >= 100x suppression with the 8 degree array (no absolute value); MEMS Rb vapor cell, DBR laser, frequency
  stability 1e-11, light shift -60 kHz/uW, accuracy ~1e-9 (system / atomic results and setup equipment, not components).
- Fab: empty (design and fabrication deferred to ref. 26; no fabrication statement; NIST CNST appears only as an
  affiliation). Facility: none. Note for the coordinator: kim2018a (the ref. 26 paper, already merged) has fab
  `org_center_for_nanoscale_science_and_technology` from its own fabrication statement; not copied here (rule: this
  source's statement only).

## savchenkov2007 (Opt. Express 2007, CaF2 WGM resonator with ten million finesse) - 0 rows

- Stopped on scope: the device is a 4.5 mm diameter, 0.5 mm thick mechanically polished CaF2 whispering-gallery disk
  (p.3), annealed and repolished; a discrete polished crystalline bulk resonator, out of the atlas scope (same treatment as
  savchenkov2008 and the MgF2 disks). Values not entered: Q 1.2e10 / 6.7e10 after the first / third annealing step,
  Q (7.9 +/- 0.5)e10 and (3 +/- 1)e11, finesse > 1e7 at 1.55 um.

## Missing fab / facility orgs

None: no paper in this batch states a fabricating org or acknowledges a facility.

## Registry gaps (proposed)

- `mode_coupling_rate_ghz` (resonator): inter-family mode-coupling strength |kappa| / 2pi at an avoided crossing (liu2014b
  Table 1, p.4: 6.50e9 to 1.50e10 1/s at 1532-1562 nm).
- `q_scattering` (resonator): scattering-limited Q from a disorder model (sekoguchi2014 p.8: Avg(1/Q_scat) 1.65e-7).
- `dispersion_ps_per_nm_km` for waveguide / resonator mode dispersion D (liu2014b p.3-4: -156 / -160 ps/nm/km simulated,
  > 5000 ps/nm/km local); currently only beta2 (gvd_ps2_per_km) and D2 exist and D is not converted.
- `main_lobe_power_fraction_pct` (free_space_emitter): fraction of the emitted power in the main beam (hummon2018 p.3,
  about 50 %).
