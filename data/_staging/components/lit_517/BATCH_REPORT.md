# lit_517 batch report (2026-12-08)

Papers: lit:gu2012, lit:ortmann2019. Both cached texts match their source rows (page-1 titles). Both are arXiv copies of
the listed journal papers (kept, noted in component notes). gu2012 (36 p) carries the Supplementary Information on
pages 22-36 (locators `p.N Supp. ...`); ortmann2019 (8 p) has no Supporting Information. Neither text was fragmented
enough to need renders for values beyond figure readings.

Validation: `merge_component_staging.py data/_staging/components/lit_517 --dry-run` -> +13 components, +45 metrics,
+11 attributes, 0 errors (warnings listed are pre-existing rows of other papers).

## lit:gu2012 (Gu et al., Nature Photonics 2012, graphene-clad Si photonic-crystal cavity)

8 components / 23 metric rows.

| component | class | metrics |
|---|---|---|
| cmp_lit_gu2012_l3_graphene | resonator.photonic_crystal | q_loaded 7500, q_intrinsic 23000, center 1562.36 nm, linewidth ~200 pm, thermal time 0.04 us (observed) and 0.01 us (Table I calc), gamma 800 /W/m, Aeff 0.25 um2, a 420 nm, hole d 248 nm, Si 250 nm |
| cmp_lit_gu2012_l3_si_control | resonator.photonic_crystal | center 1557.72 nm, q_loaded 7000, q_intrinsic 23000 (Table I merged cell) |
| cmp_lit_gu2012_l3_graphene_fwm | frequency_converter.other | conversion efficiency le 0.1 % (-30 dB) |
| cmp_lit_gu2012_ssc | fiber_chip_coupler.edge | 3 dB per facet, ~10 dB fiber-to-fiber (control), back-reflection ~9.2 dB |
| cmp_lit_gu2012_strip_to_phc | waveguide_platform.other | transition_loss_db 1-2 dB |
| cmp_lit_gu2012_phc_wg_bare | waveguide_platform.slow_light | 6 dB/cm (0.6 dB/mm), length 120 um |
| cmp_lit_gu2012_phc_wg_graphene_wet | waveguide_platform.slow_light | < 1 dB on-chip excess from graphene |
| cmp_lit_gu2012_phc_wg_graphene_dry | waveguide_platform.slow_light | ~11 dB over 120 um (dry-transfer comparison sample) |

Not entered and why:
- Thermal resonance red-shift 1.2 nm/mW of input optical power (graphene) and 0.1 nm/mW (control), p.3-4: no parameter
  (tuning_efficiency_pm_per_mw is per mW of heater / device electrical input). Registry gap below.
- Bistability threshold about 100 uW (p.4), regenerative-oscillation threshold 0.4 mW (p.5; Fig. 3(b) caption says
  0.29 mW onset), oscillation period 9.4 ns / about 106 MHz (p.5), 48-55 MHz model fundamental (p.30, simulated):
  no parameter. Registry gap below.
- Kerr n2 4.8e-17 m2/W (FWM model match) and 7.7e-17 m2/W (computed), TPA 25 cm/GW and 2.5e-11 m/W (computed),
  free-carrier lifetime 200 ps (coupled-mode fit), thermal resistance 20 K/mW (calc), Table I silicon-column 12 ns
  thermal time (no origin tag; may be literature): no parameter or origin unclear.
- Loaded Q2/V 4.3e7 (lambda/n)^3 (p.4): mode volume not printed; not derived (mixes measured Q and an unstated V).
- FWM 3-dB bandwidth "roughly matching the cavity linewidth" (no number); Si-only cavity efficiency (model curve);
  extra 4 dB nonlinear loss as signal rises -22 to -10 dBm (Supp. S5.B, no parameter).
- 1 um BOX (removed by BHF), 0.15a edge-hole shift: notes only. Raman values, graphene conductivity: material data.
- Fig. S2 comparison of switching energy across platforms and the 5 dB graphene-polarizer loss: cited works.

Fab / facility: fab org_astar_ime ("M.Y. G.Q.L., D.L.K. nanofabricated the membrane samples", p.14; 248 nm DUV in the
CMOS foundry, p.9) on all rows; org_columbia_university added on the graphene-clad rows (Columbia authors grew and
wet-transferred the graphene, p.14; foundry membrane post-processed). No facility named. process_name left empty
("248 nm deep-ultraviolet lithography in the silicon CMOS foundry" names a lithography, not a process).

Judgment calls (auditor please check):
1. Loaded Q 7,500 (main text three times) entered over Supp. Table I 7000 (one mention), conflict in notes.
2. Control cavity Q values taken from Table I's merged Si / graphene-Si cell (supported by the Fig. 1 caption "similar
   intrinsic Q"); could instead be treated as ambiguous and left out.
3. FWM -30 dB entered as `author_estimate` with qualifier le: the near -30 dB points are the pump-detuning series shifted
   by +29.5 dB (Fig. 4(d) caption); direct points reach about -47 dB (figure read, not entered).
