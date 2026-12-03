# eo_gf_18 batch report (2026-12-02)

Papers: geravand2025, larocque2024, lin2026a, liu2025d, sabatti2024, shawon2024, taghavi2024, tian2026, valdez2026,
yu2026. Whole `text.md` read for each (supplements are inside the arXiv texts of geravand2025 and larocque2024);
figure renders checked where values come from figures (geravand2025 Extended Data Fig. 4, larocque2024 Fig. 3,
liu2025d Fig. 2-3, shawon2024 Fig. 14-15, taghavi2024 Fig. 4, valdez2026 Fig. 2). Page-1 titles match the sources.
No pending values and no basis conflicts listed for these papers. Check: `eo_gf_check.py` 0 errors, second run 0
changes (182 changes in run 1).

Totals: 11 component ops (fab / facility / process), 61 metric changes, 35 metrics added, 0 deleted, 0 components
added or deleted.

## Per paper

| paper | comp ops | metrics changed | metrics added | main items |
|---|---|---|---|---|
| geravand2025 | 2 | 7 | 10 | fab AMF + CMC on both rows; Vpi 6.28 V -> author_estimate (fit extrapolated past the 0-6 V data, ED Fig. 4(a), D435), bias -0.5 V moved from Vpi to VpiL (p.9); 85 dB/cm and 1 dB routing loss -> author_estimate (origin not stated); Cj 18 fF -> measured (own S11 fit); added 16QAM 150 GBd, 32QAM 130 GBd, DP 32QAM 125 GBd, 524.19 Gb/s single-pol net rate, 18.2 fJ/bit (16QAM), per-MRM swing 1-2.3 V, radius 10 um, gap 200 nm |
| larocque2024 | 1 | 2 | 4 | fab CSEM (MPW run, p.6); ER wavelength 1548.66 nm stated (Fig. 4(b)); cavity-1 tuning restored to measured (Fig. 3(b) prints 9.2 pm/V); added cavity-2 tuning -8.7 pm/V, per-cavity Q 6.6e4 / 7.4e4 (Table I), Bragg period 426 nm |
| lin2026a | 1 | 13 | 2 | fab Ghent University (author contributions); 375 nm stated on Vpi, VpiL, bandwidth, ER, loss; Z0 and n_rf -> measured (extracted from measured S-parameters); geometry measured -> design_target (film, etch, width, gap, electrode thickness, length restored per D1008); added VpiL std 2 mV cm over six devices, phase-section IL 0.14 dB |
| liu2025d | 0 | 2 | 0 | conditions of the 1 GBd QPSK / 2 Gb/s wireless result (LFM-QPSK, 23-43 cm, EVM 15.5-16.8 %) |
| sabatti2024 | 2 | 6 | 0 | facility ScopeM / FIRST / BRNC on both rows (same as side rows, fab empty, passive); FH 1536 nm and SH 768 nm stated |
| shawon2024 | 1 | 1 | 2 | fab AIM Photonics, process "AIM Photonics 300 mm Active PIC process"; 1550 nm stated and 0 dBm RF input on the bandwidth row; added core area 1.38 mm2 (unit converted), ring bend radius > 15 um |
| taghavi2024 | 2 | 9 | 6 | fab University of British Columbia (question 2); 4.2 dB/mm -> 42 dB/cm basis derived (unit conversion); geometry -> design_target, length restored; width condition fixed (strip core, not rib); added measured IL 2.1 dB (before the Vpi/2 bias loss), FSR 6.6 nm, VpiL-alpha 1.05 V dB (DC) and 107.94 V dB (AC), finger-to-core gap 100 nm |
| tian2026 | 0 | 0 | 0 | material paper (hMBE BTO / STO on Si): r_eff 248 / 220 / 32 pm/V of films in a free-space coplanar-electrode setup (p.7, p.15); no device modulation result, nothing entered (D1012) |
| valdez2026 | 2 | 16 | 2 | fab LIGENTEC, process "LIGENTEC dual-SiN PDK, commercial MPW"; Vpi 6.7 V settled by the Fig. 2(b) label; VpiL 1.36 -> 1.4 V cm (question 1); MZM Vpi 20.9 V and VpiL 4.2 V cm -> author_estimate (fit past the +-10 V scan, D435); IL scope unspecified -> device_total on-chip; geometry -> design_target; added SiN2 thickness 350 nm |
| yu2026 | 0 | 5 | 9 | Vpi < 2 V (design statement) and 110 GHz bandwidth (no trace or method) -> author_estimate; 1310 nm DFB stated; sample conditions; added TOSA samples a, b, d: 185 / 200 / 180 GBd, 370 / 400 / 360 Gb/s, TDECQ 2.97 / 3.83 / 2.76 dB |

