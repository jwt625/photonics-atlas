# eo_gf_16 batch report (DevLog-021 gap-fill), 2026-12-02

Patch: `patch.yaml` (15 component edits, 55 metric edits, 50 metrics added, 1 component added, 2 components deleted,
2 attribute edits, 6 attributes added). Check: `eo_gf_check.py ... --papers berman2026,hsu2024,kari2025,kim2025,sayem2026b,tan2024,witmer2020,xu2020,yeh2026,zhou2026`
-> errors 0 for these papers (13 across all papers belong to other batches); second run 0 changes.

D1024 (coordinator correction) applied: no metric rows were deleted in this batch, so nothing to restore; the only
change is the tan2024 total phase-shifter length (derived). Rows moved to author_estimate rest on an unstated or
model input (xu2020 grating-coupler loss, hsu2024 slab capacitance and VpiL conversion, berman2026 / kim2025 r_eff),
not on arithmetic. zhou2026 PAM4 line rate (2 x 182.5 GBd) still not entered: no FEC threshold is stated at 182.5 GBd.

## Per paper

| paper | comp. edits | metrics changed | added | comp. added / deleted |
|---|---|---|---|---|
| berman2026 | 3 | 9 | 6 | 1 / 0 |
| hsu2024 | 1 | 13 | 8 | 0 / 0 |
| kari2025 | 3 | 6 | 0 | 0 / 2 |
| kim2025 | 1 | 1 | 0 | 0 / 0 |
| sayem2026b | 1 | 3 | 0 | 0 / 0 |
| tan2024 | 0 | 3 | 11 | 0 / 0 |
| witmer2020 | 3 | 11 | 11 | 0 / 0 |
| xu2020 | 2 | 7 | 6 | 0 / 0 |
| yeh2026 | 0 | 0 | 0 | 0 / 0 |
| zhou2026 | 1 | 2 | 8 | 0 / 0 |

### berman2026
- Fab org_northwestern_university, facility org_nufab_facility_of_the_nuance_center on mod_a/b/c (p.10).
- mod_a-m1 propagation loss -> author_estimate (fit extrapolated to 100 % straight fraction, data cover about 18-67 %).
- r_eff rows (a-m2, b-m1) -> author_estimate; tuning rows (a-m4, b-m2) -> measured; lengths (a-m5, b-m3) -> design_target.
- mod_c-m1/m2: wavelength 1559.661 nm is stated (p.7), inferred flag cleared; VNA power -2 dBm in condition.
- Added electrode thickness 0.2-0.3 um (design_target) on mod_a and mod_b.
- New component `cmp_berman2026_mod_fp_rf` (modulator.cavity, Fig. 4(g)): 3-dB bandwidth about 11 GHz at Q about 7k and
  about 6 GHz at Q about 14k, with the two loaded Qs.

### hsu2024
- mod_a fab org_intel;org_oregon_state_university;org_materials_synthesis_and_characterization_facility, facility MaSC,
  process "Intel 300 mm SOI photonics process".
- VpiL and capacitance 333 fF -> author_estimate; tuning -> measured; length -> design_target; biases and 1317.54 nm
  (stated) added to conditions.
- Added 87 pm/V (depletion), 500 fF at -1.9 V (Supp. IV, p.19), 25 Gb/s, 1.75 Vpp; simulated Q 5000, 125 pm/V, ER 7.6 dB.
- mod_b: bias -1.5 V, m8 -> simulated, simulated Q 6000 at 0 V added.

### kari2025
- Fab org_luxtelligence, process "Luxtelligence open-source PDK" on mod_a/b/e (p.4).
- mod_a: 29 GHz bandwidth kept empty, both readings in notes (Methods give a 7.5 GHz VNA and a 12 GHz detector; the
  Fig. 4(c) trace runs to about 60 GHz; Q-limited cutoff about 31 GHz). Lettered-convention text removed from notes.
- ER rows a-m2, b-m3: extracted_from_figure -> measured (printed panel annotation).
- Deleted mod_c and mod_d: only results are AM/PM isolation 11.8 / 26.7 dB and detuning 0.2 / 0.12 nm (registry gaps).

### kim2025, sayem2026b
- kim2025: fab org_university_of_illinois_urbana_champaign (p.11); r_eff -> author_estimate.
- sayem2026b: fab org_nokia_bell_labs (p.5); m1-m3 C-band is stated in the abstract, inferred flag cleared.

### tan2024
- Pending `length_mm 0.8` resolved under D1024: length_um 800 (derived, 2 x 400 um phase-shifter straights, p.3-4; matches
  the printed coverage f = 0.894), plus the printed 400 um per straight (design_target).
