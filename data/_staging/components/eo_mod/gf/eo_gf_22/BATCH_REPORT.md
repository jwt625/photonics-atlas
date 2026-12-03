# eo_gf_22 batch report (2026-12-02)

Papers: cai2026, he2019, kharel2021, navarro2026, patel2026, schwarzenberger2023a, sun2026a, thureja2025, zhang2024, zhang2026b.

Check: `scripts/eo_gf_check.py` run 1 294 changes, run 2 0 changes, errors 0.

Patch totals: 8 component edits, 95 metric edits, 86 metrics added, 1 component added, 0 deletions. Coordinator correction D1024 applied: no converted derived rows were deleted, so nothing had to be restored.

## Per paper

| paper | component edits | metric edits | metrics added | components added | deleted |
|---|---|---|---|---|---|
| cai2026 | 0 | 10 | 8 | 0 | 0 |
| he2019 | 2 | 11 | 8 | 0 | 0 |
| kharel2021 | 2 | 16 | 6 | 0 | 0 |
| navarro2026 | 0 | 24 | 24 | 0 | 0 |
| patel2026 | 0 | 0 | 0 | 0 | 0 |
| schwarzenberger2023a | 0 | 3 | 16 | 0 | 0 |
| sun2026a | 2 | 4 | 9 | 0 | 0 |
| thureja2025 | 0 | 0 | 0 | 0 | 0 |
| zhang2024 | 2 | 3 | 8 | 1 | 0 |
| zhang2026b | 0 | 24 | 7 | 0 | 0 |

## Pending values (4 of 4 resolved)
- kharel2021 slab_thickness_nm 250 (mod_a, mod_b): derived, 600 nm film - 350 nm etch (p.3), per D1024.
- schwarzenberger2023a max baud 100: symbol_rate_gbd 100, derived from 100 Gb/s OOK (p.1), per D1024.
- sun2026a capacitance_ff 4330: author_estimate, lumped parallel-plate estimate with a library BTO permittivity (p.34 Supp. Note 7).

## Basis conflicts
- kharel2021 mod_b-m5 (13 dB fiber-to-fiber IL through a GC pair, p.4): kept measured (own measurement); 1560 nm now stated.

## Main changes by paper
- cai2026: bias, wavelength window and PAM-4 conditions on the existing rows; Ge lengths moved to design_target. Added IL < 2.3 dB over 1590-1610 nm, 120 Gb/s NRZ at 5 wavelengths, TDECQ 4.46 dB (Fig. 4(f)), Cj 7 fF (author_estimate, RC fit with fixed inputs), Ge width 700 nm and Si thickness 220 nm. Fab: none stated.
- he2019: fab Sun Yat-sen University + South China Normal University (p.9 author contributions). VpiL rows measured (D1019); 714 fJ/bit energy noted as an estimate with an assumed 50 ohm load. Added BOX 3 um, 56 GBd PAM-4, 100 Gb/s OOK, dynamic ER 11.8 / 6.0 / 5.5 / 5.0 dB at 56 / 72 / 84 / 100 Gb/s (Fig. 4). Converted symbol_rate 100 GBd row kept (D1024). Vpi 7.4 V settled by Fig. 2(a); the caption's 4.5 V is noted.
- kharel2021: fab HyperLight (first-person fabrication statement, p.3; NanoLN wafer is a supplier). 1560 nm stated on the EO rows; IL < 1 dB measured with a reference structure; film, etch, gap and electrode thickness moved to design_target. Added slab 250 nm (derived), SiO2 cladding 1 um, RF Vpi 1.6 V at 50 GHz (mod_b), n_rf 2.23 (mod_a).
- navarro2026 (simulation only): 1550 nm stated (Table 1); minimum lengths simulated. Added FOM vpi_l_alpha_v_db 5.3 / 4.0 / 4.0 / 8.0 / 5.8 / 5.8 V dB, core 400 nm and BOX 2 um on every row, simulated bandwidths 3.1 and 12.2 GHz (mod_b) and 28.2 GHz (mod_e), and mod_a loss 306 / 134 / 46 dB/cm (converted from dB/um at mobility 1000 / 2500 / 10 000 cm2/Vs). The conclusion swaps the 82 and 48 um lengths; Table 1 is kept as the repeated reading, and the conflict is in the notes.
- schwarzenberger2023a: 1532 nm stated. Added 70 GBd PAM-4, 100 GBd (derived), OOK 100 / 90 / 60 (terminated) / 60 (unterminated) / 10 Gb/s, an estimated on-chip drive voltage per OOK point (author_estimate), and 100 / 71 / 38 / 2 fJ/bit (unit converted). Fab: none stated.
- sun2026a: fab Harvard University, facility Harvard CNS (p.17, p.16). BTO grown by La Luce Cristallina / UT Austin co-authors on a Soitec SOI wafer; this is material supply, recorded in notes only. 1579.2 nm resonance stated. Added C 4330 fF (estimate), unterminated EO bandwidth about 0.6 GHz, tuning -65 pm/V (0-20 V), pillar periods 990 / 865 nm and pillar width 200 nm. The buffer_oxide_um 3 rows are the BOX and are left for the coordinator sweep.
- zhang2024: fab left empty: the fabrication text is passive voice and the acknowledgment only thanks staff for help; the NANOLN wafer is a supplier. VpiL measured; optical loss < 0.1 dB/cm moved to author_estimate (no measurement shown); Z0 46 ohm measured. Added RF loss about 20 dB/cm at 500 GHz (extrapolated, derived), cladding 0.5 um, and RF Vpi 8 V at 500 GHz (mod_b). New side component cmp_zhang2024_thz_dfg (frequency_converter.sfg_dfg): conversion efficiency 4.86e-4 / 4.13e-4 / 2.9e-4 %/W at 500 / 400 / 300 GHz, 10 mm length.
- zhang2026b: 1310 nm stated; VpiL, n_rf and index rows measured; propagation loss 0.37 dB/cm as a mean at 1330 nm plus std 0.06. Geometry and BOX rows moved to design_target. Added cladding 1 um on all three rows, wafer VpiL mean 2.37 and std 0.35 V cm, and a bandwidth range of 93-110 GHz (mod_c).
- patel2026: a review that only cites other papers' devices. It had no converted rows, so nothing was deleted and nothing entered. Cited works in its Table 1: 10.1364/OFC.2025.M3K.5, 10.1364/OFC.2025.Th1E.3, 10.1364/OFC.2022.M2D.4, 10.1364/PRJ.441791, 10.1109/JLT.2025.3561153, 10.1364/OE.560256, 10.1038/s41467-024-45301-3, 10.1364/CLEO_SI.2021.SF1C.3, 10.3390/electronics13152890, 10.1109/LPT.2022.3170554.
- thureja2025: material-only measurement (r33 of a Teng-Man test capacitor); no modulator device, nothing entered.

