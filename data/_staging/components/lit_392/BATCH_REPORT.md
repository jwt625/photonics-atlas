# Batch lit_392 report

Distilled 2026-12-02 (verified_on). Papers: lit:soltani2007, lit:randel2011, lit:morrison2017, lit:zhang2019j, lit:besse1994.
Totals: 19 components, 119 metric rows. `merge_component_staging.py data/_staging/components/lit_392 --dry-run`: 0 errors
(the two WARN lines are pre-existing rows of other batches). Page-1 titles checked against the source rows: all match
(zhang2019j is the arXiv v1 preprint, printed title "uW-Level Microresonator Solitons with Extended Stability Range Using
an Auxiliary Laser", of the listed Optica paper; no correction / erratum file in the batch). Only values each paper reports
as its own result are entered; comparison-table rows of other works are excluded.

## lit:soltani2007 (Optics Express 2007, Si microdisks on SOI) - 6 components / 45 metrics

- `disk_r20_conventional` (resonator.disk, soi, fabricated): best linewidth Q 2e6 at 1520.188 nm (q_loaded, measured) plus the
  paper's "unloaded" reading as q_intrinsic author_estimate (weak extinction, under-coupling assumed; D403); Q range 1.5e5-2.0e6
  over the Fig. 3(a) spectrum; FSR 5.1 nm (simulated: found by matching to simulation); doublet splitting 2.9 pm -> 0.370 GHz
  (derived); 4th-radial-order critical coupling Q0 ~0.7e6 (derived, regime determined from the ~99 % transfer) and its ~18.5 dB
  notch (extracted_from_figure, Fig. 10); simulated coupling Q (Fig. 8(b), 220 nm gap) 40e6 / 15e6 / 7e6 for radial orders 1-3;
  geometry R 20 um, Si 225 nm, bus 550 nm, gap 220 nm, BOX 3 um, sidewall > 85 deg (measured).
- `disk_r20_pedestal` (resonator.disk, soi_rib): Q ~3.0e6 and ~2.6e6 on the two doublet branches (Fig. 6(b) labels), q_intrinsic
  ~3.0e6 author_estimate, 0.16 dB/cm author_estimate (ng not stated), splitting 3.9 pm -> 0.500 GHz, pedestal 63 nm (SEM).
- `facet_taper` (fiber_chip_coupler.edge): input-output coupling loss 20-25 dB, objective-lens end-fire, device_total; taper 1 mm.
- Three design rows (`disk_r20_gap150_design`, `disk_r10_gap220_design`, `disk_r10_gap150_design`): calculated Qc tables
  (Fig. 8(b), Fig. 9(b)) as q_external simulated, with radius / gap / bus width.
- Not entered: FEM radiation Q (> 1e12 infinite oxide, > 1e9 for ~1 um oxide; p.3, p.6) - no radiation-Q parameter; "intrinsic Q
  1e6-5e6 achievable" for the 10 um disk (p.10, expectation); 2-4 pm splitting range (note only, no per-mode wavelength);
  Fig. 8(a) / 9(a) simulated effective indices (curves only).
- Orgs: fab `org_georgia_institute_of_technology` ("we fabricated a series of microdisk resonators", p.4; all authors at
  Georgia Tech, D72 / D80b). No facility acknowledged. SOITEC = wafer supplier (note).
- Judgment calls: (1) the 2e6 / 3e6 "unloaded" Qs entered twice (q_loaded measured linewidth Q + q_intrinsic author_estimate);
  an auditor may prefer only one. (2) wavelengths for the pedestal mode and the Fig. 10 mode read from figure axes
  (`wavelength_inferred` true). (3) The simulated Qc values for gaps / radii that were not fabricated are design rows.

## lit:randel2011 (Optics Express 2011, 6x56 Gb/s MDM over 33 km FMF) - 1 component / 6 metrics

- `phase_plate_mmux` (mode_converter.mdm_mux, platform other): coupling losses 8.3 / 10.6 / 9.0 dB (LP01 / LP11a / LP11b),
  theoretical minimum 5.5 dB (simulated), crosstalk > 28 dB (LP01 launched, LP11 ports), n_inputs 3. Same free-space phase-plate
  MMUX type as merged ryf2011 (precedent for scope D411 and class).
- Judgment call: the losses were "measured using a configuration of two MMUXs connected by a 2-m long FMF"; the paper does not
  say whether they are per MMUX or for the pair, so scope is `unspecified` (note on each row). Auditor cross-check: merged
  ryf2011 prints 5.5 dB as the minimum of one three-port MMUX, which would suggest per-MMUX values; not used here (rule 1).
- C band inferred (1555 nm ECL, C-band DGD spec); measurement wavelength of the MMUX values not printed.
- Not entered: FMF loss 0.21 dB/km, DGD < 60 ps/km, A_eff 155 / 320 um2 (transmission fiber, not a component class); LP01-LP11
  crosstalk -15 to -20 dB after 33 km (includes the fiber); receiver / scope / OBP filter values (setup, rule 13); system results.
- Orgs: fab empty (phase-plate etch passive, no maker; authors Bell Labs (Alcatel-Lucent) + OFS). No facility.

## lit:morrison2017 (Optica 2017, As2S3-Si hybrid Brillouin devices) - 7 components / 35 metrics

- `as2s3_spiral_sbs_amp` (amplifier.other): on-off gain 22.5 dB (measured, up to 180 mW), net 18.5 dB (derived, D166), > 10 dB at
  80 mW (OSA, pump 1551.18 nm), net-gain onset ~25 mW (pump_threshold_mw, kittlaus2017 precedent), length 5.8 cm.
- `as2s3_spiral_wg` (waveguide_platform.straight): 4 dB de-embedded spiral loss, 0.7 dB/cm (derived; = 4 / 5.8), width 1.9 um,
  As2S3 680 nm, SiO2 1 um, Euler effective radius 16.5 um (FDTD-chosen, design_target), A_eff 0.9 um2 (Table 1, simulated).
- `si_as2s3_taper` (waveguide_platform.transition, other): ~0.1 dB simulated; Si 450 -> 150 nm over 100 um, Si 220 / As2S3 680 nm.
- `si_gc` (fiber_chip_coupler.grating, soi): ~1 % pump back-reflection -> 20 dB author_estimate (only stated GC value).
- `as2s3_ring` (resonator.ring): FSR 7.62 GHz at 1553 nm, ER ~0.65 dB, linewidth 4.5 pm, Q_tot 4e5 (derived; note: 1553 nm / 4.5 pm
  = 3.45e5, printed value kept), 0.5 dB/cm author_estimate, width 2.6 um, bend radius 22.5 um, round trip ~1.5 cm.
- `ring_coupler` (splitter.directional_coupler): ~0.2 dB author_estimate, 850 nm waveguides.
- `brillouin_ring_laser` (laser.other): lasing above ~50 mW coupled (measured), expected 80 mW (Eq. 2, author_estimate),
  pump-Stokes RF beat < 5 MHz (rf_linewidth_hz, derived), ~-30 dBm Stokes on the OSA, expected slope efficiency 4 %
  (author_estimate).
- Not entered: Brillouin gain coefficient G_SBS 750 +/- 50 1/(W m) (p.3, Fig. 3(d) fit), Brillouin shift ~7.6 GHz (p.3) and
  7.60 +/- 0.005 GHz beat (p.6), effective length 3.9 cm, FOM 30, compactness 0.4 cm (Table 1), coupling parameter K = 0.04,
  0.5 dB nonlinear pump attenuation at 150 mW in a 2 mm reference hybrid waveguide (no nonlinear-loss parameter), simulated Si
  membrane / nanowire attenuations (4 / 6 dB, other geometries), "0.2 dB/cm in similar structures" (p.6, not tied to a device),
  SBS natural linewidth 40 MHz (cited ref. [22]), Table 1 rows of other works, waveguide spacing 1.4 um (center vs edge unclear).
  Supplement 1 (fabrication, simulations, linewidth vs length) is not in the cached text.
- Orgs: fab empty ("We fabricated" with authors at University of Sydney, RMIT University and ANU; D154 / D395). Facility
  `org_australian_national_fabrication_facility` on all rows ("access to the ACT and Victorian nodes of the Australian National
  Fabrication Facility (ANFF)", p.7). The node-level orgs as printed ("ACT node", "Victorian node" of ANFF) are not in the
  registry; mapped to the parent ANFF (coordinator may want node ids).
- Judgment calls: (1) rf_linewidth_hz holds a pump-Stokes beat linewidth (registry definition names comb / mode-locked beat
  tones); alternative is to move it to notes. (2) Net-gain onset as pump_threshold_mw. (3) GC back-reflection row rests on the
  authors' attribution of the ~1 % reflection. (4) Ring coupler loss given its own splitter row (D396 style).

## lit:zhang2019j (arXiv copy of Optica 2019, microrod solitons with auxiliary laser) - 3 components / 12 metrics

- `microrod_d1p3mm` (resonator.disk, silica): Q 3.7e8 at 1554 nm and 2e8 at 1334 nm (unqualified -> q_loaded), linewidths ~0.52 MHz
  (derived from 520 kHz) and ~1.1 MHz, FSR 50.6 GHz, radius 650 um (derived from 1.3 mm diameter).
- `soliton_comb_d1p3mm` (laser.comb): repetition rate 50.6 GHz, pump threshold <= 3 mW (abstract "<3 mW", body "3 mW"),
  pulse ~240 fs (derived by the authors from the ~1.3 THz 3-dB spectral width, D84c).
- `soliton_comb_d230um` (laser.comb): threshold 0.78 mW (780 uW in the tapered fiber, derived), mode spacing 280 GHz
  (author_estimate, origin not stated), radius 115 um.
- Scope: tapered-fiber-coupled fused-silica microrod kept in scope per the merged bino2018 microrod precedent (same group);
  the auditor may re-check against D411 (discrete mm-scale resonator; CO2-laser machined, not polished crystalline).
- Not entered: soliton-step extension 100 kHz -> 10 MHz, thermal triangle ~700 MHz / ~25 MHz, relative thermal shift slope
  0.862 (no parameters); setup lasers / PDs / FBG (rule 13).
- Orgs: fab empty (CO2-laser machining described with ref. [50], no maker named). No facility. Authors NPL / Heriot-Watt /
  Imperial (header batches cover affiliations).
- Locators are arXiv pages (p.1-p.6 of the preprint text).

## lit:besse1994 (JLT 1994, MMI bandwidth and tolerances, InP/InGaAsP) - 2 components / 21 metrics

- `mmi_3db_2x2` (splitter.mmi, inp): 1-dB bandwidth > 100 nm (TE and TM), width tolerance ~+/-0.5 um (500 nm, derived),
  unbalance <= 1 dB over the measured region; geometry W 18 um, L 530 um, ports 3 um, 2x2, InGaAsP 0.6 um, access bend radius 2 mm.
- `mmi_cross_2x2` (splitter.mmi, inp): 1-dB bandwidth ~80 nm, width tolerance ~+/-0.25 um, crosstalk > 20 dB (about 15 dB for
  lambda < 1.45 um at W = 18 um); W 18 um, L 1060 um.
- Text layer of the figures is garbled; values read from the clean text paragraphs and checked on page renders p.3-p.5.
- Judgment calls: (1) The paper's excess loss alpha is normalized to the summed output at the optimum (Eq. 8), so the "1 dB
  excess-loss" window is entered as bw_1db_nm (within 1 dB of the peak); the "up to 2 dB at the sides" and any absolute excess
  loss are not entered. (2) Tolerances stored as the half-range of the +/- window with the definition in condition.
  (3) Fig. 7(b) caption says "3 dB MMI couplers" for the cross-coupler width sweep (caption slip, noted).
- Not entered: theoretical / mode-analysis curves of Figs. 4-5 (no printed values beyond the curves), equivalent widths
  W_eq 19.2 / 19.0 um (calculated, no parameter), beam waist d0 3.4 um and n 3.3 (model inputs).
- Orgs: fab empty ("produced on InP/InGaAsP material", passive; "We realized" with authors at ETH Zurich and TU Delft; D154).
  No facility.

## Missing fab / facility orgs

- ANFF ACT node and ANFF Victorian node (as printed "the ACT and Victorian nodes of the Australian National Fabrication
  Facility (ANFF)", lit:morrison2017 p.7, facility role): not registered as separate orgs; rows use the parent
  `org_australian_national_fabrication_facility`.

## Registry gaps (proposed)

- `brillouin_gain_coefficient_per_w_m` (1/(W m), amplifier / waveguide_platform): Brillouin gain coefficient G_SBS from the
  small-signal gain slope; skipped value lit:morrison2017 750 +/- 50 1/(W m), p.3 Sec. 3, Fig. 3(d).
- `brillouin_shift_ghz` (GHz, amplifier / laser / waveguide_platform): Stokes frequency shift of SBS; skipped lit:morrison2017
  ~7.6 GHz (p.3) and 7.60 +/- 0.005 GHz pump-Stokes beat (p.6).
- `q_radiation` (1, resonator): radiation-limited Q from a mode solver; skipped lit:soltani2007 > 1e12 / > 1e9 (p.3, p.6).
- `nonlinear_loss_db` (dB, waveguide_platform): power-dependent excess attenuation at a stated pump power; skipped
  lit:morrison2017 0.5 dB at 150 mW through a 2 mm hybrid reference waveguide (p.3).
