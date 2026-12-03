# eo_gf_14 batch report (DevLog-021 re-ingestion), 2026-12-02

Papers: aihara2026, chen2022, li2026aa, lu2020, murai2025, powell2024a, rahman2025, shen2021, shen2025, zhang2026c.
Patch: `patch.yaml` (built by a scratchpad helper). Totals: 123 metrics added, 192 metrics changed, 6 metrics deleted;
21 component rows changed (fab / facility), 0 components added or deleted; 0 attribute ops. Pending values: 29 / 29
handled (21 entered as listed, 8 `max_baud_gbd` values represented by OOK line-rate rows, see Q8). Basis conflicts:
1 / 1 resolved (kept measured). Check: `eo_gf_check.py ... --papers <10 ids>` 0 errors for the batch; second patch run
0 changes. Supplements cached: lu2020 (PDF, paged), shen2025 (docx, no page markers); rahman2025 and li2026aa carry
their supplement inside / not at all (li2026aa Supplementary Notes 1-10 not cached).

## Per paper

| paper | metrics added | metrics changed | metrics deleted | components changed | pending |
|---|---|---|---|---|---|
| aihara2026 | 17 | 6 | 0 | 0 | - |
| chen2022 | 13 | 39 | 0 | 0 | 5 / 5 (see Q8) |
| li2026aa | 18 | 92 | 0 | 8 | 7 / 7 (see Q8) |
| lu2020 | 18 | 5 | 0 | 1 | 4 / 4 |
| murai2025 | 0 | 9 | 6 | 0 | - |
| powell2024a | 8 | 2 | 0 | 1 | 5 / 5 |
| rahman2025 | 17 | 16 | 0 | 3 | - |
| shen2021 | 3 | 7 | 0 | 1 | - |
| shen2025 | 29 | 16 | 0 | 7 | 8 / 8 |
| zhang2026c | 0 | 0 | 0 | 0 | - (no rows) |

### aihara2026 (OFC 2026 Th4A.1, membrane InGaAlAs EAM array on Si)
- Added: eye ER per channel at 400 Gbps (Ch1-4: 3.5 / 3.6 / 3.0 / 3.3 dB, p.2 Fig. 3(b-e)) and 448 Gbps (3.0 / 3.2 /
  2.8 / 2.7 dB, Fig. 3(f-i)); 400 Gbps PAM4 data-rate row (TDECQ below 6.4 dB, all channels); 0.4 V swing at 448 Gbps;
  TDECQ 4.7 dB at 200 GBd, below 4 dB at 180 GBd, below 6.4 dB at 400 Gbps, 6.1 / 6.4 dB single vs dual drive without
  FDIU (p.3 Fig. 4(c),(d)); crosstalk about 20 dB at 80 GHz and 10 dB at 110 GHz (p.3 Fig. 4(e)).
- Changed: temperatures (25 C for the EO response, 55 C for static / data rows, p.2), bias -1.5 V on bandwidth,
  conditions; length 100 um derived -> design_target (printed in um, p.1).
- Not entered: modulation efficiency 3.8 dB/V (registry gap R1), shoreline density 3.2 Tbps/mm and 1.6 Tbps aggregate
  (data_rate def excludes aggregates; gap R2), laser energy 0.12 pJ/bit (laser only), 200 GBd NRZ SNR 3.1 (no
  parameter). No fab statement (NTT authors; D80b).

### chen2022 (TFLN CLTW MZM on undercut Si)
- Pending resolved: ng_opt 2.2 for -a/-b/-c as group_index 2.2 (approx, extracted_from_figure, red dashed ng line,
  p.4 Fig. 2(d), p.6 Fig. 5(f); how ng was obtained not stated); rf_loss_db_per_cm 2.95 at 67 GHz derived from the
  fitted alpha0 0.36 dB/cm/GHz^0.5 (p.7); max_baud_gbd 100 not entered as a symbol rate (Q8), 100 Gb/s OOK entered.
- Added (-c): EO roll-off 0.76 dB at 50 GHz (p.8 Table I); OOK 100 and 80 Gb/s, PAM-4 80 Gb/s (40 GBd), 56 GBd symbol
  rate; dynamic ER > 9.7 dB (p.8); on all rows cladding 0.9 um (p.5-6).
- Changed: IL 0.2 dB on all three rows -> measured (printed -0.2 dB inset labels, p.6 Fig. 4; Q6); propagation loss
  0.15 dB/cm measured -> author_estimate (no measurement described, p.7); geometry measured -> design_target (film,
  etch depth, slab, rib width, gap, signal width, electrode thickness, BOX; no SEM measurement stated, D402); Vpi /
  VpiL / ER conditions.
