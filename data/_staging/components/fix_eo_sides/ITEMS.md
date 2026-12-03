# fix_eo_sides: coordinator items for EO-paper side components already in data/components

Collected from the EO re-ingestion batch reports and audits (DevLog-021 D1015-D1026). The modulator rows of these
papers are fixed in the eo_mod batch; these side components (couplers, rings, tapers, waveguides) were merged earlier and
are patched here as a fix batch (copy rows in, patch, audit, `merge_component_staging.py fix_eo_sides --replace`).
Each item is verified at the paper before it is applied; Contract v7 and D448 (a shared facility named as where the
device was made is fab and facility) apply.

| # | paper | components | change | source of the item |
|---|---|---|---|---|
| 1 | shamsansari2021 | dfb_flipchip, dfb_tfln_butt, output_facet | fab + org_harvard_university (facility CNS stays) | eo_gf_04 Q1 |
| 2 | wang2018 | facet_coupling | fab + org_harvard_university | eo_gf_04 Q1 |
| 3 | didier2026 | tops, wg_lnos_1p5um | fab org_eth_zurich (author contributions name the fabricating author) | eo_gf_11 Q2 |
| 4 | li2026aa | ssc, adiabatic_splitter | fab HUST (named fabricators) | eo_gf_14 Q3 |
| 5 | lotkov2024 | facet_sm15, photonic_plasmonic_junction, sin_wg_tm | fab org_fmn_laboratory (facility stays) | eo_gf_10 audit |
| 6 | churaev2023 | all 7 side rows | fab + org_center_of_micronanotechnology (SiN substrates made at CMi, p.8) | eo_gf_10 audit |
| 7 | taghavi2024 | strip_to_fls_converter | fab org_university_of_british_columbia ('built', author contributions) | eo_gf_18 Q2 |
| 8 | li2025b | gc_focusing, racetrack, y_splitter | fab University of Bristol ('we fabricate', all authors) | eo_gf_19 Q1 |
| 9 | xie2024 | adddrop_ring | fab: City University of Hong Kong vs NFF; follow the eo_gf_19 audit answer | eo_gf_19 Q2 |
| 10 | hu2026a | dfb_butt, mmi_1x2, mmi_tree_1x8, ssc_sion | process_name PLACE (as on the channel rows) | eo_gf_19 Q8 |
| 11 | berman2026 | 6 side rows | fab Northwestern University (+ NUFAB per D448 if named as where it was made) | eo_gf_16 |
| 12 | xu2020 | gc_asi_ln, tops_bias, wg_ln_single_mode | fab Sun Yat-sen University | eo_gf_16 |
| 13 | khalil2026 | racetrack (metric m1) | dropped (D1030): q_intrinsic basis measured -> author_estimate (D403) not applied | eo_gf_20 Q4 |
| 14 | celik2022 | dc_5050, gc_780, ring_r120um | fab Stanford University ('We fabricate the device', p.4) | eo_gf_15 audit |
| 15 | he2019 | vac_si_ln | fab Sun Yat-sen University; South China Normal University (as the modulator rows) | eo_gf_22 Q1 |
| 16 | wang2024b | 8 side rows | fab + CMi, IPHYS cleanroom (D448, as the modulator rows) | eo_gf_24 Q1 |
| 17 | zhu2022 | lensed_fiber_facet | fab + org_center_for_nanoscale_systems (D448) | eo_gf_24 Q1 |
| 18 | eltes2020 | 4 waveguide rows | fab org_ibm_research_zurich | eo_gf_21 Q1 |
| 19 | wang2022 | gc_soi | fab org_chongqing_united_microelectronics_center (Si circuits patterned through CUMEC, Supp. p.4); si_taper_tfln: check | eo_gf_23 Q1 |
| 20 | kohli2025 | gc_cband, vdc_sin_bto_cband | fab org_ligentec (they contain the LIGENTEC SiN); bto_waveguide_cband and both ppc rows stay empty (authors' back-end process across three orgs) | D1015, eo_gf_08 audit Q2 |
| 22 | akazawa2026 | mzi_mesh_4x4 | fab org_the_university_of_tokyo (same p.8 sentence as the modulator and taper rows) | eo_gf_11 audit Q2 |
| 23 | lee2026 | the two waveguide side rows | fab org_john_obrien_nanofabrication_laboratory (as the modulator rows) | eo_gf_09 audit Q4 |
| 24 | didier2026, others | notes of merged side rows | rewrite notes that carry decision ids in plain words | eo_gf_11 audit Q1 |
| 21 | tobing2026 | 4 side rows | process_name as on the modulator rows (PHI process) | D1017 |
| 25 | wang2024a | lensed_fiber_facet | fab + org_center_of_micronanotechnology;org_epfl_institute_of_physics_cleanroom (as the modulator rows) | eo_gf_12 audit Q4 |
| 26 | kawahara2025 | tin_heater | process_name 'AIST 300-mm Si-on-insulator process' (as the modulator rows) | eo_gf_12 audit Q4 |
| 27 | lu2020 | edge_lensed_fiber, y_junctions | fab Kyushu University; Nissan Chemical (same p.9 sentence as the modulator rows) | eo_gf_14 audit Q1 |

Org ids not listed above: look them up in data/registry/organizations.csv (never invent one; a missing org is a
question, not a new row).
