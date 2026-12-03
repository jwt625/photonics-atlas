# eo_gf_08 batch report (2026-12-02)

Papers: anjali2025, chen2026, hulyal2026, kohli2025, lin2025, liu2026b, schwarzenberger2026a, soma2025, yin2026, zhang2026a. Every text.md read in full; figure renders checked where values were read or a conflict needed a look.

## Check

`scripts/eo_gf_check.py data/_staging/components/eo_mod/gf/eo_gf_08/patch.yaml --papers <the 10 papers>`: run 1 = 314 changes, run 2 = 0 changes, errors 0 (the 'all papers: 15' count is rows with no performance metric in other batches; none in this batch).

## Counts

| paper | components changed | metrics changed | metrics added | deleted |
|---|---|---|---|---|
| anjali2025 | 0 | 0 | 21 | 0 |
| chen2026 | 1 | 2 | 4 | 0 |
| hulyal2026 | 1 | 1 | 3 | 0 |
| kohli2025 | 3 | 19 | 12 | 0 |
| lin2025 | 3 | 12 | 4 | 0 |
| liu2026b | 1 | 9 | 8 | 0 |
| schwarzenberger2026a | 0 | 7 | 15 | 0 |
| soma2025 | 2 | 10 | 7 | 0 |
| yin2026 | 4 | 22 | 11 | 0 |
| zhang2026a | 0 | 3 | 9 | 0 |
| total | 15 | 85 | 94 | 0 |

Pending values resolved: 7 / 7 (chen2026 1, hulyal2026 1, lin2025 1, schwarzenberger2026a 4). Basis conflicts listed for these papers: none.

Fab set: kohli2025 (org_ligentec, 3 rows), lin2025 (org_epfl + CMi / IPHYS facilities, 3 rows), soma2025 (org_the_university_of_tokyo + Takeda / UTokyo nanofab platform facilities, 2 rows), yin2026 (org_amf + process 'AMF 220 nm SOI MPW', 4 rows). Fab left empty (no named org): anjali2025 (design only), chen2026, hulyal2026, liu2026b, schwarzenberger2026a, zhang2026a.

## Coordinator questions

1. hulyal2026: aggregate net 1.6943 Tbit/s over the eight-MZM array (p.3). Recommendation: keep it off the single-MZM row; add an array-level row only if the atlas wants transmitter aggregates.
2. kohli2025: Lumiphase 'growth and integration of the BTO'. Recommendation: note (film supplier), not fab.
3. kohli2025 side components in data/components (gc_cband, vdc_sin_bto_cband, bto_waveguide_cband, ppc_100nm_slot, ppc_150nm_slot) have empty fab. Recommendation: coordinator fix org_ligentec on the SiN-based parts (GC, VDC) from p.10 'SiN wafers were fabricated by Ligentec'; leave the BEOL plasmonic parts empty.
4. anjali2025: substrate II VpiL 4.5 V cm (Table 2) contradicts delta n_eff and Fig. 9(b) (about 52 V cm). Recommendation: keep out, as in the EO row.
5. lin2025: power handling > 30.7 dBm (1.17 W, p.8) kept on the IMDD demo row because the device is not stated. Recommendation: keep.
6. chen2026: sidewall angle 69 deg entered with the reference plane inferred from the inset widths. Recommendation: keep (only the film-plane reading is consistent).
7. soma2025: printed 'Takeda Cleanroom' mapped to org_takeda_sentanchi_super_cleanroom (as akazawa2026). Recommendation: add 'Takeda Cleanroom' as a printed alias in org_aliases.csv.
8. soma2025: the 1.6 Gb/s PAM4 point reads about 1e-2 on Fig. 4g (above 7% HD-FEC, below 20% SD-FEC) while the text says 'below the FEC threshold'. Recommendation: keep the figure-read criterion in condition.
9. zhang2026a: VpiL 3.4 V mm does not name its device (0.5 mm row gives 3.35, 1 mm row 3.2). Recommendation: keep out, as in the EO row.
10. yin2026: symbol rate 140 GBd entered as derived from the printed 140 Gb/s NRZ line rate. Recommendation: keep (NRZ, 1 bit per symbol).

