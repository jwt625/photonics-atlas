# Batch lit_577 report

Distilled 2026-12-11. Papers: jinguji1996a (JLT 1996), nishi1993 (PTL 1993), soref1998 (PTL 1998), wiesmann2000
(PTL 2000); all IEEE, restricted_local_only. Totals: 7 components, 30 metric rows, 0 attribute rows (no modulator
rows). Validation: `merge_component_staging.py data/_staging/components/lit_577 --dry-run` -> +7 components,
+30 metrics, +0 attributes, errors 0 (the 5 duplicate-value warnings printed belong to other, merged papers).
Page-1 titles of all four cached texts match their source rows; no correction / erratum; no garbled-text flag.
Two-column fragments (jinguji1996a tables and figure labels, wiesmann2000 birefringence) were read from the page
renders / embedded rasters. No paper had existing rows in `data/components/`.

## jinguji1996a (synthesis of two-port IIR delay-line filters with ring waveguides, NTT; theory only)

- Components 5 / metrics 15, all `row_kind: design`, class `wdm.cascaded_mzi` (lattice of symmetric MZIs, each
  loaded with one 100 ps ring), platform empty (no platform stated for the designs; precedent: the merged companion
  paper jinguji1996, whose 10 GHz frequency multiplexer design row has platform empty and was added by its audit).
  - `elliptic5_design`: fsr 10 GHz (`author_estimate`, set by the 100 ps ring delay, p.8), stopband attenuation
    > 40 dB as `crosstalk_db` (simulated, p.8 Fig. 4 / p.9; jinguji1996 precedent for stopband attenuation of a
    design filter), 5 stages.
  - `butterworth6_design`: fsr 10 GHz, 6 stages.
  - `maxflat_gd4_design`: fsr 10 GHz, 4 stages, flat-top group delay ~200 ps read from Fig. 6 (simulated, relative
    delay axis, band unspecified).
  - `gdd_equalizer8_design`: fsr 10 GHz, 8 stages, dispersion ~16600 ps/nm at 1550 nm (printed "estimated
    equalization ability", simulated; linear regions ~3.6 GHz wide near +/- 2.5 GHz, opposite slopes, sign not
    printed).
  - `channel_selector9_design`: fsr 10 GHz, 9 stages, 5 FDM channels, channel spacing ~2 GHz read from the Fig. 8
    arrows (`extracted_from_figure`).
- Not entered: elliptic passband ripple < 0.3 dB and pass / stop edges 0.308 fp / 0.265 fp (no ripple or
  edge-frequency parameter; in notes); Butterworth design points -0.5632 dB at 0.1 fp and -15 dB at 0.15 fp (no
  parameter; in notes); a 3-dB width from Fig. 5 (the plotted passband is not centred on 0 GHz while the text puts
  the -0.5632 dB point at 0.1 fp, so a figure read would be unreliable); Fig. 6 power-transmittance shape and
  Fig. 7 / Fig. 8 transmittance levels (no stated spec, linear axes); Table I-V coupler angles and phase shifts (no
  registry parameter for coupler angles on this class; in notes by table); Sec. V tolerance study (0.01 pi errors
  keep ~20 dB stopband, 0.001 pi needed for the ideal shape) and waveguide-loss study (< 0.5 dB/cm acceptable) on the
  elliptic design: no parameter, in the elliptic row notes; Sec. V-C phase-shift tuning relation (formula, no
  value); p.13 "minimum ring diameter about 3 mm with current PLC technology, maximum period about 22 GHz" (a
  general technology statement, no component of the paper); the "typical PLC loss < 0.1 dB/cm" (p.12, cited
  ref. [28]).
- Fab / facility: none (no fabrication).
- Judgment calls: (1) design rows kept although the examples are abstract transfer-function syntheses, following
  the jinguji1996 precedent; every row carries fsr_ghz as its performance metric, three rows have a second
  performance value. (2) Text misprint on p.9 (Fig. 5 called "fifth-order elliptic") noted on the Butterworth row.
  (3) The max-flat group delay entered on a relative axis with that caveat in condition and notes; an auditor may
  prefer to drop it.

## nishi1993 (polarization-controlled free-space PI-LOSS photonic switch, Fujitsu Laboratories; architecture proposal)

- Components 0 / metrics 0.
- Not entered: everything. The paper proposes a switch architecture (LC polarization control devices, calcite
  beam-shifting crystals, half-wave plates) and a two-plane three-stage Clos network for 1000 x 1000; Table I gives
  only symbolic formulas (insertion loss, SNR, element counts in terms of N, Ls, Xs), Figs. 5-6 plot control points
  per path and routing-element lengths versus N (counts, no registry parameter). No device was built or measured,
  no numeric performance value is computed for a specific design, and the routing stages are bulk crystal parts.
- Fab / facility: none.

## soref1998 (proposed WDM crossconnect with active microring resonators, AFRL / MIT; design analysis)