4. Per-facet 3 dB "optimized to be" entered as `measured` (stated directly, no arithmetic); SSC platform left empty.
5. Wet-transfer "< 1 dB" placed on a separate graphene-clad PhC waveguide row (scope on_chip_excess); the graphene also
   covers the cavity.
6. All C-band rows `wavelength_inferred` (cavity near 1562 nm; lasers 1520-1620 nm).

## lit:ortmann2019 (Ortmann et al., ACS Photonics 2019, BTO-SiN Pockels tuning)

5 components / 22 metric rows / 11 attributes.

| component | class | metrics |
|---|---|---|
| cmp_lit_ortmann2019_racetrack_mod | modulator.ring | ER ~18 dB, FSR ~2.45 nm (Fig. 2(a)), r_eff ~343 pm/V, delta_neff ~2.8e-3 (Fig. 2(b)), 106 nW/FSR (extrapolated), < 1 nW thermal compensation over 20 C, BTO 80 nm, gap 5.1 um, electrode length 150 um, SiN width 1.1 um; 8 attributes |
| cmp_lit_ortmann2019_racetrack_ring | resonator.ring | thermal drift 21.6 pm/K |
| cmp_lit_ortmann2019_bto_sin_wg | waveguide_platform.straight | 9.4 dB/cm, 18 % BTO confinement (sim), SiN 150 nm x 1.1 um, BTO 80 nm |
| cmp_lit_ortmann2019_three_racetrack_filter | wdm.mrr | individual ER ~6 dB (design), coalesced ER ~16 dB (Fig. 4(b)), shift ~0.28 nm (Fig. 4(c)), 1.3 nW total tuning power |
| cmp_lit_ortmann2019_linear_ps_design | modulator.phase (design) | Vpi 3 V calculated, 1 mm; 3 attributes |

Not entered and why:
- 22 nW/FSR for "optimized resonators" (p.4): no specified design; notes only.
- P_pi about 1 nW of the 1 mm design (p.4): p_pi_mw not allowed for modulator; registry gap below.
- Leakage power vs field (Fig. 2(c), up to about 3.6 nW at 80 kV/cm), pA leakage: no parameter for modulator class.
- Tuning efficiency in pm/V: not printed; a Fig. 2(a) read (about 0.35 nm at 39 kV/cm, about 20 V) was not entered as
  the shift is nonlinear below about 40 kV/cm (domain switching).
- Table 1 values of other works (thermo-optic, plasma dispersion, Abel et al.): cited, not entered.
- Supporting Information sections 1-5 (setup, confinement vs thickness, loss measurement, power, leakage) not in the
  cached arXiv copy.

Fab / facility: fab org_ibm_research_zurich on all rows (first-person fabrication in Methods p.3; seven of eight
authors at IBM Research - Zurich, first author also at UT Austin). No facility named. No process_name.

Judgment calls (auditor please check):
1. Platform `bto_on_sin` for SiN strips deposited on top of a bonded BTO film (BTO below the SiN, not on it).
2. The racetrack split into modulator.ring (tuning values, attributes) and resonator.ring (thermal drift only, since
   thermal_drift_pm_per_k is not allowed for modulator) with cross-notes.
3. The three-racetrack filter as `wdm.mrr` (tunable filter, not in a WDM path); alternatives resonator.other.
4. r_eff 343 pm/V `author_estimate` (extraction rests on simulated confinement in the absent SI); 106 nW/FSR
   `author_estimate` (extrapolated beyond the tuning range reached).
5. Individual 6 dB filter ER `author_estimate` (stated as designed); Fig. 4(b) shows about 5 dB dips.
6. Attributes `electrode_type` lumped and `drive` not_applicable inferred for dc side-electrode tuning.

## Missing orgs

None: org_astar_ime, org_columbia_university, org_ibm_research_zurich exist. (University of Texas at Austin appears
only as an affiliation, no fab / facility role.)

## Registry gaps

| value | locator | proposed parameter | definition |
|---|---|---|---|
| gu2012 1.2 nm/mW (graphene cavity), 0.1 nm/mW (control) | p.3-4 | `optical_tuning_efficiency_nm_per_mw` (resonator) | resonance shift per mW of input optical power (self-heating / nonlinear), input power and detuning in condition |
| gu2012 bistability threshold about 100 uW | p.4 | `bistability_threshold_mw` (resonator) | input optical power at the onset of optical bistability at the stated detuning |
| gu2012 regenerative oscillation 0.4 mW threshold, about 106 MHz | p.5 | `self_oscillation_threshold_mw`, `self_oscillation_frequency_mhz` (resonator) | threshold input power and frequency of self-induced (thermal / free-carrier) oscillation |
| gu2012 effective Kerr n2 4.8e-17 m2/W | p.7 | `n2_m2_per_w` (resonator, waveguide_platform, frequency_converter) | effective Kerr coefficient of the guided / cavity mode, method in condition |
| ortmann2019 P_pi about 1 nW, 1 mm calculated phase shifter | p.4 | allow `p_pi_mw` for modulator | static electrical power for a pi phase shift of a Pockels phase shifter (leakage x voltage) |