## Registry gaps (proposed parameters)

- `capacitance_ff_per_um` (fF/um, junction capacitance per length): anjali2025 1.93086 / 1.03638 / 0.219631 (p.10).
- `slab_resistance_ohm_um` (ohm um): anjali2025 22731.3 / 17154.1 / 56495.7 (p.10).
- `bias_drift_db` (dB over a stated time): chen2026 < 1 dB over 60 min (p.5); lin2025 0.4 dB over 15 h (p.8).
- `eo_response_drift_pct`: chen2026 5.8% over 2 h (p.7-8).
- `rf_loss_coeff_db_per_cm_sqrt_ghz`: chen2026 0.74 (p.5).
- `bw1db_ghz` (1-dB EO bandwidth): liu2026b > 67 GHz at 0 V (p.1-2).
- achievable information rate (Gbit/s): hulyal2026 per channel (Fig. 2(d),(g)); lin2025 449 Gbit/s; schwarzenberger2026a.
- Vpi wafer variation (%): lin2025 < 5% over nine fields (p.8, p.11).
- free-space modulator figures of merit: required voltage Vreq (V), reflectance swing dR (1), efficiency eta = dR/Vreq (1/V): soma2025 2.5 V / 0.63 / 0.25 and 11.2 V / 0.68 / 0.061 (p.5-6, Extended Data Table I p.13); and `confinement_factor_pct` does not list the modulator class (soma2025 0.25, simulated).
- `peaking_inductance_ph`: yin2026 400 pH (p.2); eye SNR (linear): yin2026 4.53 / 5.08 / 4.07 (p.3).
- `eo_phase_drift_pct` (HTOL retention): zhang2026a < 20% projected over 10 years after > 1000 h at 70 C (p.2); `linear_drive_max_vpp_v`: zhang2026a 20 Vpp (p.1).

## Missing orgs

None. All orgs used or named (Ligentec, Lumiphase, EPFL, CMi, IPHYS cleanroom, BRNC, The University of Tokyo, Takeda Sentanchi Super Cleanroom, UTokyo Nanofabrication Platform Center, AMF) are in data/registry/organizations.csv. 'Takeda Cleanroom' lacks a printed alias (question 7).

## Environment notes

- Data volume nearly full (about 165 MiB free at the start, 3.7 GiB at the end; first bash call hit ENOSPC). Nothing was deleted.
- One read-only `git status --short` was run in the worktree by mistake (the brief says no git); nothing was changed by it.

## Per-paper notes

### anjali2025 (design study, all simulated; 3 modulator rows)

- Added 21 metrics (a: 7, b: 7, c: 7), changed 0, deleted 0; components 0 added / 0 deleted. No pending values, no basis conflicts.
- Added: delta n_eff per substrate (p.6), carrier-induced loss bounds (p.4, p.12), RC-limited bandwidth estimates (method indirect, p.10), every simulated eye as data_rate_gbps with the BER annotation (Figs. 14-16, p.11), eye ER annotations as dynamic_extinction_db (unit not printed; dB implied by the eye levels), Vpi 5 V at 6.45 mm for substrate III (p.6, p.8).
- Not entered: substrate II VpiL 4.5 V cm (Table 2, p.7) contradicts delta n_eff 7.4e-6 (p.6) and Fig. 9(b) (both about 52 V cm); kept out as in the EO row. Y-splitter loss 2.6 dB is a model input from ref. [29] (rule 3). Effective indices 3.4706 / 3.4542 / 2.5675 (no modulator parameter). Contact pad width 50 um (pad, not the signal line). RF loss and RF group index only as Fig. 11 curves (no stated values).
- Registry gaps: junction capacitance per unit length (1.93086 / 1.03638 / 0.219631 fF/um, p.10 Sec. 2.3.2; proposed `capacitance_ff_per_um`, fF/um, "junction capacitance per unit length"); slab resistance (22731.3 / 17154.1 / 56495.7 ohm um, p.10; proposed `slab_resistance_ohm_um`).
- Fab / facility: design only, none.
- Judgment: eye ER annotations entered in dB as printed numbers; wavelength left inferred on converted rows (1550 nm is the design target, p.2, not printed with each value).