- Basis conflict cmp_chen2022_mod_c-m6 (8.2 dB fiber-to-fiber): kept measured (printed total of own measurement, p.7).
- Not entered: EE S21 roll-off < 1.7 / 2.4 / 3.5 dB at 67 GHz and S11 < -25 dB (electrical, gap R3); simulated VpiL
  2.10 V cm and alpha0 0.19 (design only); CLTW dimensions r, c, s, t, h, hw, hl (gap R4). No fab statement
  (passive "were fabricated").

### li2026aa (TFLN MZM, O band to 2 um, one physical device, rows a-h)
- Components (all 8): fab `org_huazhong_university_of_science_and_technology` (p.9 contributions: A.P. and C.S.
  fabricated the modulator; both HUST, A.P. also Wuhan ANPI; Q3); facility
  `org_center_of_optoelectronic_micro_and_nano_fabrication_and_characterizing_facility` (p.9 acknowledgements,
  support in device fabrication).
- Pending resolved: max_baud_gbd 170/170/170/180/180/170/140 (a-f, h) entered as OOK maximum data-rate rows (p.2 list;
  2000 nm 140 Gb/s read off Fig. 4(d), extracted_from_figure); also OOK 150 Gb/s at 1970 nm (g).
- Added: OOK rows on all 8 rows; 2-um PAM-4 symbol rate 85 GBd (p.7 Table 2); simulated about 80 GHz bandwidth at
  2000 nm (h, p.3 / p.5); cladding 2 um on all rows (p.3, p.8).
- Changed: wavelength stated (1310 ... 2000 nm, p.4-6) on all performance rows; PAM-4 conditions (HD-FEC 3.8e-3,
  VNLE + MLSE); IL excludes SSC; ER heater sweep; geometry measured -> design_target (film 300 nm NanoLN, etch 180, slab
  120, sidewall 60 deg schematic, electrode 1 um).
- Not entered: 500 m SMF transmission (negligible penalty, no number); ground width 150 um and load 38 ohm (gap R4);
  Supplementary Notes (TO phase shifter, loss analysis) not cached.

### lu2020 (silicon-polymer hybrid MZM, Nat. Commun. + supplement + author correction)
- Component: fab `org_kyushu_university;org_nissan_chemical` (p.9 contributions: S.Y. (Kyushu) and T.K. (Nissan
  Chemical) fabricated the devices; D395; Q7).
- Pending resolved: IL fiber-to-fiber about 10 dB (p.6 Supp. Note 5, measured); on-chip loss 2.6 dB (p.7 Supp. Note 5,
  loss budget, author_estimate, scope per_component excluding facets and Y-junctions); propagation loss 2.2 dB/cm
  (0.22 dB/mm printed p.1 / p.3, derived unit conversion, stated value rests on the Note 5 budget); r_eff 223 pm/V (p.5
  Supp. Table 1, author_estimate from the two-layer model).
- Added: 6-dB bandwidth > 70 GHz (author_estimate, "presumed", D435); 2.0 Vpp OOK drive; data rows OOK 110 (KP4) and
  120 (eye, Q 5.4), PAM4 112 Gb/s, Nyquist PAM4 184 Gb/s (KP4), 100 GBd symbol rate; 200 Gb/s PAM4 and 110 Gb/s OOK at
  110 C ambient (p.4, Fig. 4); energy 151 and 200 fJ/bit (p.7 Methods); loss-efficiency product 3.6 V dB
  (author_estimate; 1.44 V cm x 2.2 dB/cm gives about 3.2, not reconciled by the paper); Si core 40 nm, top cladding
  3 um.
- Changed: VpiL 1.55 um stated; conditions on drive, 120 GBd, 200 Gb/s and 42 fJ/bit rows.
- Not entered: in-device n^3 r33 1021 pm/V (gap R5), BVR 38 GHz/V (ratio), Q factors over temperature, confinement 73.8 %
  (gap R6), arm spacing 200 um.

### murai2025 (micro-transfer-printed TFLN MZM)
- Deleted (6): etch depth 400 nm, slab 200 nm and rib width 2400 nm on both rows: read off the axes of the simulated
  field plot p.7 Fig. 5(c), which labels no dimension; no value in the text (Contract v5; Q2).
- Changed: IL 0.97 dB (-a) and 0.48 dB (-b) derived -> author_estimate (0.97 is stated as 0.77 dB propagation plus
  simulated MMI excess, p.6; 0.48 Table 1 only); 1550 nm TE stated for Vpi, VpiL, bandwidth, propagation loss
  (p.5-6); conditions on drive and 50 Gbps eye.