- Components 0 / metrics 0.
- Not entered (rule on cited values): the worst-case fundamental loss 2.5 dB (4x4x4), 10.1 dB (8x8x8), 20.2 dB
  (8x16x8 / 16x8x16) is computed from the 7 % ON-state loss taken from ref. [2]; the crosstalk predictions -55.2 /
  -51.5 / -48.2 dB (and > 48 dB SXR in the abstract) are computed from the 60 dB OFF-state SXR read from
  ref. [2] Fig. 3(b) (and the 30 dB ON-state SXR from ref. [2] Fig. 3(a)); 0.05 dB OFF-state loss from ref. [3]
  Fig. 5; 3 V / 0.1 ns switching from the EA-modulator literature (ref. [4]); 3 um ring radius from ref. [5];
  30-40 dB crossing crosstalk (general statement). The 4x4x4 layout (64 dual-ring crosspoints, no crossings) is
  geometry only.
- Fab / facility: none.

## wiesmann2000 (duty-cycle-apodized surface-corrugated Bragg gratings in SiON, ETH Zurich / PSI / IBM Zurich)

- Components 2 / metrics 15.
  - `cmp_lit_wiesmann2000_apodized_bragg_6p5mm` (reflector.bragg, sion, 13 rows): reflection > 99.9 % and
    transmission dip > 30 dB over 0.22 nm (both polarizations, measured), stopband width 0.22 nm at that level,
    SLSR > 20 dB outside 1.36 nm (measured), TE / TM dip centres ~1536.5 / ~1536.7 nm (Fig. 3 reads), kappa 14 cm-1
    at 50 % duty cycle (`author_estimate`, origin not stated), realized kappa profile 0.7-13.6 cm-1 (Fig. 2 read),
    period 523 nm, etch depth 70 nm, duty-cycle range 0.1-0.5, length 6500 um (derived), SiON 2000 nm (derived).
  - `cmp_lit_wiesmann2000_uniform_bragg_6p5mm` (reflector.bragg, sion, 2 rows): SLSR > 20 dB outside 4.5 nm
    (measured; Fig. 4(b) shows measured and simulated curves), length 6500 um.
- Wavelength: no wavelength printed in the text; performance rows carry `c_band` `wavelength_inferred` from the
  Fig. 3 / Fig. 4 axes (resonance near 1536.5-1537 nm).
- Not entered: TE / TM resonance shift 0.2 nm and waveguide birefringence -2e-4 (no reflector parameter, see gaps;
  in notes); resonance agreement within 0.05 nm and polarization-independent strength across the set of uniform
  test gratings of different duty cycle (a set, no single design; `wavelength_spread_nm` not allowed for
  reflector); smallest ridge 50 nm and smallest coverable groove ~210 nm (about three times the etch depth)
  (process limits; `min_feature_rule_nm` not allowed for reflector); expected -25 dB sidelobes of future optimized
  gratings (simulation of an unspecified design); the integrated directional coupler that separates the reflected
  light (no value).
- Fab / facility: fab empty on both rows. The fabrication is described in first person ("we used", "we
  deposited", p.1-2) but no place is named, and the authors are at three orgs (ETH Zurich Electronics Laboratory
  and Laboratory for Electromagnetic Fields and Microwave Electronics, Paul Scherrer Institute Laboratory for
  Micro- and Nanotechnology, IBM Research Zurich Research Laboratory; p.1); IBM Zurich staff are thanked for
  "technical support" only (p.3), not for fabrication. No facility. All three parent orgs exist in the registry
  (`org_eth_zurich`, `org_paul_scherrer_institute`, `org_ibm_research_zurich`); no missing fab / facility org.
- Judgment calls: (1) reflection > 99.9 % kept `measured`: printed as the paper's own result, equivalent to the
  > 30 dB dip. (2) Uniform-grating 4.5 nm SLSR width kept `measured` although the sentence does not say whether it
  was read from the measured or the simulated curve of Fig. 4(b) (both shown; the measured trace reaches about
  -20 dB at the plot edges); an auditor may prefer `author_estimate`. (3) kappa 14 cm-1 `author_estimate`: the
  paper designs with cited coupling-coefficient relations and also reports a measured relation that deviates, so
  the origin of this one number is not stated. (4) Duty cycle = ridge (unetched tooth) width / period, which is the
  registry fill-factor definition; no conversion.

## Missing fab / facility orgs

None.

## Registry gaps

- `pd_wavelength_shift_nm` (or a reflector equivalent) on `reflector`: wiesmann2000 TE / TM Bragg resonance shift
  0.2 nm (p.3). Proposed: allow `pd_wavelength_shift_nm` for `reflector` (same definition, Bragg / stopband centre).
- Waveguide birefringence (n_TE - n_TM): wiesmann2000 residual channel-waveguide birefringence -2e-4 (p.3).
  Proposed `birefringence` (unit 1, sign as printed; classes waveguide_platform, reflector, wdm).
- Passband ripple: jinguji1996a elliptic design ripple < 0.3 dB (p.9). Proposed `passband_ripple_db` (wdm,
  reflector; peak-to-peak transmission ripple inside the stated passband).
- `wavelength_spread_nm` and `min_feature_rule_nm` on `reflector` (wiesmann2000 0.05 nm resonance agreement across
  duty cycles; 50 nm smallest ridge, p.1-2): low priority.
