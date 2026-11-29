# fix_facility_sweep3: batch report (2026-11-29)

Third pass of the owner instruction 2026-11-29 ("add the missing orgs"; "find name of harvard cleanroom etc. and use
that"). Scope: (1) the 26 papers of the `fix_facility_sweep2` audit "Misses" section (named facility now registered), its
borderline list (konoike2020, moralesalvarado2026, cao2021, kumar2026, kumar2025 Hopkins) and the two fab items
(pruessner2016, gallacher2018); (2) a scan of every merged fabricated component row for org notes saying "not in the
registry", "not registered", "missing from the registry", "org round", "registry has no", "pending", "reported", "once
the org exists" and similar (185 candidate papers, 836 fabricated rows; parameter-gap sentences excluded). For each
candidate the printed name was matched (`orgmatch.load_matcher().match(name, 'lit')` plus a registry grep), the org row
was read, and the paper sentence was read in `references/<id>/text.md`. Nothing in `data/components`, the registry or
any DevLog was edited.

## Files

- `components.csv`, `component_metrics.csv`: current merged rows of the 512 changed components and all 3460 of their
  metric rows (repo CSV writer, LF line endings like `data/components/*.csv`; rows copied by id from the merged files).
- `patch.yaml`: 512 component ops (fields: `fab_org_ids` 318, `facility_org_ids` 171, `notes` 509; 44 ops are notes
  only; each op has a `why` with locator and rule). Metrics are unchanged. No org batch is needed: every id used exists in
  `data/registry/organizations.csv` now (checked by script). No existing fab / facility id is removed except on
  spencer2014 (part 3).
- Validation on a scratch copy of the repo (data/ + config/ + scripts/ + src/, cache/ror linked; session scratchpad
  `sweep3_check/`): `patch_component_staging.py` 998 changes (509 notes, 318 fab, 171 facility), re-run 0 changes;
  `merge_component_staging.py <copy> --replace --dry-run` (EO input root set): +512 components, +3460 metrics, errors 0
  (only the 2 pre-existing duplicate-value warnings on guo2024a / ni2025b).

## Rule applied

Skill rule 12; Contract v4 (D80b own-org statements, D80c program lines, D80d time-aware orgs, D82c owner is not a
facility, D83d / D398 MPW access provider = fab, D84a "our process", D84b staff thanks = borderline fab at that org,
never facility); Contract v7 (D448 stated place -> fab = host + facility; D839 the author list does not change it; D634
named fabricator elsewhere; D470). "Performed (in part) at", "use of", "support for fabrication", "facility support" ->
facility only. Staff thanks, training, funding lines, bare thanks (D802) and characterization-only use (imaging, AFM,
XRD, interferometry) -> no facility. Vendor of a purchased device under test -> fab; wafer / film / crystal supplier ->
note. Fab per component (D515); assemblies only when stated (D399); wire bonds D450. Explicit post-D448 rulings were
respected. Rulings queued as "org round: X -> fab / facility" were applied now that X exists (D398, D419, D428 / D662,
D439, D458, D545, D616, D635, D640, D666, D667, D682, D718, D721 and the audit ids in each row). One older ruling not
followed: lee2012 KNI (lit_56, 2026-10-30, pre-D448, "org round, then facility") is superseded by D611 (the same
funding-list wording on yang2018a). Notes: the stale sentence was rewritten on every touched row. The "not in the
registry" phrases left on these rows concern orgs that are still missing (listed below) or parameter gaps. Quotes are a
few words; no addresses or e-mail.

## Totals

136 papers changed (512 components). About 49 candidate papers are unchanged (org still missing, or no role); they are
listed per part. The work was split by org family; the sections below are per part.

## Coordinator questions (consolidated)

1. TIA SCR "device fabrication was supported by" (part 6 Q1): set as facility only (rule 12). D666 read the same footnote
   as a stated place for suzuki2018 (fab AIST already merged), while the post-D448 lit_103 audit kept suzuki2020 fab
   empty and lit_14 kept 4 matsumoto2018 rows empty. All three are kept as merged. A single ruling would align them: fab
   AIST on suzuki2020 (5 rows) and matsumoto2018 (4 rows), or not.
2. Borderline facilities, kept with a note: moralesalvarado2026 Multi-Foton "for the infrastructure availability" (D428
   / D662 asked for it); kumar2026 CFN FIB "used for fabrication"; konoike2020 TIA clause inside a grant sentence (p.3
   also states fabrication in AIST SCR); priyadarshini2024 CNNP (own-institute facility, stated place); kiani2023 CEDT
   (support with the sputtering tool of the gain coating); gu2020 / gu2021 NPU centre "assistances of device fabrication"
   (D640); rawat2023 MNCF "facility support"; org_albany_nanotech used as a facility (row type unknown, supply role
   foundry_service; D456 / D635).
3. Borderline fab (D84b staff-thanks reading), kept with a note: gallacher2018 and sun2022 (Glasgow; the lit_50 ruling
   on sun2022 predates D448 and said the thanks are not needed, so drop its 3 ops if that ruling stands); ahn2007 BAE
   (D721, 12 rows); akritidis2026 FBH; nejadriahi2024 JPL; shi2023 Optoweave; yen2020 OCP Asia + Molex; ren2025 Yunnan
   University.
4. spencer2014: fab org_lionix_international -> org_lionix (2014 "LioniX BV", D80d / D545; International was a stand-in
   for the then-missing entity).
5. Alias rows the matcher misses. No op depends on a new alias; each id was confirmed from the org row. "TIA SCR",
   "TIA-SCR", "TIA Super Cleanroom", "AIST SCR" -> org_tia_super_clean_room; "Albany Nanotech Complex" ->
   org_albany_nanotech; "Marvell Nanolab facility" -> org_marvell_nanofabrication_laboratory; "Minnesota
   Nanofabrication Center" -> org_university_of_minnesota_nanofabrication_center; "Analytical & Testing Center,
   Northwestern Polytechnical University" -> the NPU centre. Alias candidates whose target is unconfirmed: "ShiJia
   Photons" (chen2023 p.3), "IBM Microelectronics Research Laboratory" (liu2010a p.8), "imec Xplore lab" (wang2026g p.5).
6. Not changed, needs a ruling: cohen2024 RIT TAP facilities vs org_aim_photonics_test_assembly_and_packaging_facility;
   lu2016 vcsel_on_pic VERTILAS (lit_15, pre-D448, asked for it; D399 assembly rule); bundalo2022 mob_coupling Eblana
   "guidance"; kumar2026 fab BNL (D84a alternative); kumar2025 Cornell as host under a strict D448 reading;
   kasztelanic2018 University of Warsaw; paredes2021 CTP (D708 says facility, but the sentence is characterization only);
   xie2022 Maryland Nanocenter "engineering team ... for fabrication support" once registered (D519 vs D84b).

## Orgs still missing (consolidated; name as printed + locator)

Facilities: "Plateforme de Micro-Nano-Technologie/C2N" (liu2018 p.6, oser2019 p.8) and "C2N micro nanotechnologies
platforms" (cabo2024 p.7, korcek2023 p.11, lucia2026 Ack.); RENATECH (lucia2026, oser2019); Sandia MESA facility
(gehl2017 p.4, jones2013 p.4, wang2016 p.4); Boulder Microfabrication Facility (chiles2017 p.4, jung2021 p.8); CMSE
(du2018 p.14, zhang2019c p.19); Lincoln Laboratory Microelectronic Laboratory (ros2022 p.13); Maryland Nanocenter (xie2022
p.8); NNfC, CeNSE, IISc (rawat2023 p.10); USTC Center for Micro and Nanoscale Research and Fabrication (cheng2024 p.7);
Core Facility Platform of Electronics of ShanghaiTech University (chang2026a p.10, li2026 p.11); ShanghaiTech Quantum
Device Lab (sun2025 p.5); Service Center for Physical Sciences at Westlake University (sun2026a p.17); IBEC Innovation
Platform, Nano-Processing Facility, AIST (shoji2010 p.5); NYUAD Core Technology Platform Facility (paredes2021 p.9);
Collaborative Center for MiQro Innovation, C2MI (barazani2023 p.6); CNR-IMM Laboratory Bologna Tandetron (denicola2013 p.2);
University of Surrey Ion Beam Centre (liu2022 p.10 Supp. Note 2); SiEPICfab and 4D Labs SFU (chowdhury2024 p.3 / p.13);
Michigan Tech MFF and ACMAL (karki2019 p.7); Peter Brojde Laboratory (dana2024 p.15); Henry Royce Institute (zhang2025g
p.12). These would get no role even if registered: Tyndall fabrication facility (muthuganesan2023), Polifab
(morichetti2021), Kyoto University Nano Technology Hub (ashida2017 p.10), UNIL Cellular Imaging Facility (nikolai2025 p.7),
SFU Nanoimaging (wang2012), Centre for High-Throughput Phenogenomics UBC (wang2013 p.11), Minnesota Characterization
Facility (zhang2017 p.7).

Fab orgs: Europractice (desmet2020 p.6-7, ribeiro2016 p.3, velha2016 p.4 ref. 11); Freescale (mekis2010 p.2); NTT-ATN
(shinobu2010 p.1); SUSS Micro-Optics (gradkowski2023 p.4); InPhenix Inc. (starnault2024 p.3); PhotonX (white2024 p.15);
Varian Semiconductor (ji2026 p.8). Historical: General Electric Company, Syracuse (holonyak1962 p.1); Thomson-CSF
(papuchon1975 p.1); Western Electric Engineering Research Center (miller1978 p.3); Naval Electronics Laboratory Center
(martin1975 p.1); Rome Air Development Center (soref1986 p.1).

## Per part (paper, rows, sentence locator, rule; unchanged papers and why)

### Part 1: ePIXfab / ePIXnet (MPW access)

87 ops, 15 papers, all changed. ePIXfab = `org_epixfab` (matcher exact on "ePIXfab" / "epixfab"; row: MPW platform, foundry_service, no caveat). No facility field set in this part.

| paper | rows | fab set (appended) | sentence | rule / ruling |
|---|---|---|---|---|
| abdulla2011 | 1 (mems_racetrack_ring) | org_university_of_twente;org_epixfab | p.4 Sec. 3.1 "by the silicon photonics platform ePIXfab" | D398 / D83d; Twente kept (post-processing) |
| acoleyen2012 | 1 | org_imec;org_epixfab | p.7 Sec. 4 "at imec through ePIXfab" | D398; lit_171 audit D616 (second fab org once registered) |
| agazzi2010 | 3 (amp_13p5mm, inverse_taper: fab org_epixfab; butt_facet: note only) | org_epixfab | p.4 Sec. 2.2 "multi-user run of the epixfab CMOS line" | D440; lit_213 audit D674 (amp + transition only, not facet) |
| bogaerts2011 | 14 (all) | org_imec;org_epixfab | p.11 Ack. "ePIXfab MPW ... for the fabrication" | D398 |
| cabezon2012 | 1 (vgc_vgc) | org_epixfab | p.1 "standard SOI technology of ePIXfab", p.5 Ack. MPW services | D398 |
| clemmen2009 | 5 (all) | org_imec;org_epixfab | p.5 Sec. 3 "fabricated by the ePIXfab at IMEC" | D398 |
| dasmahapatra2014 | 4 (all) | org_epixfab | p.3 Sec. III-A "by the ePIXfab foundry"; p.9 Ack. | D398; IMEC / CEA printed only as ePIXfab founders, not set |
| pathak2012a | 5 (all) | org_epixfab | p.7 Ack. "fabricated through ePIXfab" | D398 |
| pitris2018 | 2 (all) | org_imec;org_epixfab | p.4 "imec-ePIXfab ... passives technology" | D398; D723 org-round item |
| romerogarcia2014 | 2 (all) | org_imec;org_epixfab | p.6 Sec. III-A "within the ePIXfab Network in the ... IMEC CMOS pilot line" | D398 |
| teng2009 | 2 (all) | org_cea_leti;org_epixfab | p.7 Ack. "by CEA-LETI through ePIXfab" | D83d / D398 |
| wang2013 | 31 (all) | org_imec;org_cmc_microsystems;org_epixfab | p.3 Sec. 2 "accessed through the ePIXfab foundry service"; p.11 Ack. | D398; Phenogenomics SEM line rewritten: characterization only, no facility (rule 12) |
| zhang2015a | 3 (all) | org_imec;org_cmc_microsystems;org_epixfab | p.4 Sec. II "accessed via ePIXfab" | D398; D729 org-round item |
| bogaerts2010 | 11 (all) | org_imec;org_epixfab | p.10 Ack. "ePIXfab for the support in design and fabrication" | D398; lit_154 audit listed ePIXfab as a fab org-round item (11 rows) |
| laere2007a | 2 (gold_focusing_gc_f125 / f250) | org_epixnet_nanostructuring_platform_for_photonic_integration | p.3 Sec. IV-A "fabricated through the ePIXnet Nanostructuring Platform" | D398 / D782; not ePIXfab. The 2 SOI focusing-GC rows (passive sentence, no org) unchanged |

#### Orgs still missing

- "Centre for High-Throughput Phenogenomics" (University of British Columbia), lit:wang2013 p.11 Acknowledgments: not in the registry, but SEM imaging only, so no org is needed; the note now says so.

#### Questions / borderline

- bogaerts2010: "support in design and fabrication" from an MPW service read as a fab role (lit_154 audit precedent), not as a bare thanks.
- dasmahapatra2014: the heaters / polyimide (post-processing site not stated) sit on the same rows; ePIXfab set on all 4 rows as the photonic-circuit fab (D440 pattern).

### Part 2: OpSIS, BAE and other foundries / MPW services

44 ops (41 fab changes, 3 note-only). OPSIS = `org_optoelectronic_systems_integration_in_silicon`.

| Paper | Rows | Change | Sentence / locator | Rule / ruling |
|---|---|---|---|---|
| aflatouni2015 | 3 (opa_grating_pixels, pin_phase_shifter, si_wg_500x220) | fab org_astar_ime;OPSIS | p.11 Ack. "OpSIS foundry for the fabrication of the chips" | D398 / D439 |
| harris2017 | 4 (doped_si_tops, inverse_taper_glass_pic, pnp_mesh_26x26, rbs_mzi_unit) | fab org_elenion;OPSIS | p.7 Methods "fabricated the PNP ... in the ... foundry" | D398 / D458; note asked "add next to org_elenion once registered" |
| ma2013 | 4 (crossing_1310 / 1550, opc_test x2) | fab org_astar_ime;OPSIS | p.5 Sec. 2.3 "through an OpSIS multi-project-wafer run" | D398 |
| zhang2014b | 1 (floating_ge_pd) | fab org_astar_ime;OPSIS | p.5 "MPW run offered by the OpSIS foundry" | D398 / D458, lit_247 audit (D721) |
| shi2013 | 2 (cdc_uniform, cdc_phase_shifted) | fab org_bae_systems;OPSIS (was empty) | p.10 Sec. 6 "fabricated by BAE Systems via the OpSIS foundry service"; p.18 Ack. | rule 12 + D398; D543 |
| guan2014b | 5 (all) | fab org_university_of_california_davis;org_bae_systems | p.4 Sec. IV "fabricated in BAE Systems CMOS foundry" | lit_210 audit Q1 / D667 (all 5 rows) |
| ahn2007 | 12 (10 PD + sin_wg, sion_wg) | fab org_bae_systems (borderline, was empty) | p.6 Ack. BAE Systems staff "for support of the CMP process" | D84b; lit_247 audit Q4 / D721 (all 12 rows) |
| lindenmann2012 | 3 | pwb_soi_soi, pwb_prototypes_2_4: fab KIT;org_epixfab; soi_gc: fab org_epixfab (was empty) | p.11 Ack. "waveguides were fabricated by ... ePIXfab" | rule 12 / D398; lit_52 audit Q1 |
| yen2020 | 2 (ft_mzi, regular_mzi) | fab org_ocp_asia;org_molex (was empty), borderline note | p.8 Ack. "chip fabrication support provided by OCP Asia, MOLEX" | D398; lit_232 audit Q6; org batch_16 audit Q8 (two orgs) |
| sato2008 | 2 | note only (fab org_ntt unchanged) | alias "NTT Photonics Laboratories" -> org_ntt now registered | stale sentence |
| gradkowski2023 | 1 (eb_mtp_link) | note only: Molex registered (org_molex), not fab | p.4 connector "given by the part manufacturer"; row is the link | lit_28 audit Q1 |
| bundalo2022 | 2 | mob_coupling: fab + org_cordon_electronics; mob_laser: fab org_eblana_photonics (was empty) | p.5 Sec. III-C "assembled at Cordon Electronics in Italy", "with lasers ... from Eblana Photonics" | D399 assembly; rule 12 vendor; lit_177 audit org table |
| marinins2022 | 3 (dfb_bare, dfb_flipchip, dfb_flipchip_early_set) | fab org_sivers_photonics (was empty) | p.3 Sec. II-B "manufactured by Sivers Photonics" | rule 12; D518 |

Unchanged:
- desmet2020, ribeiro2016, velha2016: Europractice still not registered (matcher and grep: no row, no alias).
- mekis2010: Freescale still not registered.
- shinobu2010 (ntt row): "NTT-ATN" not registered; not mapped to org_ntt_advanced_technology (NTT-AT, other printed name; lit_278 audit: never org_ntt).
- gradkowski2023 pic_microlens: SUSS Micro-Optics not registered (org_suss_microtec is a different name; not mapped).
- kramnik2024: Ayar Labs now registered (org_ayar_labs) but only "sponsored" the MPW run (p.7): no fab role; note does not claim it is missing.
- snyder2013: Tyndall registered all along; no first-person assembly statement (p.5 Ack. names only imec for fabrication): unchanged.

#### Orgs still missing
- Europractice: desmet2020 p.6-7 ("via the Europractice MPW fabrication service"), ribeiro2016 p.3 Sec. 3, velha2016 p.4 ref. 11.
- Freescale Semiconductor: mekis2010 p.2 Sec. III A.
- NTT-ATN ("foundry service NTT-ATN"): shinobu2010 p.1.
- SUSS Micro-Optics / SUSS MicroOptics: gradkowski2023 p.4, ref. [16].

#### Questions / borderline
1. bundalo2022 mob_coupling: Eblana gave "lasers and guidance" for the MOB assembly (p.5). Set only on mob_laser; lit_177 audit left the mob_coupling question to the coordinator.
2. yen2020: two orgs from "OCP Asia, MOLEX"; whether this is one entity is not stated (batch_16 Q8: keep both). Borderline per lit_232 Q6.
3. org_molex was created from yen2020's "MOLEX"; gradkowski2023's Molex (VersaBeam vendor) is taken as the same brand-level org (note only, no field).
4. sato2008: alias maps the 2008 "NTT Corporation" lab to org_ntt (NTT, Inc.) although org_nippon_telegraph_and_telephone (renamed, 0 component rows) exists. Registry-wide convention (96 rows on org_ntt); not changed here.

### Part 3: LioniX BV, VTT, AEPONYX and vendor fab

69 ops (all `fab_org_ids` and / or `notes`; no facility set).

| paper | rows | field set | sentence (locator) | rule |
|---|---|---|---|---|
| a2011 | 2 (awg, facet) | fab org_lionix | "fabricated by LioniX BV" (p.7 Ack.) | rule 12; D80d time-correct, D545 re-point list |
| spencer2012 | 2 (45 nm: dc_r9p8mm, ring_r9p8mm) | fab org_lionix | "fabricated at LioniX BV" (p.2 Ack.) | D448 stated place; D754 owner list; Aurrion rows untouched |
| tien2011 | 7 (all) | fab org_lionix | "LioniX BV for fabrication" (p.6 Ack.) | named fabricator; D754 owner list |
| zhuang2016 | 2 | fab org_lionix | "TriPleX, proprietary to LioniX B.V." (p.12 App.) + chip provided by (p.13) | D545 ruling; SATRAX stays note (D80b) |
| spencer2014 | 4 | fab org_lionix_international -> org_lionix | "partially fabricated at LioniX BV" (p.4 Ack., 2014) | D80d: LioniX International was a stand-in for then-missing LioniX BV; replaced, note explains |
| cherchi2013 | 7 | fab VTT | "our standard double-masking multi-step process" (p.8), all authors VTT | D84a; D434 |
| marin2023 | 3 | fab VTT | "MPW run at VTT" (p.3 Sec. III) | rule 12 MPW / D448; D626 |
| shahwar2025 | 3 | fab VTT | "MPW run at VTT" (p.7 Sec. 6); p.11 expert thanks = staff, no facility | rule 12; D626 |
| wang2023e | 4 | fab VTT | "MPW run of the VTT 3-um SOI" (p.4 Sec. III) | rule 12; D444 |
| han2020 | 3 | fab AEPONYX | "for fabricating the devices" (p.4 Ack.) | rule 12; D720 |
| sabri2024 | 3 | fab AEPONYX | "support and fabrication of the prototype" (p.8 Ack.) | rule 12 |
| sharma2022 | 2 | fab AEPONYX | "device fabrication" (p.19 Ack.); "test facilities" = company lab, no facility | rule 12, D404; D440 |
| barazani2023 | 1 | fab AEPONYX | "for the fabrication of the devices" (p.13 Ack.) | rule 12; D440; C2MI still missing |
| hakobyan2025 | 1 | note only | passive "were processed" (p.5) | D80b; gf_06 audit |
| akritidis2026 | 2 (asi_to_iiiv_taper, gaas_on_sin_fp_laser) | fab + org_ferdinand_braun_institut (after org_imec) | "colleagues ... at FBH for growth and processing of the III-V gain chips" (p.13) | borderline D84b (staff thanks, FBH co-author); D455 / lit_80 audit |
| coratozanarella2026 | 1 (sil_laser) | fab + org_toptica_eagleyard_photonics | "M.L. packaged the PIC-based laser" (p.9 contributions; M.L. at TOPTICA EAGLEYARD, p.1) | D399; D538 |
| dmitriev2022 | 2 | fp_laser_diode fab org_seminex; dfb_laser_diode note only | "FP diodes manufactured by Seminex Corp." (p.11) | rule 12; D636 (FP row only, DFB vendor ambiguous) |
| fan2020 | 1 (covega_gain_chip) | fab org_covega | "(COVEGA, SAF 1126)" (p.6) | rule 12; D582 |
| lu2016 | 2 | vcsel_bare fab org_vertilas; vcsel_on_pic note only | "VCSEL ... from VERTILAS GmbH" (p.4) | rule 12; assembly maker not stated (D399) |
| noe2016 | 1 | fab org_eospace | "commercial polarization transformer (EOSPACE)" (p.1) | rule 12; D663 |
| scarcella2017 | 2 | ulens_pair fab org_axetris; pluggable_connector note only | "uLens array from Axetris" (p.2) | rule 12; D650 (connector stays empty, D450) |
| xiao2008 | 2 | fab org_optocomb | "OptoComb WTEC-01" (p.2 Sec. 2) | rule 12; D802 |
| yang2021 | 3 | commercial_dfb_die fab org_applied_optoelectronics; 2 butt rows note only (BUPT kept) | "DFB laser die (APPLIED OPTOELECTRONICS)" (p.8) | rule 12; D560; D399 |
| sundaram2025 | 5 | ppktp_wdm / input_pigtail / output_facet fab org_advr; 2 pic-interface rows note only | "PPKTP waveguides ... at AdvR Inc" (p.3) | D448 stated place; lit_66 audit list |
| liu2019c | 1 (plc_awg_4ch) | fab org_shijia_photons_technology | "AWG chip (Shijia Photons Technology)" (p.4) | rule 12; D723 |
| su2023 | 1 (dfb_chip) | fab org_shijia_photons_technology | "commercially available product (Shijia Photons ...)" (p.2) | rule 12; D656 |
| wang2025d | 1 | fab org_shijia | "SiO2 PLC platform (Shijia Ltd., CN)" (p.2 Sec. III) | D746 |
| zeng2023 | 1 | fab org_shijia | "PLC foundry, SHIJIA, China" (p.6 Sec. 3) | rule 12; D561 |

Unchanged rows: other fan2020 rows (no stale sentence; LioniX International only an affiliation), liu2019c
dfb_ld_cwdm4 ("Mitsubishi", D723, out of scope), akritidis2026 other 7 rows, sundaram2025 AIM-only rows.

AEPONYX D439: "note only here" is pita2023 (lit_72; AEPONYX test access = company lab), not in this part.

#### Orgs still missing

- Collaborative Center for MiQro Innovation (C2MI): barazani2023 p.6 Sec. III ("foundry services and installations of
  the ... (C2MI)"); facility candidate (D440).

#### Questions / borderline

1. akritidis2026 FBH fab rests on thanks to FBH colleagues for growth and processing (D84b borderline), applied per the
   lit_80 audit ruling.
2. lu2016 vcsel_on_pic: lit_15 audit (2026-10-29) asked for VERTILAS on this assembled row too; left empty under the
   later per-part assembly rule (D399; dmitriev2022 / su2023 assembled rows). Add org_vertilas if the old ruling holds.
3. sundaram2025 ppktp_input_pigtail: who attached the fiber pigtail is not stated; AdvR set per the lit_66 audit list.

### Part 4: US facilities (WNF, MAF, YINQE, NCNC, INC, CFN, CINT)

54 ops, facility_org_ids + notes only (no fab change). All sentences read in references/<id>/text.md.

| Paper | Rows | Set | Locator / quote | Rule |
|---|---|---|---|---|
| chen2023c | 9 (all) | facility + WNF, MAF (after SNSF) | p.18 "Part of this work was conducted at" WNF/ MAF (lit joint_printed alias -> both) | rule 12; fab UW kept (contributions, D395) |
| chen2024a | 8 (all) | facility + WNF, MAF (after SNSF) | p.9, same sentence | rule 12; fab Intel;UW kept |
| logan2018 | 4 (all) | facility WNF | p.10 "Part of this work was conducted at" WNF | rule 12; fab empty kept (passive, D80b) |
| lu2015 | 2 (all) | facility WNF | p.10 "fabricated by" a named person "at the University of Washington WNF" (alias) | D448 stated place; fab UW kept (naghdi2016 / wang2016a) |
| lu2015a | 10 (all) | facility WNF | p.12, same sentence | as lu2015 |
| burla2015 | 1 | facility org_microfabrication_facility_of_the_university_of_washington | p.3 Sec. II-D "realized via electron beam lithography at" the facility | D448; fab UW kept; org registered from this paper as printed (time-correct), not the shi2013a "Microfabrication/Nanotechnology User Facility" org |
| poot2014 | 3 (all) | facility YINQE | p.4 "Facilities used were supported by" YINQE | rule 12 (guo2016 / lu2019); MRSEC grant out; fab empty kept |
| shang2015 | 10 (all) | facility + org_north_california_nanotechnology_center (after Marvell) | p.9 "Devices were fabricated in" Marvell Nanolab ... and NCNC | D448; fab UC Davis kept (own org + NCNC host); no UC Berkeley fab per D653 (lit_200 audit Q4, post-D448 ruling, respected) |
| kumar2025 | 2 (all) | facility + org_integrated_nanosystems_center (after CNF) | p.10 "The device fabrication was performed at" CNF and INC | D448; fab Rochester kept (INC host); Hopkins Center = interferometry only, no facility (stated in note) |
| shiue2015 | 1 of 2 (hbn_slg_pd) | facility CFN | p.9-10 "Device fabrication was partly carried out at" CFN | rule 12; per component (D515): sin_mode_converter_link unchanged (its note already excludes CFN, no stale phrase) |
| kumar2026 | 2 (all) | facility CFN | p.9 "access to the ... FIB system used for fabrication and SEM ... at" CFN; FIB milling is the only fab step (p.2-3) | rule 12 facility use for fabrication (borderline); fab empty (see questions) |
| xie2024a | 2 (all) | facility CINT | p.7 "This work was performed, in part, at" CINT | rule 12; fab empty kept |

#### Orgs still missing

None for these papers. (Registry gap seen, not blocking: alias "Marvell Nanolab facility" -> org_marvell_nanofabrication_laboratory, D653 candidate, still unmapped by the matcher.)

#### Questions / borderline

1. kumar2026 fab: both authors at Brookhaven National Laboratory (org_brookhaven_national_laboratory; Will also Columbia); "we demonstrate single-step micro-machining" (p.1) and "we fabricated ... micro-spherical elements" (p.4, deleted rows) only; left empty (D80b). Alternative: fab BNL (D84a own-org reading, and the CFN is a BNL facility).
2. kumar2025 fab under strict D448: the place sentence also names CNF, whose host org_cornell_university is not fab. Kept as is (existing value; all Rochester + CNF rows in the data, e.g. li2019 / nauriyal2023 / ling2024, carry fab Rochester only). Coordinator call if the host reading should add Cornell.

### Part 5: US facilities (MIT MRL, Albany NanoTech) and funding-line notes

22 ops across 6 papers.

| paper | rows | fields | sentence / locator | rule |
|---|---|---|---|---|
| ros2022 | 7 (all) | facility += org_materials_research_laboratory_at_mit (after MTL) | p.13 Ack. "fabrication facility support by" MTL, "the Materials Research Laboratory" (MIT, affiliation 7), Lincoln Lab Microelectronic Laboratory | rule 12; lit_22 audit missing-org ruling applied. Note rewritten; Lincoln Lab facility still missing |
| hossain2026 | 3 (all) | facility = org_albany_nanotech | p.1 abstract + p.3 Sec. IV "at Albany Nanotech Complex" (AIM Photonics' 300 mm process) | D448 stated place, AIM named fabricator so fab unchanged (D634); lit_84 audit Q7 / D456 ruling applied. awg note rewritten; facility sentence added to gc / waveguide notes |
| piggott2020 | 4 (all) | facility = org_albany_nanotech | p.4 Fig. 1 caption "at the Albany NanoTech fabrication facility" | D448 / D634; D635 ruling applied. Note rewritten |
| lee2012 | 6 (all) | none (note only) | p.5 Ack. "support from" DARPA programmes "and also the Kavli Nanoscience Institute at Caltech" | support / funding list, no use or fabrication statement: D83e, D611 (yang2018a identical wording, KNI removed), lit_299 audit "KNI out". lit_56 audit (2026-10-30, pre-D448) "org round, then facility" not applied: superseded by D611 |
| isti2025 | 1 | none (note only) | p.1 footnote "supported ... in part by the Staff at PSI and the" UDNF | funding / staff line (D80c, D84b); fix_facility_sweep2 audit kept. Stale "UDNF not in the registry" and "borderline facility" removed; UDNF id named |
| dong2025 | 1 (sin_spiral_4m) | none (note only) | p.8 Sandia boilerplate "and in part by the Center for Integrated Nanotechnologies" | D80c, lit_299 audit Q6. Stale "(reported)" replaced; sil_dbr_4m note already accurate, unchanged |
| chiles2017 | 0 | unchanged | p.4 Sec. II "prototyped at the Boulder Microfabrication Facility at NIST" | org still missing; note accurate |
| jung2021 | 0 | unchanged | p.8 Ack. "thank ... Jeff Chiles and the Boulder Microfabrication Facility" | org still missing; note accurate as to registry |
| du2018 | 0 | unchanged | p.14 Funding "used shared experimental facilities of CMSE, an NSF MRSEC" | CMSE still missing |
| zhang2019c | 0 | unchanged | p.19 Ack. "Shared experimental facilities of CMSE, an NSF MRSEC" | CMSE still missing |
| xie2022 | 0 | unchanged | p.8 Ack. "acknowledge the engineering team at the Maryland Nanocenter for fabrication support" | Maryland Nanocenter still missing |

#### Orgs still missing

- Boulder Microfabrication Facility (NIST, Boulder): chiles2017 p.4 Sec. II; jung2021 p.8 Ack. Parent org_national_institute_of_standards_and_technology.
- CMSE (Center for Materials Science and Engineering, MIT MRSEC, award DMR-1419807): du2018 p.14 Funding; zhang2019c p.19 Ack. Time-aware (D80d): predecessor of the Materials Research Laboratory at MIT, not mapped to org_materials_research_laboratory_at_mit. The papers print only "CMSE"; the expansion is not printed.
- Lincoln Laboratory Microelectronic Laboratory (printed singular "Microelectronic"): ros2022 p.13 Ack. Parent org_mit_lincoln_laboratory.
- Maryland Nanocenter (printed "Maryland Nanocenter"): xie2022 p.8 Ack. Parent org_university_of_maryland_college_park.
- Alias only: "Albany Nanotech Complex" (hossain2026 p.1, p.3) -> org_albany_nanotech (no alias row; the matcher misses it).

#### Questions / borderline

1. org_albany_nanotech as facility: the registry row has org_type unknown and supply_roles foundry_service (batch_15: "facility would conflict with the B1 fabrication row"). The component rulings (D456 Q7, D635) say facility, and AIM Photonics is the named fabricator (D634), so I set facility. Mapping "Albany Nanotech Complex" to "Albany NanoTech" relies on the D635 ruling that both name one facility; please add the alias row.
2. xie2022 once Maryland Nanocenter is registered: the sentence thanks "the engineering team at" the facility "for fabrication support". The lit_101 audit / D519 (after D448) recommended facility (a named shared facility's fabrication support). Brief rule D84b / D72 excludes staff and team thanks. Needs a coordinator call; my reading leans to facility, the facility's own team doing fabrication support (not the authors' org staff, so D84b's fab-at-own-org case does not apply).
3. jung2021 once Boulder Microfabrication Facility is registered: bare thanks ("thank ... Jeff Chiles and the Boulder Microfabrication Facility") is D802, so no facility. Its note "facility role reported" should then be rewritten. chiles2017 ("prototyped at") is a stated place: facility, with fab NIST kept (D448).

### Part 6: Asia facilities (TIA SCR, NPU centre, NNFC, CNNP) and org-round fab

78 ops, 16 papers changed, 8 unchanged.

| paper | rows | fields set | sentence (locator) | rule / ruling |
|---|---|---|---|---|
| suzuki2017 | 9 (all) | facility + org_tia_super_clean_room | p.9 Ack. "device fabrication was supported by" TIA Super Clean-Room | rule 12; fab AIST kept (D666) |
| suzuki2018 | 6 (all) | facility + TIA | p.1 footnote, same wording | rule 12; D666 org round |
| suzuki2020 | 5 (all) | facility + TIA; fab stays empty | p.1 footnote, same wording | rule 12; lit_103 audit (fab empty, D80b) |
| konoike2020 | 3 (all) | facility + TIA | p.1 "supported in part by the TIA Super Cleanroom (SCR)" + p.3 "fabrication was performed in AIST SCR" | rule 12, borderline (see Q2) |
| hatori2014 | 7 Si-side rows (not the 3 laser rows) | facility + TIA; qdld_butt row: QD Laser clause rewritten (org_qd_laser, no fab role) | p.7 Ack. "TIA-SCR Management Office, AIST, for ... device fabrication" | lit_98 audit Q1 / D518 |
| matsumoto2018 | 7 (all) | facility + TIA; fab unchanged | p.6 Ack. "device fabrication was supported by TIA SCR of AIST" | rule 12; lit_14 audit Q1 (see Q1) |
| gu2020 | 12 (all) | fab + org_northwestern_polytechnical_university, facility + org_analytical_and_testing_center_of_npu | p.5 Ack. "for the assistances of device fabrication" | D640 ruling (fab D84b borderline, facility D80c borderline) |
| gu2021 | 2 (all) | same as gu2020 | p.5 Ack., same sentence | D640 |
| shui2026 | 3 (all) | facility + Analytical & Testing Center of NPU (sentence added on the 2 rows that had none) | p.7 Ack. "for providing facilities in EBL, ICP, AFM and SEM" | rule 12; lit_78 audit |
| cheng2023b | 1 | facility + both centers (SML Consortia; NTU NEMS Research Center) | p.12 Ack. "semiconductor devices fabrication support" | rule 12 |
| kim2021 | 2 (all) | facility + org_national_nanofab_center; fab stays empty | p.4 Sec. III "using the fabrication facilities at the National Nanofab Center" | rule 12 (use of facility); lit_23 audit |
| gao2026 | 3 (all) | notes only | p.27 Advanced Micro-Nano Fabrication Center, HUST inside the "This work is supported by" grant sentence | funding line, D80c; lit_27 audit |
| rawat2023 | 6 (all) | facility + org_micro_and_nano_characterisation_facility | p.10 Ack. NNfC and MNCF "for the facility support" | rule 12; lit_265 audit; NNfC still missing |
| priyadarshini2024 | 8 (all) | facility + org_center_for_nems_and_nanophotonics; fab IIT Madras kept | p.21 "fabricated using in-house facilities at the" CNNP | D448 stated place; borderline (Q4) |
| he2025 | 2 (all) | fab + org_isce2 | p.8 contributions "designed and fabricated the device" (X.Y.Z. at ISCE2, A*STAR, p.1) | D439 org-round ruling |
| fan2021 | 2 (all) | fab + org_national_chiao_tung_university | contributions "H.-C.K. ... performed devices fabrication" (H.-C.K. at NCTU) | D458 ruling (D80d); Academia Sinica (now registered) stays out: second affiliation of an NSYSU fabricator (lit_87 audit) |

Unchanged:
- ashida2017: Kyoto University Nano Technology Hub, p.10, was used for "The AFM measurement" only. That is characterization, so it is never a facility. The org is also not registered.
- paredes2021: NYUAD Core Technology Platform Facility (CTP), p.9, is not registered. See Q3.
- shoji2010, cheng2024, chang2026a, li2026, sun2025, sun2026a: the org named in the stale clause is still missing (list below). Their notes are accurate as written.

#### Orgs still missing

- IBEC Innovation Platform at the Nano-Processing Facility, AIST (shoji2010 p.5, part of a "supported in part by" funding sentence)
- Kyoto University Nano Technology Hub (ashida2017 p.10; AFM only, no facility role even if registered)
- USTC Center for Micro and Nanoscale Research and Fabrication (cheng2024 p.7, "partially carried out at")
- Core Facility Platform of Electronics of ShanghaiTech University (chang2026a p.10 "device fabrication and characterization support"; li2026 p.11 "technical support")
- ShanghaiTech Quantum Device Lab (sun2025 p.5, "The device is fabricated at": stated place)
- Service Center for Physical Sciences at Westlake University (sun2026a p.17, "providing facilities")
- NNfC (National Nano Fabrication Centre, printed "fabricaiton"), CeNSE, IISc (rawat2023 p.10)
- NYUAD Core Technology Platform Facility (CTP) (paredes2021 p.9)
- Alias gaps: the matcher misses "TIA Super Cleanroom", "TIA SCR", "TIA-SCR" and "AIST SCR". Only "TIA Super Clean-Room" / "Clean Room" hit. I confirmed each one is org_tia_super_clean_room from the registry row (AIST child) and used that id. "NNFC" alone and "Analytical & Testing Center, Northwestern Polytechnical University" (shui2026 p.1) are also unmapped. The p.7 form "Analytical & Testing Center of NPU" does match.

#### Questions / borderline

1. **"device fabrication was supported by TIA SCR"**: past rulings disagree on whether this sentence is a stated place (D448) or a support line. D666 used it as a stated place for suzuki2018 (fab AIST, also backed by "our ... pilot line"). The lit_103 audit used it as a support line for suzuki2020 (fab empty), and so did the lit_14 audit for matsumoto2018 si_switch_4x4 and the SOA rows (fab empty). I followed the brief ("support for fabrication" means facility only) and left those fabs empty. Should suzuki2020 (5 rows) and matsumoto2018 (4 fab-empty rows) get fab AIST instead?
2. **konoike2020**: the p.1 TIA clause shares a sentence with a JST CREST grant clause, but the clause names a shared facility, not a funder. I set the facility, backed by p.3 "fabrication was performed in AIST SCR". The 3 rows are "latest fabrication tests" structures, so their own place is not restated.
3. **paredes2021**: D708 ruled CTP a facility, to be set after the org round. The sentence says "for the analytical and material characterization", which is characterization only, so under the current rule it is never a facility. The row note should be corrected when CTP is registered, or else now.
4. **priyadarshini2024**: CNNP is the authors' own institute's facility. The registry types it as a shared facility, so I set it as a stated place. hatori2014 is also borderline: the thanks are addressed to the "TIA-SCR Management Office".
5. **gu2020 / gu2021**: D640 sets fab NPU (D84b) and facility together. The brief's D84b line says "never facility" for staff thanks. I applied D640 because the thanks go to a named center, not to staff.
6. **fan2021 locator**: the notes cite the author contributions at "p.9", but in text.md they sit on p.11. I left it unchanged because it is outside the stale clause.

### Part 7: Europe / Australia / Brazil facilities; Zilina and Quandela fab

#### Changed

| Paper | Rows | Fields set | Locator / quote | Rule |
|---|---|---|---|---|
| grottke2020 | 16 (all) | facility org_munster_nanofabrication_facility (fab Muenster kept) | p.4 Sec. 4 "fabricate the devices at the" MNF | D448 stated place |
| douglass2018 | 2 (fs_awg_19arm, fs_waveguide) | facility org_optofab | p.9 Ack. "performed in part at the OptoFab node" | rule 12 |
| kasture2016 | 2 (rpe_ppln_sfg_dfg, rpe_waveguide) | facility org_australian_national_fabrication_facility | p.5 Ack. "performed in part at the Queensland node" of ANFF | rule 12 (node not a separate org) |
| yan2016 | 2 (er_gegase rib, lensed_fiber_facet) | facility org_australian_national_fabrication_facility | p.10 Ack. "produced using the facilities and support of the" ANFF at ANU | rule 12 |
| cezar2024 | 1 (y_branch) | fab org_universidade_tecnologica_federal_do_parana; facility org_multi_foton | p.2 Sec. III "our fabrication process" (all authors UTFPR); p.4 "the use of the Multi-Foton facility" | D84a; D662 ruling (fab / facility once orgs exist) |
| moralesalvarado2026 | 3 (y_branch_5pct, slab_5pct, slab_10pct) | facility org_multi_foton (borderline) | p.15 Ack. Multi-Foton "for the infrastructure availability" | D80c borderline; lit_71 audit / D428 asked "facility on the 3 rows" |
| korcek2023 | 10 (all) | fab + org_university_of_zilina (after C2N; CEA-Leti) | p.11 contributions: R.K. (Zilina) among those who "fabricated the samples" | D80b; lit_27 audit item 1 |
| margaria2025 | 2 | pigtail fab org_quandela; qd_micropillar_cavity fab + org_quandela | p.9 contributions: F.P. "implemented the pigtailing together with T.B." (both Quandela SAS); "design, growth, and fabrication" by Quandela + C2N authors | D80b, D399 |
| suk2025 | 5 (all) | notes only | p.7 one author "acknowledges the ACT node" of ANFF | bare thanks D802 (audit "correctly out") |
| cao2021 | 1 | notes only | p.7 SSLS "for providing the facilities"; only use XRD of the film | characterization only, no facility |
| mangal2020 | 1 (polymer_mm_waveguide) | notes only (CMST now org_centre_for_microsystems_technology, academic lab) | p.9 Ack. support team "assistance in the fabrication" | D84b; fab Ghent kept (lit_02 ruling 3) |

#### Unchanged (org still missing; notes accurate)

- cabo2024, korcek2023 (platform sentence), liu2018, lucia2026, oser2019: C2N platform ("Plateforme de Micro-Nano-Technologie/C2N", "C2N micro nanotechnologies platforms") and RENATECH not registered (grep "C2N", "Micro-Nano", "RENATECH", "plateforme": only org_centre_de_nanosciences_et_de_nanotechnologies, the owner, D82c).
- gehl2017, jones2013, wang2016: Sandia MESA facility not registered (only MESA+ / MESA + Nanolab Twente); fab Sandia kept.
- muthuganesan2023 (Tyndall fabrication facility; bare thanks D802 anyway), nikolai2025 (UNIL CIF, imaging only), zhang2025g (Henry Royce Institute), wang2012 (SFU Nanoimaging, FIB imaging only), chowdhury2024 (SiEPICfab, 4D Labs SFU), karki2019 (Michigan Tech MFF, ACMAL), dana2024 (Peter Brojde Laboratory): none registered.

#### Orgs still missing

- Plateforme de Micro-Nano-Technologie/C2N: liu2018 p.6 Ack. ("performed at"); oser2019 p.8.
- C2N micro nanotechnologies platforms: cabo2024 p.7; korcek2023 p.11; lucia2026 Ack.
- Sandia MESA facility: gehl2017 p.4; jones2013 p.4 Sec. 2; wang2016 p.4 (fab Sandia set; facility would only apply if MESA counts as shared, jones2013 note says it does not).
- Tyndall fabrication facility (muthuganesan2023 Ack.); UNIL Cellular Imaging Facility (nikolai2025 p.7, imaging); Henry Royce Institute Equipment Access Scheme (zhang2025g p.12); SFU Nanoimaging facility (wang2012, FIB imaging); SiEPICfab (chowdhury2024 p.3 / p.13); 4D Labs, Simon Fraser University (chowdhury2024 p.13); Michigan Tech MFF and ACMAL (karki2019 p.7); Peter Brojde Laboratory for Miniature Integrated Systems (dana2024 p.15).

#### Questions / borderline

1. moralesalvarado2026: Multi-Foton "for the infrastructure availability" set as a borderline facility on all 3 rows (the paper does not say whether printing or only measurement used it). Drop the 3 facility values if the coordinator reads it as bare thanks (D802).

### Part 8: Authors' own org fab, now registered (NRL, Glasgow, McMaster, CMU, JPL and others)

98 ops across 26 papers. 3 papers unchanged. Every op also rewrites the stale note clause.

| Paper | Rows | Set | Sentence (locator) | Rule |
|---|---|---|---|---|
| pruessner2016 | 5 (all) | fab NRL | "we fabricated and measured" p.7; "We start with" / "We etch" p.11 A2; all authors NRL | D84a / D80b; NSI staff thanks stay out (D72 / D84b) |
| gallacher2018 | 1 | fab Glasgow (borderline) | JWNC staff "for their assistance with the fabrication" p.8; passive fab text | D84b (sweep2 audit) |
| vines2019 | 3 (planar 100 / 26 um, mesa) | fab Glasgow | "The devices were fabricated by" J.K., D.C.S.D., M.M.M. (all Glasgow) p.9 contributions | D80b; commercial InGaAs reference row not covered |
| zhang2017 | 3 | fab Glasgow + Minnesota (2 isolator rows); Glasgow only (SiO2-clad FP guide) | C.Z. (Glasgow) device fabrication, P.D. (Minnesota) garnet material fabrication, p.7 contributions | D80b two named orgs; D515 (no garnet on the FP guide). JWNC staff / MNC bare thanks: no facility |
| sun2022 | 3 | fab Glasgow (borderline) | JWNC staff "at the University of Glasgow for their help in fabricating the devices" p.4; passive fab text | D84b (as gallacher2018); see Questions |
| thomson2007 | 2 | fab Heriot-Watt | "we use ultrafast-laser waveguide-inscription to successfully fabricate" p.2; all authors HWU | D84a |
| bonneville2020 | 7 | fab McMaster | first-person deposition / etch, "we designed and fabricated" p.2-5; all McMaster | D84a; CEDT staff thanks stay out (sweep2 audit) |
| kiani2023 | 6 | fab +McMaster (after org_amf on 5 rows; McMaster only on the film row); facility CEDT on all 6 | "We then used ... co-sputtering" p.2; CEDT "for support with the reactive sputtering system" p.11 | D419 / D440 post-processing; facility = support with the fabrication (deposition) tool of the gain coating, org-level acknowledgment, not staff thanks |
| cai2019 | 15 | fab Carnegie Mellon | "we etched the LNOI film" p.4 Sec. 3.1; all CMU | D84a; D635 org round |
| jia2025 | 3 | fab Shandong University | "we designed and fabricated" p.2, "we diced ... polished" p.3; all SDU (Qingdao campus) | D84a |
| lin2024 | 6 | fab Nanjing Normal University | "we designed and fabricated" p.1 / p.4 | lit_257 audit (D736); CUMEC PDK only, not fab |
| lemieuxleduc2025 | 3 | fab Polytechnique Montreal | "we demonstrate the fabrication and integration" p.1 | lit_20 audit ruling (D80b / D84a) |
| saghaei2026 | 4 | fab University of Alberta | "We fabricated the proposed silicon photonic filter" p.8 V-A (GCs in the same EBL write) | D84a |
| ma2023 | 3 | fab NUDT | "Hansi Ma and Junbo Yang fabricated the devices" p.9 | D80b |
| suntsov2021 | 2 | fab Helmut Schmidt University | "we have fabricated PPLN ridge waveguides" p.7 | D84a |
| kasztelanic2018 | 1 | fab ITME | contributions p.12: elements by D.P., R.S., K.K., A.F.; system by A.F., P.S., R.B. (all ITME; P.S., R.B. also U. Warsaw) | D80b |
| serries2001 | 2 | fab Fraunhofer IAF | "We have fabricated and analyzed" p.1 abstract; all IAF | D84a |
| waldhausl1997 | 9 | note only | IOF now registered; fab statements passive / "realized", two institutes | D80b: fab stays empty |
| ilchenko1999 | 2 (coupler, two-coupler filter) | fab JPL | "we prepared a SMF-28 fiber tip" p.2, "Our original technique for fabricating" p.3, "two-coupler assembly" p.3 | D84a, D399; sphere row unchanged (no statement) |
| kittlaus2020a | 5 | fab JPL | contributions p.11: three JPL authors "fabricated the devices" | D419 org-round ruling, D80b |
| nejadriahi2024 | 7 | fab JPL (borderline) on vernier_rings, sagnac_mirror, loop_mirror_dc, sin_40nm_waveguide, rsoa_taper_butt; fab Photodigm on rsoa_850saf100; ecl_852 note only | JPL cleanroom staff "assistance in the preparation of samples", research "carried out at" JPL p.4; RSOA "(Photodigm, Inc. 850SAF100)" p.2 | D84b / D448, D584 (lit_139 audit); ECL row excluded (D450); vendor = fab (rule 12) |
| limongi2026 | 2 | fab FBK | first-person process "We use a PVD sputtering system" p.3; all nine authors list FBK | lit_67 audit, D84a |
| hwang2007 | 1 (fc_opcb_path) | fab Isu-Petasys | "for the manufacture of optical PCBs" p.3 Acknowledgment | rule 12 named manufacturer |
| ma2024 | 1 (plc_combiner) | fab Henan Shijia Photonics Technology | "fabricated in Henan Shijia Photonics Technology Co., Ltd." p.5 | rule 12 |
| mao2021 | 1 | fab H-chip Technology Group | "thank H-chip Technology Group for device fabrication" p.11 | rule 12 named fabricator |
| zheng2013 | 1 (substrate_removed) | fab Oracle Labs | "We used a back side substrate removal technique" p.2 Sec. 3; no foundry named | D440; lit_266 audit (240 nm row unchanged) |

Where a changed row's note also said "Fab empty" / "No fab org" for the same component, I reworded that clause too (thomson2007, sun2022, hwang2007 fc_opcb_path, zheng2013 substrate_removed) so the note matches the new field.

Unchanged:
- denicola2013: the CNR-IMM Tandetron (Cu implantation, p.2 Sec. II-A) is still not in the registry. The note is accurate.
- chen2023: the SOA maker is printed as "ShiJia Photons" (p.3), and the matcher misses it. See the alias candidate below.
- starnault2024: InPhenix Inc. (p.3) is still not in the registry.

#### Orgs still missing

- "CNR-IMM Laboratory in Bologna" (1.7 MV Tandetron accelerator; Institute for Microelectronics and Microsystems, National Research Council): denicola2013 p.2 Sec. II-A, Cu ion implantation step. It would be a facility. The parent org_national_research_council exists, but the facility is not substituted.
- "InPhenix Inc." (IPSAD1301C): starnault2024 p.3, the vendor of the QW and bulk SOAs, so it would be the fab on 2 rows.
- "ShiJia Photons": chen2023 p.3 ("SOA is developed by ShiJia Photons"). Alias candidate for `org_shijia_photons_technology` ("Shijia Photons Technology Co., Ltd."). The registry keeps the three Shijia orgs separate until a source ties them, so no op. If the alias is added, it would be the fab on cmp_lit_chen2023_soa.
- "Characterization Facility" (University of Minnesota): zhang2017 p.7, bare thanks. It is not needed for any field.
- Alias candidate: "Minnesota Nanofabrication Center" (zhang2017 p.7) maps to `org_university_of_minnesota_nanofabrication_center`. The exact-key matcher misses it. It is only a note mention (bare thanks, D802).

#### Questions / borderline

1. sun2022: should JWNC staff thanks give a borderline fab at Glasgow on the 3 rows? I set it, on the D84b reading applied to gallacher2018: same sentence type, "staff ... at the University of Glasgow for their help in fabricating the devices". The lit_50 audit (2026-10-29, before D448 / D463) said these staff thanks are "not needed for components". If that ruling stands, drop the 3 sun2022 ops and the note rewrite.
2. kiani2023: is CEDT a facility on all 6 rows? I set it. The acknowledgment is to the centre itself ("for support with the reactive sputtering system"), not to staff, and the tool deposited the gain coating, which is a fabrication step. bonneville2020's CEDT staff thanks stay out, as the sweep2 audit ruled.
3. kasztelanic2018: two of the system fabricators (P.S., R.B.) are dual ITME / University of Warsaw. The elements were made by ITME-only authors, so I set ITME only. Adding Warsaw would be the alternative.
4. ilchenko1999 filter row: I set JPL fab on the assembled sphere + two-coupler row because the assembly is first-person (D399). The sphere maker is not stated, so the 470 um sphere row stays empty.

### Part 9: Mixed vendors and historical orgs

15 ops on 10 papers: 11 fab sets, 4 note-only rewrites. No facility changes.

| paper | rows | change | locator / quote | rule |
|---|---|---|---|---|
| albert1999 | 1 (plc_mzi_bragg_oadm) | fab org_photonic_integration_research; note | p.1 fn 1 "Available from Photonic Integration Research Inc." | vendor of purchased post-processed device (rule 12); lit_222 Q6 / D682 |
| anelli2024 | 1 (lantern) | note only (registered org_le_verre_fluore) | p.3 / p.6 fibers and capillary "fabricated by" LVF | material supplier, not fab |
| cohen2024 | 1 (wss_1x7) | note only | p.4 "packaging at the testing and packaging (TAP) facilities at Rochester Institute of Technology" | RIT = owner, not facility (D82c); AIM TAP link not stated (Q1) |
| menna2002 | 2 (dfb_3mm fab; fp_rwg_3mm note) | DFB fab org_princeton_lightwave; FP note | p.2 "encouraged us to apply ... to fabrication of ... DFB lasers"; FP p.1 passive | lit_243 Q3 / D718 (DFB only) |
| mehta2026 | 1 (elsfp_module) | note only (registered org_o_net, no role) | p.5 ack "collaborators at O-NET" | D934 |
| pospischil2013 | 3 (bilayer_l24, trilayer_best, facet_lensed) | fab org_tu_wien;org_johannes_kepler_university_of_linz | p.10 contributions "A.P. and M.H. fabricated the samples" | D80b two orgs; lit_48 Q3 / D417 |
| ren2025 | 1 (ingaas_spad_pwb) | fab org_yunnan_university (borderline) | p.3, p.4 Fig. 2 "provided by Yunnan University" | supplier of DUT (D554); lit_131 Q7 / D576 |
| shi2023 | 2 | connector fab org_reichle_and_de_massari; polymer_waveguide fab org_shanghai_optoweave_technology (borderline) | p.3 "carried out by Reichle & De Massari AG"; p.9 ack "help on OPCB design and fabrication" | D399; D84b; lit_125 / D561 |
| weng2021 | 3 lasers | dfb fab org_ntt_innovative_devices; dm / fp fab org_eblana_photonics | p.8 Methods "manufactured by NTT Electronics", "commercially available from Eblana Photonics" | vendor of DUT (rule 12); "NTT Electronics" = former-name alias (D80d); lit_181 Q4 |

Unchanged (note still accurate, org or alias still missing / role correctly withheld):
- ji2026: Varian Semiconductor unit still missing; fab org_applied_materials already set.
- liu2010a: alias "IBM Microelectronics Research Laboratory" -> org_ibm_watson still not in org_aliases.csv (D605); fab already set.
- liu2022: University of Surrey Ion Beam Centre still missing (parent org_university_of_surrey exists; owner is not the facility, D82c).
- morichetti2021: Polifab still missing (staff thanks only, no role anyway); fab empty per gentry2015 ruling.
- wang2026g: alias "imec Xplore lab" -> org_xplore_multiuser_cleanroom still not added (matcher unmapped); facility already set; note accurate.
- sun2025a, youngblood2014: generic characterization facilities, no registry org; not stale.
- white2024: PhotonX still missing.
- holonyak1962, papuchon1975, miller1978, martin1975, soref1986: historical orgs still missing (below).

#### Orgs still missing

- General Electric Company, Syracuse (holonyak1962 p.1 affiliation; p.3 ack fabrication of junctions, no org)
- Thomson-CSF, Laboratoire Central de Recherches (papuchon1975 p.1-2 "We report the realization")
- Western Electric Engineering Research Center (miller1978 p.3 "developed and produced by C. M. Schroeder at")
- Naval Electronics Laboratory Center (martin1975 p.1 affiliation)
- Rome Air Development Center (soref1986 p.1 affiliation; p.4-5 first-person process)
- PhotonX (white2024 p.15 Methods)
- Varian Semiconductor (unit of Applied Materials; ji2026 p.8 contributions)
- University of Surrey Ion Beam Centre (liu2022 p.10 Supp. Note 2 "performed via facilities at")
- Polifab, Politecnico di Milano (morichetti2021 p.7 ack, staff thanks)
- Aliases missing: "IBM Microelectronics Research Laboratory" -> org_ibm_watson (liu2010a p.8); "imec Xplore lab" -> org_xplore_multiuser_cleanroom (wang2026g p.5)

#### Questions / borderline

1. cohen2024: are the "TAP facilities at Rochester Institute of Technology" (p.4) the registered org_aim_photonics_test_assembly_and_packaging_facility (Rochester NY)? If yes, facility on the packaged wss_1x7 row; left empty.
2. albert1999: the PIR org row carries supply_roles wafer_supplier (batch_17 A7) while D682 rules it the vendor of a fabricated PLC device (fab). Supply role may want component_vendor.
3. ren2025: fab Yunnan University is borderline (p.6 "off-the-shelf SPAD chips"; original maker not stated).
4. shi2023 polymer_waveguide: Optoweave fab borderline (D84b staff-thanks credit).
5. Side note, not changed: white2024 Si3N4 rows say "both orgs (D80b)" but fab is org_stanford_university only (D395 ruling Stanford only); note text is inconsistent with D395.