### chen2026 (TFLT MZM, 1 row; side component ring_loss already merged)

- Added 4 metrics (Vpi over 50 Hz-500 kHz, slab 300 nm, sidewall angle 69 deg, Z0 design 50 ohm), changed 2 (m1 / m2 wavelength stated at 1550 nm, p.5), component notes updated. Pending 1 / 1 resolved (slab_thickness_nm 300 = 600 - 300 nm, p.2).
- Not entered: 3-dB bandwidth (text > 67 GHz vs measured trace below -3 dB near 57, 64 and 66-67 GHz, Fig. 4(a) p.6; checked on the render, EO ruling kept); RF loss alpha0 0.74 dB/cm/GHz^0.5 (disagrees with the measured curve); IL and ER not reported; cascaded dual-ring DC-drift ring (normalized EO response only, no absolute tuning efficiency; Fig. 5, p.7-8).
- Registry gaps: output power drift at quadrature (< 1 dB over 60 min, p.5 Sec. 3; proposed `bias_drift_db`, dB over the stated time in condition); EO response stability (std 0.026 normalized, variation coefficient 5.8% over 2 h for TFLT vs 32% for TFLN, p.7-8; proposed `eo_response_drift_pct`); RF loss coefficient alpha0 (0.74 dB cm^-1 GHz^-1/2, p.5; proposed `rf_loss_coeff_db_per_cm_sqrt_ghz`).
- Fab: empty ('we design and fabricate', authors at four institutions; D80b). No facility.
- Judgment: sidewall angle entered (EO had left it empty for an unstated reference plane): 69 deg can only be the angle to the film plane given the inset widths.

### hulyal2026 (OFC 2026 W1A.7, LTOI AWG-MZM-AWG transmitter; 1 row; AWG and edge taper already merged)

- Added 3 metrics (80 GBd PAM8 symbol rate; per-channel net data rate ranges PAM8 197-223 and PAM4 186-191 Gb/s, figure readings), changed 1 (m2 condition and stated carrier band), component notes updated. Pending 1 / 1 resolved (max net rate 223, Fig. 2(g), read on the render; entered as the range maximum).
- Not entered: aggregate net 1.6943 Tbit/s (p.3; array of eight MZMs, see question); achievable information rate per channel (Fig. 2(d), (g); no parameter); MZM IL, ER, EO bandwidth (not reported).
- Fab: empty (passive 'designed and fabricated', authors at EPFL, KIT, SIMIT). No facility named.
- Judgment: the Vpi row keeps wavelength_inferred (the DC Vpi measurement has no stated wavelength); data rows carry band c_band from the stated carriers 192.517-193.259 THz.

### kohli2025 (plasmonic BTO-on-SiN: MZM, IQ, O-band racetrack; 5 side components already merged)

