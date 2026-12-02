# lit_373 batch report

Distilled 2026-12-02. Papers: steinmetz2008, hansryd2002, worhoff2009, liu2020f, miller2000a. Totals: 4 components /
30 metric rows. `merge_component_staging.py data/_staging/components/lit_373 --dry-run`: +4 components, +30 metrics,
0 errors (the two warnings are on merged rows of other batches).

Page-1 title check: every cached text matches its source row (no other paper, no correction / erratum).

## steinmetz2008 (Science 2008, laser frequency comb for astronomical spectrograph calibration): 0 components / 0 metrics

- `garbled_text_layer` flags only page 18 (supplement reference list); no values taken from it.
- The comb is an erbium-doped fiber mode-locked laser (frep 250 MHz, self-referenced) and the mode filter is a
  free-space Fabry-Perot cavity of two R = 99.87 % mirrors on piezo mounts. Fiber lasers are out of scope (Contract v4
  / D80f, D830 boyraz2004) and a bench-top mirror cavity is bulk optics (D411, D642, D706). Not entered: unwanted-mode
  suppression > 46 dB at m <= 20 (p.3), 43 dB at m = 22 and 60 dB detection limit at m = 5 (p.15 Fig. S2), filtered
  mode spacings 1-15 GHz, mirror reflectivity 99.87 % (p.14 Fig. S1), and the spectrograph calibration results
  (9 m/s RMS residual, 8 m/s/min drift; instrument-level, not component data).
- Orgs: none needed.

## hansryd2002 (IEEE JSTQE 2002, invited review of fiber optical parametric amplifiers): 0 components / 0 metrics

- Fiber-based OPAs in highly nonlinear fiber (HNLF) are fiber amplifiers: out of scope (Contract v4 / D80f; the
  ofc2026 M2E.4 row notes the HNLF multicast is not a component row). Most experimental numbers are credited to the
  authors' earlier papers (e.g. 39 dB net black-box gain, ref. [5], p.8) and would also fall under D259 / D408.
  Setup parts (90/10 pump-signal coupler with 10 dB signal loss, band-pass filters, EDFAs) are measurement equipment
  (rule 13). The HNLF was provided by Sumitomo Electric Industries and OFS Fitel Denmark (acknowledgement, p.13):
  supplier, not entered.
- Orgs: none needed.

## worhoff2009 (IEEE JQE 2009, sputtered Al2O3 and Al2O3:Er3+ waveguides, 5.4 dB gain): 2 components / 14 metrics

- `cmp_lit_worhoff2009_al2o3_slab_550c` (waveguide_platform.other, al2o3; 5 rows): moving-prism losses 0.11 dB/cm at
  1522 nm and 0.29 dB/cm at 633 nm (TE, Fig. 1(b)), TE refractive index 1.659 (633 nm) and 1.642 (1550 nm) (Table II),
  8 um thermal oxide.
- `cmp_lit_worhoff2009_al2o3er_channel_amp_6p4cm` (amplifier.rare_earth, al2o3; 9 rows): net gain 5.4 dB at 1533 nm
  (90 mW pump), 0.84 dB/cm, 41 nm net-gain band 1526-1567 nm (75 mW), gain threshold 24 mW, Fig. 5(a) peak about
  4.9 dB at 75 mW (figure read), length 6.4 cm, 700 nm film, ~20 nm etch, 8 um BOX.
- Not entered: channel-waveguide loss 0.21 +/- 0.05 dB/cm (220 nm etch) and the abstract's 0.2 dB/cm channel loss,
  both credited to the authors' earlier ref. [26] (rule 3, D259); Fig. 1(a) loss-versus-deposition-temperature series
  (process sweep, no printed values); Table I process ranges; Table II deposition rate, thickness / index uniformity
  and reproducibility, material birefringence 2e-4, stress -50 MPa (no parameter; listed in component notes); the
  0.58 / 0.57 dB/cm and 0.23 / 0.25 dB/cm literature values (cited, rule 3).
- Fab / facility: empty. Fabrication sentences are passive ("were fabricated", "has been developed") and all authors at
  the University of Twente is not enough (D80b). Acknowledged help with RBS (University of Utrecht) and lifetime
  measurements (University of Hamburg) is characterization staff thanks (D72). No missing orgs.

## liu2020f (Sci. China Phys. Mech. Astron. 2020, arXiv 2009.12900, Er3+-doped LNOI microdisk laser): 2 components / 16 metrics

- `cmp_lit_liu2020f_er_lnoi_microdisk_d150` (resonator.disk, suspended_lnoi; 4 rows): Q 1.05e5 at 1554.42 nm
  (Lorentzian fit, q_loaded), radius 75 um (from 150 um diameter), 600 nm film, 2 um oxide.