## Values not entered
- cai2026 180 GHz RC-limited bandwidth (model limit, notes only).
- he2019 > 100 GHz velocity-mismatch bandwidth (model limit, notes only).
- sun2026a RC estimates 1.47 / 0.74 GHz (notes only).
- Parameters with no registry entry, listed under registry gaps below.

## Judgment calls
1. navarro2026: the 6.5 / 15.2 GHz bandwidths from the equivalent-circuit model are kept as simulated values. The whole paper is a simulation, so they are its design results, not an RC limit on a measured device.
2. zhang2024: RF Vpi 8 V at 500 GHz is printed in the abstract, p.3, p.6, the discussion and SI Table 2. Fig. 3(c) shows about 10.5 V (smoothed) and about 8.3 V (calculated). The repeated reading was kept and the conflict is in the notes.
3. he2019: 2.5 dB IL is kept on the 3 mm row (the abstract and Table 1 differ on which device).
4. zhang2026b: the 2.27 index is stored as group_index, because the figure legend reads ng.
5. kharel2021: n_rf 2.23 is placed on the 10 mm row, beside the RF loss of the same electrode.
6. zhang2024: the 145 / 310 GHz bandwidths stay derived.

## Coordinator questions
1. The merged side component cmp_he2019_vac_si_ln (data/components) has an empty fab. Recommendation: set fab_org_ids to org_sun_yat_sen_university;org_south_china_normal_university (p.9 author contributions).
2. navarro2026 model bandwidths on the simulated design rows: keep or move to notes? Recommendation: keep as simulated.
3. zhang2024 RF Vpi 8 V at 500 GHz against Fig. 3(c) at about 10.5 V. Recommendation: keep 8 V (repeated reading).
4. he2019 IL 2.5 dB device identity. Recommendation: keep on the 3 mm row.
5. zhang2026b: "phase index" 2.27 stored as group_index. Recommendation: keep.
6. zhang2024 bandwidths 145 / 310 GHz: derived or measured? Recommendation: keep derived, because both are extrapolated beyond the measured band.
7. Rows to move from buffer_oxide_um to box_thickness_um (sun2026a; zhang2026b BOX row): left for the coordinator sweep.

## Registry gaps
- Series resistance for modulators: cai2026 Rs 60 ohm (p.2).
- Eye SNR: cai2026 5.44-5.70 (p.3).
- SFDR: he2019 99.6 / 95.2 dB Hz^2/3 at 1 / 10 GHz (p.6).
- RF loss per sqrt(GHz): kharel2021 0.26 and 0.69 (p.4); zhang2024 0.264 plus a dielectric term of 0.028 dB/cm/GHz (p.5).
- S11: kharel2021 < -15 dB (p.4).
- Free-space transmittance modulation efficiency: sun2026a 0.014 and 0.020 1/V (p.8, p.10). The same paper also gives a transmittance contrast of 0.25 / 0.24, a confinement factor of 0.8 (simulated) and a coercive voltage of 20 V.
- Gate-dielectric spacer thickness (20 nm) and cap thickness (Si3N4 300 nm): navarro2026.
- THz output power of a converter: zhang2024 about -65 dBm at 8 dBm pump (p.8).
- Electrode segment / loading period dimensions: kharel2021 and zhang2024 (notes only, D1017).

## Missing orgs
None. NanoLN, NANOLN and Soitec are wafer suppliers, recorded in notes only.