## Values not entered (and why)

- geravand2025: RC-limited 222 GHz (calculation, D1017); FWHM 60 GHz, finesse 20.2, bus-ring power coupling about
  15 %, intracavity buildup 7.3, series resistance 40 ohm, coupler length 600 nm (no modulator parameter, registry
  gaps); modulation loss about 12 dB at 100 GBd (estimate, no parameter); OSNR values; shoreline density > 5 Tb/s/mm.
- larocque2024: 1 GHz modulation frequency not identified as a symbol rate (EO row decision kept); footprint
  40 x 200 um2 (product not printed); linewidths 2.9 / 2.6 GHz and kappa_c/kappa_i (no modulator parameter);
  theory tuning 1.0 GHz/V (simulated, notes); 25.8 fJ/bit kept as converted.
- lin2026a: estimated EOE roll-off 1 dB at 67 GHz from electrical S-parameters (an estimate built from the RF line,
  same treatment as a calculated RC limit, D1017); electrode S21 2 dB at 67 GHz (no per-cm value); 0.12 V cm at
  448 nm (no device stated); Fig. 4(d) VpiL versus gap (plot only).
- liu2025d: FOM 3.88 W^-1/2, sideband gain 15.2 dB, RF band 3-dB widths 1.5 / 1.6 GHz (antenna-ring band-pass, not
  an EO roll-off), radar errors, footprint 2 x 1.7 mm2 (product not printed); platform left empty (TFLN named, rib or
  strip not stated, D422).
- shawon2024: SFDR 113.67 / 94.33 dB Hz^(2/3), CDR 35.7 dB, gain-enhanced bias tone gain 13.61 / 13.79 dB, series resistance
  4.13 ohm (simulated), capacitance at 1 MHz (Fig. 14(b), plotted only, operating bias not stated), reconfiguration
  time about 370 s.
- taghavi2024: AC Vpi 51.4 V and AC VpiL 25.7 V mm left out (question 3); dn/dV, dkappa/dV, pure phase efficiency
  88.9, static power <= 1 nW, aging 150 h, simulated CFLS 70.29 fF and RFLS 1.6 kOhm (no clear length), RC limit
  1.41 GHz (D1017); loss-breakdown terms 1.6 / 0.5 dB kept in notes.
- valdez2026: MZM 3-dB bandwidth (text > 50 GHz vs Fig. 2(c) about 25 GHz, EO row decision kept); round-trip loss
  1.0 dB, LT confinement 53 % (no modulator parameter); resonance ER (plot only).
- yu2026: TOSA-link EO bandwidth 95 GHz (driver-A) and S21 curves (simulated, not the modulator alone); DFB vendor
  not stated.

## Coordinator questions