- Not entered: EO roll-off at 50 GHz (no number in text); no fab statement (AIST + Furukawa FITEL authors; thanks to
  Furukawa staff for technical support are not a fab / facility).

### powell2024a (TFLT MZM, arXiv v1)
- Component: fab `org_harvard_university` (p.1 "We design, fabricate", all authors Harvard), facility
  `org_center_for_nanoscale_systems` (p.3 acknowledgements), same as the merged side rows.
- Pending resolved: slab 200 nm, rib width 1 um, electrode gap 5 um, bottom SiO2 2 um (labelled dimensions of the
  p.2 Fig. 1(b) schematic, extracted_from_figure); sidewall 60 deg (p.2 Fig. 1 caption, SEM cross-section, measured).
- Added: second-port ER 15.9 dB; 5 GBd NRZ BER below SD-FEC over 0-70 C; cladding 0.8 um.
- Changed: IL excludes the 7.9 dB GCs; ER condition (OUT port).
- Not entered: DC drift < 1 dB / 0.2 dB over 46 h vs 5 dB TFLN (gap R7); 30 GBd as a data rate (arithmetic).

### rahman2025 (hybrid TFLN / LIGENTEC SiN MZMs, arXiv v2)
- Components (3): fab `org_ligentec` (p.3 Sec. III: both SiN layers fabricated using LIGENTEC's technology; bonding,
  LN etch, electrodes passive with no org; Q4).
- Added: on-chip IL four-chip mean and std per design from the main text (3.1 / 1.4, 6.6 / 2.7, 4.0 / 0.8 dB, p.4;
  supplement p.11 prints 2.95 / 1.43, 6.43 / 2.75, 3.77 / 0.83 in notes; Q5), scope on_chip_excess vs the SiN1 straight
  waveguide; representative Design 3 IL 3.80 dB at 1549.89 nm (p.11 Supp. S2); VpiL std rows and simulated VpiL
  (2.75 / 3.33 / 3.96 V cm, p.7); representative D3 VpiL 3.8 V cm; SiN2 core 350 nm.
- Changed: VpiL rows statistic mean, n 4; film 300 nm, SiN2 width, G -> design_target; SiN2 width condition (strip, not
  rib); electrode thickness measured -> extracted_from_figure (Fig. 2(e) schematic label).
- Not entered: about 30 dB on-off contrast of the passive wavelength scan (D1012 tobing2026 ruling); edge coupler about
  1 dB/facet (earlier unpublished LIGENTEC data, rule 3); confinement 53 % (gap R6).

### shen2021 (2-um Si microring modulator, arXiv v1)
- Component: fab `org_amf` (p.2 "fabricated in AMF, Singapore").
- Added: 40 Gb/s OOK (BER < 3.8e-3 above 0 dBm) and 30 Gb/s OOK eye; Al strip gap 10 um.
- Changed: 1960 nm stated on efficiency, bandwidth, IL, ER, drive, data rows; bias -2 V; tuning efficiency 52.5 pm/V
  derived -> measured (printed in pm/V, p.3).
- Not entered: heater efficiency 6 nm/V (thermal, no parameter, gap R8); doping levels.

### shen2025 (slow-light TFLN MZM, LPR + docx supplement)
- Components (7): facility `org_center_for_advanced_electronic_materials_and_devices` (p.8 acknowledgements, support
  in device fabrication); fab empty (passive fabrication sentences, D80b).
- Pending resolved: ER 23 / 23.8 / 23.2 / 22 dB (b-e) and VpiL 2.17 V cm (e) from the supplement text Section 8;
  IL 12.4 dB (a) and 13.0 dB (d) read off Fig. S9 (docx image, checked, extracted_from_figure, scope unspecified);
  Z0 about 50 ohm (design, simulated, Section 6).
- Added (sys): on-chip loss range 5.8-16.9 dB and mean 9.3 dB over 1544.9-1547.1 nm (Section 7); minimum ER 12.7 dB at
  1546 nm (Section 12); eye ER 3.3 / 2.1 / 1.5 dB at 120 / 150 / 180 Gbps NRZ (p.6); data rows NRZ 120 / 150 / 180, PAM4
  200 / 220 / 240, PAM6 257, PAM8 270 Gbps; SiN core 300 nm on all 7 rows.
- Changed: wavelengths stated on Vpi / VpiL / bandwidth / ER rows; 10 kHz sweep conditions; drive and 300 Gbps rows.
- Not entered: 100 Gbps NRZ wavelength-range scan (endpoints only from the figure); electrode p, h, t, r, s (gap R4);
  simulated alpha0 0.54 / 0.22 / 0.31 dB/cm/GHz^0.5 (gap R3).