- `cmp_lit_liu2020f_er_lnoi_microdisk_laser` (laser.other, suspended_lnoi; 12 rows): pump thresholds 2.99 mW (974 nm
  pump) and 14.18 mW (1460 nm pump), slope efficiencies 4.117e-6 / 3.07e-6 entered as 4.117e-4 / 3.07e-4 %
  (derived), lasing lines 1531.6 / 1560.8 nm (974 nm pump) and 1531.2 / 1547.2 / 1561.2 / 1567.2 nm (1460 nm pump,
  Fig. 4(d) labels), output power about 37 nW and 48 nW (Fig. 4(c) / 4(e) reads, stored in mW).
- Fab `org_shanghai_jiao_tong_university` (first-person "we ... fabricated an erbium-doped LNOI microdisk", abstract
  p.1; all authors at SJTU). Facility: none. Crystal / wafer partners Shanghai Daheng Optics and Fine Mechanics Co.,
  Ltd. and Jinan Jingzheng Electronics Co., Ltd. (acknowledgement, p.6) are supplier notes (D428), not fab; Shanghai
  Daheng has no registry org, but only a supplier role, so no org request.
- Not entered: Q of the authors' earlier undoped microdisk (ref. [23], rule 3); lasing-wavelength drift with optical
  pump power 47.9 pm/mW (974 nm pump, Fig. 5(b)) and 3.95 pm/mW (1460 nm pump, below 27 mW, Fig. 5(d)) (registry
  gap, below); ~0.4 nm mode hop above 27 mW (no parameter); visible up-conversion spectra (Fig. 3).

## miller2000a (IEEE JSTQE 2000, "Optical interconnects to silicon", historical perspective): 0 components / 0 metrics

- Historical perspective with no device of its own: every device mentioned (first QCSE modulator, S-SEED / FET-SEED
  arrays, 60 000-beam switching system, VCSELs, QW diodes bonded to CMOS) is credited to cited work, and no device
  value is printed (D794 shekhar2024 / D781 wooten2000 precedent). Orgs: none needed.

## Judgment calls for the auditor

1. worhoff2009 net gain, gain per cm, 41 nm band and 24 mW threshold are `author_estimate`: the net gain subtracts the
   loss spectrum measured on the planar film before channel etching, and the equality of channel and planar loss is
   an assumption argued from the authors' cited ref. [26]. Alternative: `derived` (both inputs are own measurements,
   D166 / cai2021).
2. worhoff2009 moving-prism loss scoped by `method: cutback` (the output prism is moved to vary the propagation
   length); the gorin2008 scattered-light precedent used `direct`.
3. worhoff2009 slab loss rows keep the Fig. 1(b) values (0.11 / 0.29 dB/cm) and note the Table II rounding (0.1 / 0.3)
   and the 1522 vs 1523 nm wavelength discrepancy instead of separate rows.
4. worhoff2009 700 nm film `design_target` (ellipsometry is the general method, not stated for this sample).
5. liu2020f lasing lines 1547.2 / 1561.2 / 1567.2 nm entered from Fig. 4(d) peak labels with both pump powers in the
   condition (the trace assignment is not stated); the wavelength itself is printed, so D156 was not applied.
6. liu2020f slope efficiencies converted from the printed dimensionless 4.117e-6 / 3.07e-6 to % (derived); output
   powers read from the nW axes of Fig. 4(c) / 4(e), which conflict with the uW intensity axis of Fig. 4(b) (noted).
7. liu2020f platform `suspended_lnoi` (BOE-undercut silica pedestal, luo2017 precedent) on both D396 rows.

## Registry gaps

- `pump_induced_wavelength_shift_pm_per_mw` (laser, resonator): lasing / resonance wavelength shift per mW of optical
  pump power (self-heating of an optically pumped device), pump wavelength and line in condition. Skipped values:
  liu2020f 47.9 pm/mW (974 nm pump, p.5, Fig. 5(b)) and 3.95 pm/mW (1460 nm pump, p.5, Fig. 5(d)). Alternative: widen
  `tuning_efficiency_pm_per_mw` to "device input power (electrical or optical pump)".
- `upper_level_lifetime_ms` (amplifier, laser): measured luminescent lifetime of the gain transition of a rare-earth
  doped gain medium (transition, dopant concentration and method in condition). Skipped: worhoff2009 4I13/2 lifetime
  as long as 7 ms (p.1 abstract) and 6.5-7.5 ms at 2-8e19 cm-3 (p.5).
- `emission_cross_section_cm2` / `absorption_cross_section_cm2` (amplifier): skipped worhoff2009 Table III absorption
  cross sections (e.g. 5.02e-21 cm2 at 1529 nm, p.5) and emission cross section 3.3e-21 cm2 in 1550-1560 nm (p.6).
  Material properties; low priority.
- `birefringence` (waveguide_platform): material n_TE - n_TM of a film; skipped worhoff2009 2e-4 (p.4 Table II).
  Low priority.

## Missing orgs

None (no fab / facility org is missing from the registry).