1. valdez2026 VpiL: Sec. 2 prints Vpi 6.7 V with VpiL 1.4 V cm; abstract and conclusions print 1.36 V cm (from the
   intro's 6.8 V). Fig. 2(b) labels Vpi = 6.7 V, so I set the RAMZM VpiL to 1.4 V cm (both readings in notes).
   Recommendation: keep 1.4 (figure settles the Vpi the VpiL is built on); alternative per the contradiction rule is
   to empty the value.
2. taghavi2024 fab: author contributions (p.21) say four named authors "built" the phase shifters; all four at the
   University of British Columbia (I.T. also Dream Photonics). I set fab `org_university_of_british_columbia` on
   both modulator rows. The merged side row `cmp_taghavi2024_strip_to_fls_converter` (data/components) has fab
   empty. Recommendation: accept, and give the side row the same fab in a coordinator post-merge fix (I cannot patch
   it from eo_mod).
3. taghavi2024 AC Vpi 51.4 V / VpiL 25.7 V mm: text p.11 says "at f = 4.18 MHz", while Fig. 4(d) plots the
   post-processed VpiL only from about 0.1 to 4 GHz (value near 25-26 V mm at the 4 GHz end). The frequency decides
   v_pi_v versus v_pi_rf_v. Left out (EO decision kept), AC VpiL-alpha 107.94 V dB entered as author_estimate with the
   ambiguity in the condition. Recommendation: keep out unless the coordinator reads the figure as settling 4.18 GHz;
   then enter v_pi_rf_v 51.4 and vpi_l_rf_v_cm 2.57 as author_estimate at 4.18 GHz.
4. lin2026a VpiL 85 mV cm kept `measured` though the paper computes it from Vpi 4.2 V x 200 um ("corresponds to");
   recommendation: keep measured (printed result of own measurement, as other batches did).
5. geravand2025 mod_a carries Vpi (phase-shifter Vpi from a phase fit) and VpiL (resonance-shift definition) under
   one `vpi_convention` per_arm_phase_shifter; the notes say they are not interchangeable. Recommendation: no change.

## Registry gaps (value, locator, proposed parameter)

- `modulation_loss_db` (dB): geravand2025 about 12 dB at 100 GBd, 2.2 Vpp (p.13), estimated; insertion loss added
  by the drive swing at the operating point.
- `finesse`, `power_coupling_pct`, `coupling_length_um`, `series_resistance_ohm`, `fsr_ghz` for modulator:
  geravand2025 finesse 20.2 (p.9), coupling about 15 % (p.9), coupler length 600 nm (p.12), Rs 40 ohm (p.10);
  shawon2024 Rs 4.13 ohm simulated (p.6), FSR about 28 GHz (p.7); liu2025d FSR 30.5 GHz (p.6).
- `linewidth_ghz` (or allow `linewidth_mhz`) for modulator: geravand2025 FWHM 60 GHz (p.8); larocque2024 2.9 / 2.6
  GHz (Table I).
- `roundtrip_loss_db` for modulator: valdez2026 1.0 dB (p.2).
- `confinement_factor_pct` for modulator: valdez2026 LT 53 % (p.2).
- `sfdr_db_hz23` (dB Hz^(2/3)) and `cdr_db`: shawon2024 113.67 / 94.33 and 35.7 (p.9-10), two-tone at 1.1 GHz.
- RF-to-optical conversion FOM (W^-1/2): liu2025d 3.88 (p.6).
- `pure_phase_efficiency` (dn/dV over dkappa/dV): taghavi2024 88.9 (p.8, Table 2).
- `static_power_nw` (bias / alignment holding power): taghavi2024 <= 1 nW (p.10).

## Missing orgs

None: all fab / facility orgs named in these papers exist in the registry (AMF, CMC Microsystems, CSEM, Ghent
University, AIM Photonics, LIGENTEC, University of British Columbia, ScopeM, FIRST, BRNC).

## Judgment calls

- Geometry rows with basis measured but stated as design or purchased-film values moved to design_target (lin2026a,
  taghavi2024, valdez2026); converted lengths printed in um restored per D1008 (lin2026a, taghavi2024).
- larocque2024 tuning: the Fig. 3 labels print the stored unit (pm/V) from the Table I fit, so basis measured; sign
  kept negative (resonance moves to shorter wavelength with rising voltage in both panels).
- yu2026 per-sample results entered as extra metric rows on the one modulator row (sample and assembly in condition),
  since the samples differ by driver and assembly, not by modulator design.
- taghavi2024 4.2 dB/mm converted to dB/cm is `derived` (unit conversion), measurement method not stated.
- Attribute basis (crystal_cut, electrode_metal, substrate with basis measured) left to the coordinator sweep
  `eo_sweep_attr_basis.py` (D1017).