- Added 12 metrics (IQ fiber-to-fiber IL 22.5 dB at 1530 nm; DSP / FEC / fiber operating points of all three devices: MZM 4PAM 170 GBd, 8PAM 96 GBd, 196 GBd and 160 GBd linear EQ, 256 GBd 2PAM and 160 GBd 4PAM after 400 m; IQ 192 GBd linear EQ, 192 GBd HD-FEC, 160 GBd KP4; RT 176 and 140 GBd linear EQ). Changed 19 metrics: wavelength stated (IL at 1550 nm p.4 / p.5, data carriers 1550 nm p.9-10 and 1315.7 nm p.10, RT fiber-to-fiber 1310-1315 nm p.6); conditions made explicit; plasmonic prop loss (dB/um -> dB/cm) basis measured -> derived (D256); geometry (lengths printed in um, BTO ~200 nm, slot widths 100 / 150 nm) measured -> design_target (D402, no measurement stated). Components: fab_org_ids org_ligentec on all three rows.
- No pending values, no basis conflicts.
- Not entered: grating-coupler efficiencies -2.2 / -1.4 dB and O-band -3 dB (p.3; cited to ref. 56, the authors' earlier paper, D259); 8.1 dB and ~12 dB projected fiber-to-fiber (simulation); 0.33 dB/um plasmonic loss (derived from material properties, projection); 140 GBd with < 10 FFE taps (Fig. 5(b), detail); RT 'below HD-FEC for rates below 180 GBd' (bound, kept as a note); 8PAM line rate (not printed); RT 3-dB bandwidth (not stated; Fig. 4(d) flat to about 70-75 GHz); Pt heater (geometry only); IQ footprint 0.75 x 2.15 mm2 (no parameter).
- Fab: org_ligentec (p.10 Author contributions 'SiN wafers were fabricated by Ligentec'; p.8 photonic foundry, 8-inch). BEOL modulator process by authors at ETH Zurich, Ligentec and Lumiphase (ambiguous, D80b). Lumiphase 'growth and integration of the BTO' kept a note (see question). BRNC: cleanroom operations team thanks (staff thanks, no facility).
- Side components (data/components, not patched here): cmp_kohli2025_gc_cband, _vdc_sin_bto_cband, _bto_waveguide_cband, _ppc_100nm_slot, _ppc_150nm_slot have empty fab; the same Ligentec statement applies to the SiN-based parts (GC, VDC), see question.

### lin2025 (Cu-damascene TFLT MZMs, Nat. Commun. accepted manuscript; 3 rows: 16 mm, 6 mm, IMDD demo)

- Added 4 metrics (simulated VpiL 2.64 V cm; PAM8 180 GBd symbol rate; PAM4 416 Gbit/s line rate; power handling > 30.7 dBm from 1.17 W). Changed 12 metrics: film thickness, etch depth and slab (3 rows each) measured -> design_target (D402: purchased wafer / stated without a measurement); demo-row data rows get the stated 1550 nm carrier (p.13) and explicit conditions. Components: fab org_epfl and facility org_center_of_micronanotechnology + org_epfl_institute_of_physics_cleanroom on all three rows (p.19 Acknowledgments: samples fabricated in CMi and the IPHYS cleanroom, D448); demo-row notes updated.
- Pending 1 / 1 resolved: optical_power_handling_dbm 30.7 (1.17 W is in the main text, p.8; device length not stated, kept on the demo row as in the EO atlas).
- Not entered: Vpi wafer variation < 5% over nine fields and fluctuation < 0.1 V (p.8, p.11; no parameter); bias drift 0.4 dB over 15 h at 1.75 mW on the 6 mm device (p.8; registry gap as for chen2026); microwave loss of the 16 mm test CPW and 2-4 dB/cm of microstructured test electrodes (figure / supplement only); S21 device-to-device < 0.1 dB at 60 GHz (no parameter); achievable information rate 449 Gbit/s (no parameter); 27 um signal width (dimension of the CPW test structure, Fig. 2(d) inset; not stated for the modulator); electrode resistivity 2.04 uOhm cm (material).
- Fab / facility as above; no process name (in-house copper Damascene flow, no named process). Wafer supplier NANOLN is a note.
- Judgment: net data rate 423 Gbit/s keeps basis derived (line rate x code rate, p.9-10), as converted.

### liu2026b (OFC 2026 W2A.14, serpentine segmented Si MZM, O-band; 1 row)

- Added 8 metrics (3-dB bandwidth > 100 GHz at -2 V as author_estimate, D435; Z0 52 ohm design; per-segment length 950 um; eye ER at 64 / 96 / 112 / 128 / 160 GBd). Changed 10: row statistic 'mean' removed from bandwidth, IL and eye ER (single statements; only Vpi is the mean of two measurements, n_samples 2 added); bias 0 V on the > 67 GHz bandwidth; conditions explicit; geometry (220 nm Si, 150 nm etch, 380 nm rib, 2 um BOX) measured -> design_target (D402). Component notes updated.
- No pending values, no basis conflicts.
- Not entered: 1 dB EO bandwidth > 67 GHz (registry gap, see below); 40 ohm termination, doping levels, 100 um arm imbalance, footprint 2.25 x 0.45 mm (no parameters); total length (not stated).
- Registry gap: 1-dB EO bandwidth (> 67 GHz at 0 V, p.1 Abstract, p.2 Sec. 3; proposed `bw1db_ghz`, GHz, "1-dB electro-optic bandwidth, reference frequency in condition").
- Fab: empty (passive 'fabricated on a SOI platform', no org named). Authors at XIOPM (CAS) and UCAS.

### schwarzenberger2026a (O-band SOH MZM, IEEE JSTQE accepted version; 1 row; GC, MMI, converter, strip waveguide already merged)

- Added 15 metrics: the four pending values (VpiL 0.046 V cm, slot prop loss 44.4 dB/cm, RF loss about 140 dB/cm at 100 GHz, sidewall 80 deg), slot width 160 nm and rail height 205 nm (TEM), PAM4 176 / 144 / 112 GBd results with drive and BER, 352 Gbit/s line rate, NDR 310.9 Gbit/s at sub-1 Vpp, drive thresholds 0.76 / 1.08 / 0.68 / 0.94 Vpp per FEC limit. Changed 7: wavelengths stated (Vpi at 1310 nm p.4; ER around 1330 nm Fig. 1(b) caption; data at 1326 nm p.4-5), conditions explicit, length 500 um basis derived -> design_target (printed in um).
- Pending 4 / 4 resolved (all inputs are in the main text: p.1 / p.4, p.7 Table I, p.11 App. B, p.8 App. A).
- Not entered: FCA-only loss 1.1 dB/mm and optimized-design projections (0.21 / 0.13 V mm, 100 GHz, < 2 dB IL; simulations of other geometries); RC corner 54 GHz and RF-loss-limited 95 GHz (model components); Gamma 0.17 (no parameter); 9 dB fiber-chip coupling and -8.3 dBm after the DUT (no device IL); GC / MMI / converter values (already side components); overetch 215 nm into the BOX and edge radius 40 nm (no parameter).
- Fab: empty. The slot waveguides come from 'a commercial silicon photonic (SiP) foundry' (p.2-3) that is not named; OEO deposition and poling by the authors (KIT and SilOriX, ambiguous). No acknowledgments section, no facility.

### soma2025 (Nat. Nanotechnol. 2025, arXiv v1; SOH free-space metasurface modulators; 2 rows)

- Fab and facility set on both rows: fab org_the_university_of_tokyo; facility org_takeda_sentanchi_super_cleanroom; org_nanofabrication_platform_center_of_school_of_engineering_the_university_of_tokyo (p.12 Acknowledgements 'fabricated in part at Takeda Cleanroom with help of Nanofabrication Platform Center ...', D448; author contributions: G.S. performed the fabrication). JRD1 supplier NLM Photonics stays a note.
- Added 7 metrics: mod_a PAM4 drive 0.8 Vpp (m12), NRZ 50 Mb/s line rate (m13), Si 400 nm (m14), period py 700 nm (m15); mod_b PAM4 0.8 GBd with DSP (m9), NRZ 1.0 Gb/s (m10), Si 400 nm (m11). Changed 11: mod_a IL / ER wavelength stated (1563.15 nm, p.5); data rows get format and criterion in condition; mod_b data rows moved to the stated 1560.2 nm (p.6, was 1562.7 nm inferred); length_um basis derived -> design_target on both rows (size printed in um; set in design).
- No pending values, no basis conflicts.
- Judgment: mod_b 1.6 Gb/s PAM4 BER about 1e-2 (Fig. 4g) sits above the 7% HD-FEC line and below 20% SD-FEC; text says 'below the FEC threshold'. Criterion written as read from the figure.
- Not entered: Vreq 2.5 V / 11.2 V and efficiency eta 0.25 / 0.061 1/V (authors' free-space figures of merit; registry gap), reflectance swing dR 0.63 / 0.68 (gap), confinement factor 0.25 (simulated; confinement_factor_pct does not list modulator), poling 100 V/um at about 85 C, doping about 1e18 cm-3, contact resistance > 1 kohm (separate measurement, no modulator parameter), simulated Q 890 / 1.8k / 344, expected bandwidth about 2.6 GHz and > 100 GHz InP projection (simulations), DBR section lengths 154 / 198 nm.
- Registry gaps: free-space required voltage Vreq (V; voltage to shift the resonance by one linewidth), reflectance modulation swing dR (1), modulation efficiency eta = dR/Vreq (1/V); all p.5-6, Extended Data Table I (p.13).

### yin2026 (OFC 2026 M2A.1, O-band Si Euler microring with inductive peaking; 4 rows, one physical no-inductor ring at three IL points; facet coupler already merged)

- Components: fab org_amf and process_name 'AMF 220 nm SOI MPW' on all four rows (p.2 Sec. 2 'fabricated by a 220 nm silicon-on-isolator multi-wafer project (MPW) provided by advanced micro foundry (AMF)').
- Added 11 metrics on mod_a: 100 Gb/s NRZ eye ER 1.9 dB (Fig. 3(c)); line rates 100 / 140 Gb/s NRZ and 224 Gb/s PAM4; TDECQ 4.09 / 4.18 dB (224 / 256 Gb/s, SD-FEC 1.8e-2, 64-tap FFE); symbol rate 140 GBd (NRZ, derived from the printed line rate); Euler effective radius 3.6 um; width 400 / 800 nm (wmin / wmax); static resonance-dip ER about 20 dB (Fig. 1(e) reading). Changed 22: bias -3 V on all bandwidth and data rows (Fig. 2 / Fig. 3 captions); data-row conditions (format, equalizer, SNR / TDECQ criterion); 220 nm SOI, 130 nm rib, 90 nm slab measured / extracted_from_figure -> design_target on all four rows (MPW layer and Fig. 1(b) schematic labels, D402).
- No pending values, no basis conflicts.
- Not entered: simulated Euler / circular bend loss 21 / 44 dB/cm (FDTD); 4 um equal-FSR circular radius (comparison design); 400 pH inductance (no parameter); SNR 4.53 / 5.08 / 4.07 (in condition only); 6 dB per facet coupling (already on the side component); 256 Gb/s PAM4 symbol rate (not printed); operating wavelength (not printed; Fig. 1(e) dips near 1309 / 1326 nm).
- Registry gaps: inductive-peaking inductance (400 pH, p.2; proposed `peaking_inductance_ph`); eye SNR (linear, p.3; proposed `eye_snr`).

### zhang2026a (OFC 2026 M2B.4, Si-FenGlass slot MZM; 2 rows: 0.5 mm transmission device, 1 mm low-frequency Vpi device)

- Added 9 metrics: mod_a net rates 330 (176 GBd PAM4, HD-FEC), 330 (136 GBd PAM6, HD-FEC), 358 (224 GBd PAM4, SD-FEC), 403 Gb/s (168 GBd PAM8, SD-FEC); symbol rates 176 (PAM4 HD-FEC), 200 (PAM6), 168 GBd (PAM8); Si 220 nm design_target; mod_b Vpi about 2.84 V at 50 mHz (Fig. 2(b) reading). Changed 3: drive and data-row conditions (format, FEC, 100 m SSMF, 41-tap FFE + 1-tap DFE).
- No pending values, no basis conflicts.
- Not entered: VpiL 3.4 V mm (p.1-2; device not stated: 6.7 V x 0.5 mm = 3.35, 3.2 V x 1 mm = 3.2; EO ruling kept, see question); linear EO phase to 20 Vpp, about 0.5 MV/cm, no breakdown (instrument limit; no parameter); HTOL > 1000 h at 70 C, 4 Vpp, about 10 dBm, projected < 20% EO-phase decrease over 10 years (power-law fit; registry gap); received RF spectrum (Fig. 1(b), combined Tx / probe / PD response, not an EO bandwidth); IL and ER not reported.
- Wavelength left inferred on the 1550 nm rows: the ITLA is set at 1550 nm and then tuned to quadrature (p.3), so the operating wavelength is not printed.
- Fab: empty ('a standard commercial foundry process', foundry not named; FenGlass ink by Polaris Electro-Optics, a material supplier and author affiliation, kept a note). No facility.
- Registry gaps: HTOL EO-phase retention (% change over the stated time and temperature; proposed `eo_phase_drift_pct`); maximum linear drive amplitude (20 Vpp; proposed `linear_drive_max_vpp_v`).

