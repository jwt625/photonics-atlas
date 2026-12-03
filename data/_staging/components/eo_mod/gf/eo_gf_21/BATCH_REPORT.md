# eo_gf_21 batch report (2026-12-02)

Papers: bao2026a, chen2023a, derose2012, eltes2020, feng2022, nelan2022, renaud2023, wolf2018a, zhong2026.
Check: `scripts/eo_gf_check.py ... --papers <batch>`: run 1 341 changes, run 2 0 changes, errors 0.
Patch: 19 component ops, 104 metric ops, 100 add_metrics, 1 delete_component.

## Per paper (component ops / metric ops / added metrics / deleted)

| paper | comp | metric | added | deleted |
|---|---|---|---|---|
| bao2026a | 0 | 5 | 11 | 0 |
| chen2023a | 2 | 4 | 4 | 0 |
| derose2012 | 0 | 9 | 5 | 0 |
| eltes2020 | 4 | 2 | 22 | 0 |
| feng2022 | 0 | 1 | 2 | 1 component (mod_b) |
| nelan2022 | 0 | 5 | 6 | 0 |
| renaud2023 | 9 | 61 | 26 | 0 |
| wolf2018a | 3 | 10 | 14 | 0 |
| zhong2026 | 1 | 7 | 10 | 0 |

## Pending values
- eltes2020: 8 of 8 resolved (r_eff 200 at 4 K, 365 at 300 K, >700 at 240 K, 321 Supp. Table S1; tuning 4.3 pm/V Fig. 1f; mod_b bw6db 30 GHz link_eoe Supp. p.17; ER 35.8 dB, FSR 5.01 nm, linewidth 258 pm Supp. Fig. S2).
- No other pending values in this batch.

## Basis conflicts
- feng2022 mod_a-m1: derived -> author_estimate (value is the authors' estimate, not arithmetic on printed values).
- nelan2022 m4: kept author_estimate.
- wolf2018a static-m4: kept measured, qualifier ge (paper prints a lower bound from its own measurement).
- D1024 applied: bao2026a symbol rates 208 / 224 GBd and zhong2026 m7 130 GBd are line-rate-as-baud arithmetic, basis derived with formula in notes; printed 128 GBd (bao2026a) and 110 GBd (zhong2026 p.2) kept measured. No arithmetic-based deletions were made.

## Not entered (and why)
- eltes2020 mod_b off-resonance IL: self-contradictory (transmission 0.993 printed as -0.3 dB; 0.993 is -0.03 dB). Left empty, both readings in notes.
- eltes2020 mod_c v_pi_v: ~50 V vs VpiL / L = 100 V vs +/-50 V drive. Left empty, readings in notes.
- RC and other model limits (zhong2026, derose2012): notes only, not bw3db_ghz.
- Small-signal modulation indices: not ER.
- Field-amplitude decay times: not photon_lifetime_ns.

## Judgment calls
- Tuning efficiency sign: bao2026a -37 pm/V and zhong2026 -80 pm/V kept negative per schema convention (v) (reverse bias negative); basis derived because the stored value differs from the printed magnitude only by sign.
- renaud2023 geometry rows measured -> design_target (dimensions are design values, p.2-3). Fab org_harvard_university, facility org_center_for_nanoscale_systems (p.7).
- renaud2023 derived VpiL = Vpi x 1 cm on 7 MZM rows plus ~1 V cm on the phase modulator; band copied from each row's Vpi metric (737/738 nm visible, 838/938 nm nir_below_o).
- derose2012 m3/m4/m5 on rows a-c measured -> design_target (design geometry); group_index 4.5 author_estimate; z0 50 ohm design_target.
- chen2023a facility org_zhejiang_university_micro_and_nano_processing_platform (p.9 acknowledgments); fab left empty (acknowledgment only).
- eltes2020 fab org_ibm_research_zurich on mod_a-d (p.6 author contributions, p.1 affiliations).
- wolf2018a fab org_astar_ime; process_name left empty (see Q4).
- zhong2026 fab org_amf, process_name "AMF 220 nm SOI MPW".
- feng2022 mod_b deleted: SFDR-only row, no atlas performance parameter (guo2026 precedent).

## Registry gaps (no parameter added)
- coupling_length_um not allowed for modulator: bao2026a 0.8 um (p.2).
- confinement_factor_pct not allowed for modulator: eltes2020 18% / 41% simulated (p.2); wolf2018a field interaction factor 0.16 (p.4).
- switching_energy_pj not allowed for modulator: eltes2020 ~30 pJ (p.4), 28 pJ (Supp. p.15).
- Static hold power: eltes2020 <10 pW (p.3).
- SFDR: feng2022 120.04 / 114.54 dB Hz^4/5; MZI 102.31 / 101.28 dB Hz^2/3.
- S11 / return loss: derose2012 >20 dB to 30 GHz.
- Capacitance per length: derose2012 0.41 fF/um.
- RF loss per sqrt(GHz): renaud2023 1.35 dB cm^-1 GHz^-1/2 (p.3).
- Roll-off slope (dB/GHz): nelan2022 ~0.1 dB/GHz.
- Mode volume: zhong2026 0.12 um^3.
- Series resistance: zhong2026 150 ohm (design).
- Material resistivity / coercive field: eltes2020 BTO >1e9 ohm m, ~8e6 V/m.
- Chirp parameter: wolf2018a |alpha| ~0.42.
- Eye SNR: bao2026a 3.12 dB; zhong2026 8.23 / 6.07 / 3.98 / 3.17 dB.
- Comb line count and spectral shear: renaud2023 >50 lines, +/-6.6 GHz.
- Optical resonance bandwidth in GHz: bao2026a ~100 GHz.

## Missing orgs
- None. All needed org ids exist. NANOLN appears only as a wafer supplier in notes.

## Coordinator questions
1. eltes2020 merged side components (wg_si_bto, wg_si_ref, wg_sin_bto, wg_sin_ref) say authors are not mapped to affiliations; p.1 superscripts map them and p.6 contributions name the fabricating authors at IBM Research - Zurich. Recommend fab org_ibm_research_zurich in a coordinator patch.
2. Tuning-efficiency sign: this batch stores -37 / -80 pm/V (convention v, basis derived); mohl2025 kept printed magnitudes. Recommend a sweep to one convention (negative under reverse bias, as the schema states).
3. feng2022 mod_b deleted (SFDR only). Recommend restoring it if an SFDR parameter is added to the registry.
4. wolf2018a process_name left empty; paper prints "standard 248 nm DUV optical lithography process at A*Star IME". Recommend following kieninger2020 precedent (empty) unless a generic IME process name is agreed.
5. derose2012 z0_ohm 50 entered as design_target on rows a and b (stated termination target). Recommend keep; confirm design_target is wanted for termination targets.
6. eltes2020 mod_b off-resonance IL left empty on self-contradiction (0.993 vs -0.3 dB). Recommend keep empty unless the coordinator accepts the transmission figure as settling it (-0.03 dB).