### zhang2026c (BaTiO3 MZM microwave study, pssRRL)
- No converted rows; nothing entered. The paper's own measurement is the electrical S21 of three electrode lengths
  (0.7 / 1.0 / 1.5 mm, -2.0 / -2.5 dB at 40 GHz, Fig. 6); the light-wave bandwidths (53 GHz, > 50 GHz) are
  simulations. No Vpi, EO bandwidth, ER or data result (eo-gapfill rule for papers without a device modulation result).

## Registry gaps (value, locator, proposed parameter)

- R1 `er_efficiency_db_per_v` (static ER slope of an EAM, dB/V): aihara2026 3.8 dB/V, p.1-2.
- R2 `shoreline_density_tbps_per_mm`: aihara2026 3.2 Tbps/mm, p.1-2.
- R3 `rf_loss_coeff_db_per_cm_sqrt_ghz` (alpha0 of alpha = alpha0 sqrt(f)) and `ee_s21_rolloff_db` / `s11_db`:
  chen2022 0.36 measured fit (p.7), EE roll-off < 1.7 / 2.4 / 3.5 dB at 67 GHz, S11 < -25 dB (p.7); shen2025
  0.54 / 0.22 / 0.31 simulated (Supp. Section 6).
- R4 electrode layout dimensions (`ground_width_um`, `termination_ohm`, T-rail `trail_period_um` and segment sizes):
  li2026aa WG 150 um, ZL 38 ohm (p.3); chen2022 (r, c, s, t, h, hw, hl) = (47, 3, 2, 5, 15, 9, 39) um (p.5); shen2025
  p 50, h = t 4, r 45, s 2 um (p.4 Fig. 1 caption).
- R5 `eo_fom_n3r_pm_per_v` (in-device n^3 r): lu2020 1021 pm/V, p.1 / p.3.
- R6 `confinement_factor_pct` extended to modulator (simulated EO-layer confinement): lu2020 73.8 % (p.3), shen2025
  61.5 % (p.4), rahman2025 about 53 % (p.2).
- R7 `bias_drift_db` (output change at quadrature over a stated time): powell2024a < 1 dB (first 2 h), 0.2 dB (last
  44 h) at 12.1 dBm on chip; TFLN reference 5 dB (p.2).
- R8 thermal tuner efficiency in nm/V (shen2021 6 nm/V at 6 V, p.3); `tuning_efficiency_pm_per_v` is non-thermal only.

## Missing orgs

None: every fab / facility org named by these papers is in the registry.

## Coordinator questions (with recommendation)

1. shen2025 supplement is a docx extraction with no page markers; locators written `p.1 Supp. Section N` (p.1 = the
   whole document). Recommend accepting this form for page-less supplements (or add a `Supp.`-only locator form).
2. murai2025: 6 geometry rows deleted (axis readings of a simulated field plot, no labelled dimension). Recommend
   keep the deletions (Contract v5).
3. li2026aa fab HUST from the named fabricators (A.P. HUST + Wuhan ANPI, C.S. HUST). The merged side rows
   (`cmp_li2026aa_ssc`, `cmp_li2026aa_adiabatic_splitter`) carry the facility only. Recommend HUST on the modulator rows
   and the same fab on the two side rows in a later fix batch (they are outside eo_mod).
4. rahman2025 fab `org_ligentec` on the modulators: the SiN layers are LIGENTEC-made, the LN bonding / etch /
   electrodes have no named org ("made in a foundry process", p.8). Recommend keep, and consider the benchmark
   `exclude_values` note if hybrid post-processing should not count as a LIGENTEC foundry value.
5. rahman2025 IL: main text (p.4) and supplement (p.11) print different four-chip statistics; main-text values entered
   with the supplement values in notes. Recommend keep.
6. chen2022 IL 0.2 dB (normalized to a two-GC reference, printed inset labels) set to measured on all three rows; scope
   left `device_total` with GCs in excludes as converted (D1007). Recommend keep; `de_embedded` would also fit if the
   coordinator wants that scope for reference-normalized on-chip IL generally.
7. lu2020 fab is two orgs (Kyushu University and Nissan Chemical) because the contribution sentence names one author of
   each. Recommend keep (D395).
8. Pending `max_baud_gbd` values that are OOK line rates (chen2022 100, li2026aa 140-180) were entered as OOK
   `data_rate_gbps` rows, not as symbol rates (arithmetic not printed; bao2026b precedent). Recommend keep.
9. murai2025-b `symbol_rate_gbd` 50 (derived from 50 Gbps NRZ) and shen2021 `symbol_rate_gbd` 45 (derived) were left
   as converted although they are the same arithmetic; recommend deleting both for consistency with Q8, or keeping all.