- Added ER range 20-37 dB, radius 15 um, width 370 nm, Si 220 nm, photon lifetime 8.4 ps (unit conversion, origin not
  stated -> derived), 36 Gb/s (BER < 1e-6) and 40 Gb/s (BER < 1e-4), simulated 3.81 pm/V and metal loss 0.01 dB/cm.
- m4 ER -> statistic best, band cl_band (wavelength not stated); m9 tuning -> measured.
- Fab left empty (see question 7).

### witmer2020
- Facility org_stanford_nano_shared_facilities;org_stanford_nanofabrication_facility on all three rows (p.28); no fab named.
- converter: Q rows at about 7 mK, 1558 nm stated (abstract); added intrinsic Q 93,100 (overcoupled, Qe 25,300; p.11);
  3.70 pm/V -> measured; added 1.1 pm/V after UV fiber gluing (p.13); bandwidth > 0.01 GHz (no drop up to the 10 MHz
  generator limit, p.12); waveguide length 420 um; Si 220 nm; capacitor electrode width 3 um; capacitance 21 fF
  (simulated); CPW impedance about 100 ohm (design). Geometry rows and electrode-metal / substrate attributes -> design_target.
- slot: 80 pm/V -> measured; added loaded Q 30,000-60,000 after poling (p.7); slot width 180 nm.
- unslotted: 3.9 pm/V -> measured; added 2-6 pm/V over 9 devices on 4 chips.

### xu2020
- Fab org_sun_yat_sen_university on mod_a/b (p.10 contributions; NANOLN wafer is a material supplier).
- Basis conflicts a-m5 (1.8 dB) and b-m5 (1.45 dB) -> author_estimate: on-chip loss = measured fibre-to-fibre loss minus
  2 x 3.4 dB/facet grating-coupler loss whose origin is not stated.
- Sidewall 64 deg -> measured (SEM, Fig. 1(d)). Bandwidth about 48 GHz kept (Fig. 4(a) settles it).
- Added ER 24-28 dB (>10 devices), 220 Gb/s QPSK (KP4), 200 Gb/s error-free (BER < 1e-9), 240 Gb/s 16QAM (BER 8.6e-5),
  80 GBd 16QAM, 0.12 pJ/bit at 60 GBd (Vrms 0.85 V). Conditions added to m9-m11.

### yeh2026
- DC drift / hysteresis study; no device-level modulation value. Nothing entered. Fabrication at Harvard CNS (p.9).

### zhou2026
- Fab org_liobate (p.1); notes rewritten in plain words.
- Added TDECQ 3.7 / 2.5 / 2.3 / 1.9 / 2.6 dB (p.2, equalizer and FEC in condition), 160 and 180 GBd operating points,
  dynamic ER about 4.4 dB at 140 GBd (Fig. 2). Drive -> 1.3-2 Vppd range (AWG output).

## Registry gaps (not entered)
- kari2025: back-reflection about -5 dB; reflection bandwidth 4.65 / 8.64 nm; AM/PM isolation 11.8 / 26.7 dB; detuning 0.2 / 0.12 nm.
- hsu2024: leakage current 495 pA; series resistance 18 ohm (simulated).
- witmer2020: conversion efficiency 2.2e-9; conversion bandwidth 20.3 MHz; g0/2pi 330 Hz (400 Hz predicted); sideband
  suppression 9.5 dB; microwave resonator Qs (intrinsic 2640, total 1050; spiral about 800,000) and 1.2 kOhm impedance.
- berman2026: sideband asymmetry 6-8 dB; 15 comb lines.
- xu2020: S11 < -18 dB to 67 GHz. Supplementary Note 6 (Vpi 1.25 V MZM) not cached.

## Missing orgs
- Electron Microscopy Facility, Oregon State University (hsu2024 p.15, facility). Not entered.
- Harvard Center for Nanoscale Systems would be needed only if yeh2026 gets a row.

## Coordinator questions
1. kari2025 mod_c/d deleted (results only registry gaps, as guo2026 mod_b). Recommend: restore when an isolation parameter exists.
2. kari2025 mod_a 29 GHz left empty (setup vs trace contradiction). Recommend: keep empty unless the authors' setup is clarified.
3. berman2026 side rows lack fab org_northwestern_university while the modulator rows now carry it. Recommend: side patch.
4. xu2020 side rows lack fab org_sun_yat_sen_university. Recommend: side patch.
5. zhou2026 Vpi: text "2.7 V", figure "< 2.7 V"; kept qualifier lt. Recommend: keep.
6. berman2026 new FP-RF component (Fig. 4(g)). Recommend: accept; it is a separate device from mod_a/b/c.
7. tan2024 fab empty: "we patterned" but the affiliation (Ghent University-imec / IMEC) is ambiguous. Recommend: leave empty.
8. xu2020 on-chip IL -> author_estimate rather than derived. Recommend: accept (input loss value has no stated origin).
