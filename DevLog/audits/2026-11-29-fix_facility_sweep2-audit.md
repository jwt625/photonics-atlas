---
title: Fresh-context audit of component fix batch fix_facility_sweep2 (second pass of the owner facility instruction, round-7 and batch_18 facility orgs, D448 stated-place fab)
date: 2026-11-29
mode: read-only audit subagent; components.csv, component_metrics.csv, patch.yaml, BATCH_REPORT.md not modified, nothing merged. Validation on a scratchpad copy (data/ + config/ + scripts/ + src/ + cache/ror) with org batch_18 merged into the copy's registry first (merge_org_curation.py on the copy: +17 orgs, +10 aliases); patch.yaml 620 changes, re-run 0 changes; merge_component_staging.py --replace --dry-run "+278 components, +1885 metrics; errors 0" (only the pre-existing WARNs cmp_lit_guo2024a_exc02-m11, cmp_lit_ni2025b_pimmwc-m18); then audit_patch.yaml on the same copy 20 changes, re-run 0 changes, dry-run errors 0
patch: data/_staging/components/fix_facility_sweep2/audit_patch.yaml
---

# Audit fix_facility_sweep2 (2026-11-29)

Owner instruction 2026-11-29: "find name of harvard cleanroom etc. and use that" (named shared facility -> `facility_org_ids`;
stated place of fabrication -> fab, D448). Rules checked: skill rule 12 and the stated-place bullets; Contract v4 (D80b, D80c,
D80d, D84b), Contract v7 (D448, D470), D634 (named fabricator elsewhere), D839 (author list does not change a stated place),
D404 (company cleanroom is not a facility), D515 (fab per component), D399 / D450 (assemblies).

## Batch integrity

- Staged `components.csv` (278) and `component_metrics.csv` (1885) are identical by id to the merged rows (0 differences).
- Ops touch only `fab_org_ids` (70), `facility_org_ids` (272) and `notes` (278); metrics untouched. All 278 changed rows have
  `row_kind` fabricated; the design rows of the same papers are untouched (chen2021a, lim2026, samusenko2016, wang2014c x2,
  wang2016a, zhong2014).
- Every org id in the patch exists in the registry or is a batch_18 new id (0 unknown); all facility ids are `facility`
  orgs with the right parent. Merge order batch_18 first is required (16 new ids).
- Rows left out of each paper, all justified: adya2024 foundry grating coupler; franken2025 dual-gain ECL (assembly, D399)
  and 2 PWB rows (D450); he2026 AIM switch tree; zeng2026 sio2_ta2o5 taper (not named); zanzi2019 6 ams AG rows; lihachev2022 /
  lihachev2024 ring, AlN, SIL and ECL rows (per component, D515).
- Notes: no stale "not in the registry / reported" org sentence left on the 278 rows (remaining hits are parameter gaps);
  privacy grep clean ("Room" hits are the TIA facility name). Quotes are a few words.

## Locators checked: all 56 papers (sentence read in `references/<id>/text.md`)

Fab changes (15 papers, 70 rows):

| Paper | Sentence (locator) | Op | Verdict |
|---|---|---|---|
| wang2016a (4) | p.9 "fabricated by the Washington Nanofabrication Facility at the University of Washington" | fab + facility WNF | imprecise: see correction 2 (open item 1) |
| shi2013a (3) | p.6 "Fabrication was conducted at the University of Washington Microfabrication/Nanotechnology User Facility" | fab UW, facility the 2013-name org | ok (D448 host reading, D80d time-correct) |
| pruessner2007 (4) | p.7 "fabricated in the Nanoscience Institute (NSI) cleanroom facility at NRL" | fab NRL, facility NSI | ok |
| chen2023d (6) | p.7 "Device fabrication is performed in the OSC cleanroom at the University of Arizona"; contributions name a UA fabricator | fab UA, facility OSC cleanroom | ok |
| poulsen2025 (3) | p.10 "fabricated through ... AMF and post processed at the University of Western Ontario Nanofabrication Facility" | + Western University, facility UWO NF | ok (D440 / D448; post-processing is on the whole device chip per the row notes) |
| krasnokutska2019 (10) | p.6 "performed in part at" MCN (ANFF) and the Swinburne Nanolab; AMMRF facilities acknowledged | fab RMIT (lit audit D84a reading), 3 facilities | ok |
| youngblood2014 (3) | p.10 "Parts of this work was carried out in the University of Minnesota Nanofabrication Center"; contributions "N.Y. fabricated" (all UMN) | fab UMN, facility UMN NC | ok |
| sun2025a (5) | p.8 "use of Bertucci Nanotechnology Laboratory at Carnegie Mellon University"; first-person process p.2-3 | fab CMU (lit_99 audit), facility Bertucci | ok |
| samusenko2016 (19) | p.8 thanks the "MNF Facility of Fondazione Bruno Kessler ... for device fabrication" | fab FBK, facility MNF FBK | ok |
| li2026b (6) | p.20 "Lithium tantalate devices were fabricated in the cleanroom of Wuhan ANPI Corporation"; HUST center "for facility support"; no contributions section | fab ANPI, facility HUST center | ok (desiatov2019 pattern; no facility for a company cleanroom, D404; depends on the batch_18 alias, endorsed) |
| lihachev2022 (1) | p.10 "PZT actuators were fabricated at Radiant Technologies Inc." | fab Radiant on pzt_actuator | ok (D515) |
| lihachev2024 (1) | p.7 "PZT layer was fabricated at Radiant Technologies Inc."; contributions name the Purdue fabricators | + Radiant | ok |
| franken2025 (3) | p.8 "Lithium niobate fabrication was performed in the Center for Nanoscale Systems at Harvard"; authors Harvard-led, no other named fabricator | fab Harvard on the 3 TFLN rows | ok (D448 / D839; first-pass audit Q2) |
| su2017 (1) | p.4 "All devices were fabricated at" SNF and SNSF | fab Stanford | ok |
| hamrouni2024 (1) | p.7 "Fabrication was performed at" SNF, SNSF and CSIF | fab Stanford, + CSIF | ok (D839) |

Facility only (41 papers, 208 rows): read and ok, with the four borderline readings the batch flags (wu2018 Swinburne
"support in device characterisation", chen2021a E6NanoFab "assistances", geng2014 NFF "technical support", wu2023 CMC
"support") and sun2017 TNFC (thanked "in device fabrications", D80c borderline, not flagged). Papers: adya2024 p.3 / p.10,
brun2014 p.11, bucio2017 p.11, chang2026 p.13 (fab Berkeley kept: contributions name the fabricators, D634), chen2015 p.13,
chen2022c p.17, chung2019 p.7, croce2026 p.8, dutta2025 p.28, eid2016 p.13, fang2021 p.21, frigg2019 p.9, guo2016 p.5, he2026
p.17, ikeda2020 p.8, lim2026 p.5, lu2019 p.5, naghdi2016 p.4 / p.10, nedeljkovic2014 p.2, perez2017 p.8, pfister2025 p.5,
shen2015 p.5, skandalos2026 p.8, wang2014c p.11, wang2017 p.11, xiao2022 p.8, xu2019b p.9, yang2014 p.12, zamek2011 p.9 (fab
UCSD kept, D634), zanzi2019 p.3, zeng2026 p.7, zhang2019 p.12, zheng2018 p.11, zheng2020 p.14, zhong2014 p.8, bonneville2024
p.2 (fab: correction 1). No staff-thanks, characterization-only-without-support, or funding-only sentence sets a facility;
isti2025 (UDNF in a funding line with staff) is correctly left out.

## Counts per op

| Op | Count | ok | imprecise | wrong |
|---|---|---|---|---|
| fab_org_ids | 70 | 66 | 4 (wang2016a) | 0 |
| facility_org_ids | 272 | 272 (5 borderline, noted) | 0 | 0 |
| fab left empty on a touched row | 6 rows | 0 | 0 | 6 (bonneville2024, against D535) |
| notes | 278 | 268 | 10 (the two cases above) | 0 |

## Corrections (audit_patch.yaml, 10 ops, 20 field changes; replay after patch.yaml)

1. bonneville2024, 6 rows: fab "" -> `org_mesa_plus_institute_for_nanotechnology`. p.2 Sec. 2: the Al2O3:Er3+ film deposition
   "was performed in the MESA + Nanolab clean-room facilities", a stated place. D535 (lit_104 audit Q1, accepted) set
   "fab by D448 on the 6 bonneville2024 rows, film deposition only stated" once the facility org exists; the batch kept fab empty
   citing D80b, which governs own-org statements, not stated places. Fab = the facility's registry host (the batch's own procedure:
   CNS -> Harvard, OSC cleanroom -> Arizona, NSI -> NRL), here MESA+ Institute for Nanotechnology, also the printed affiliation of
   all four authors (p.1). Alternative: org_university_of_twente, as the same group's lorenzen2026 / gaafar2024 rows (own-org
   reading); the MESA+ org rolls up to it by parent. Notes say only the deposition is stated as done there.
2. wang2016a, 4 rows (open item 1): fab `org_washington_nanofabrication_facility` -> `org_university_washington`, facility WNF
   kept. Six sibling papers print the same University of Washington WNF electron-beam service and carry fab
   org_university_washington with facility WNF in this batch: naghdi2016 p.10 ("fabricated by" a named person "at the University
   of Washington, Washington Nanofabrication Facility"), chen2015 p.13, wang2014c p.11, zhong2014 p.8, lu2015 p.10, lu2015a
   p.12. The batch's version would be the only row in the data with one org in both fields (0 merged rows have it; the first-pass
   audit removed exactly that on qiu2025). D454 calls WNF the "stated fabricator", which the host reading keeps as the place.
   To keep the batch's reading instead, drop these 4 ops.

## Open items of BATCH_REPORT.md: recommendations

1. wang2016a fab: host reading, fab UW + facility WNF (correction 2).
2. shi2013a fab: keep fab org_university_washington + facility the 2013-name org (host reading; the lit_117 "site fab and
   facility" reads as host fab + named facility, as desiatov2019 / zheng2018).
3. zanzi2019 (and larrea2018, garciarodriguez2017, parra2020, sanchis2007 outside the batch): keep fab org_upv with facility
   NTC on the 8 generation-1 rows. Batch_16 registered NTC as a `facility` child of UPV, not as a unit org, so D533 / D625's
   "re-point fab to NTC" is superseded by the D448 host reading; record that as a coordinator decision. For the other UPV papers
   only a place sentence sets NTC as facility: larrea2018 thanks "the fabrication team" (staff-type thanks, D84b: none), parra2020
   is first-person own org (fab UPV only), sanchis2007 thanks named people (none).
4. Wuhan ANPI alias: accept (org batch_18 audit: HUST WNLO author-group overlap with the eo:li2026aa header that prints the
   registry name). li2026b fab ANPI then stands; gao2026 keeps HUST (named fabricators, D634).
5. Borderline facilities (wu2018, chen2021a, geng2014, wu2023, plus sun2017): keep with notes (D80c; xue2022 D436, KNI wu2023
   D848, lit_37 Q2 characterization support).
6. Southampton registry name: correct the display name in `config/registry_corrections.yaml`, keep the id, add the misprint as an
   alias (org batch_18 audit Q1).
7. Not changed: agree (isti2025 funding line D80c, zhang2017 / sun2022 / sinclair2020 JWNC staff thanks D84b, muthuganesan2023
   bare thanks D802, wessling2022 no row, lihachev2022 sil_100ghz_pzt assembly D399, gao2026 D634). One addition: gallacher2018's
   note waits on the University of Glasgow for a D84b borderline fab (staff of JWNC thanked "for their assistance with the
   fabrication", p.8); Glasgow is now registered (see misses).

## Misses (rows not in this batch; not patchable here: they need a follow-up batch, e.g. `fix_facility_sweep3`)

Scan 1: notes of merged fabricated rows that name a round-7 or batch_18 org together with a "not in the registry / reported /
once the org exists" phrase. Scan 2: every cached lit text (after the header) searched for the names and aliases of all
registered `facility` orgs plus the batch_18 ones, on papers whose fabricated rows lack that id. Sentences read for each
candidate below. Same rule as this batch (rule 12; D448 for stated places).

Clear (named facility now registered, place / use / fabrication-support sentence):

| Paper (rows) | Facility to add | Locator |
|---|---|---|
| chen2023c (9) | WNF + MAF | p.18 "Part of this work was conducted at the Washington Nanofabrication Facility/ Molecular Analysis Facility" |
| chen2024a (8) | WNF + MAF | p.9, same sentence |
| logan2018 (4) | WNF | p.10 "Part of this work was conducted at the Washington Nanofabrication Facility" (row notes say "facility once the org exists") |
| lu2015 (2), lu2015a (10) | WNF | p.10 / p.12 "fabricated by" a named person "at the University of Washington WNF" (as naghdi2016 in this batch) |
| burla2015 (1) | Microfabrication Facility of the University of Washington | p.3 "realized via electron beam lithography at Microfabrication Facility of the University of Washington" |
| suzuki2017 (9), suzuki2018 (6), suzuki2020 (5) | TIA Super Clean-Room | p.9 / p.1 / p.1 "The device fabrication was supported by" the TIA Super Clean-Room (the batch_17 source papers of the org) |
| poot2014 (3) | YINQE | p.4 "Facilities used were supported by Yale Institute for Nanoscience and Quantum Engineering" (as guo2016 / lu2019 here) |
| grottke2020 (16) | Münster Nanofabrication Facility | p.4 "fabricate the devices at the Münster Nanofabrication Facility (MNF)" (fab Münster already set) |
| gu2020 (12), gu2021 (2) | Analytical & Testing Center of NPU | p.5 thanks the center "for the assistances of device fabrication" (D80c borderline) |
| shui2026 (3) | Analytical & Testing Center of NPU | p.7 "for providing facilities in EBL, ICP, AFM and SEM" (the D448 org-round row) |
| shang2015 (10) | North California Nanotechnology Center | p.9 "Devices were fabricated in Marvell Nanolab facility ... and North California Nanotechnology Center" |
| kumar2025 (2) | Integrated Nanosystems Center | p.10 "The device fabrication was performed at the Cornell Nanoscale Facility and Integrated Nanosystems Center" |
| shiue2015 (2) | Center for Functional Nanomaterials | p.9 "Device fabrication was partly carried out at the Center for Functional Nanomaterials" |
| xie2024a (2) | Center for Integrated Nanotechnologies | p.7 "This work was performed, in part, at the Center for Integrated Nanotechnologies" |
| douglass2018 (2) | OptoFab | p.9 "performed in part at the OptoFab node of the Australian national Fabrication Facility" |
| kasture2016 (2) | Australian National Fabrication Facility | p.5 "performed in part at the Queensland node - Griffith - of the" ANFF |
| yan2016 (2) | Australian National Fabrication Facility | p.10 results "produced using the facilities and support of the" ANFF at ANU |
| cheng2023b (1) | Semiconductor Manufacturing Lab of the Consortia of Key Technologies + NTU NEMS Research Center | p.12 thanked "for experimental and semiconductor devices fabrication support" |
| cezar2024 (1) | Multi-Foton | p.4 "the use of the Multi-Foton facility of UTFPR" |
| rawat2023 (6) | Micro and Nano Characterisation Facility (+ NNfC if registered) | p.10 "for the facility support" |
| priyadarshini2024 (8) | Center for NEMS and Nanophotonics | p.21 "fabricated using in-house facilities at the" CNNP (own-group facility; borderline as a shared facility) |
| kiani2023 (6) | Centre for Emerging Device Technologies | p.11 "for support with the reactive sputtering system" (post-processing film) |

Borderline (decide with the rule): konoike2020 (3; p.1 "supported in part by the TIA Super Cleanroom (SCR) of AIST and in part
by" a grant program), moralesalvarado2026 (3; Multi-Foton thanked "for the infrastructure availability"), cao2021 (1; SSLS
"for facilities", XRD of the film), kumar2026 (2; CFN FIB access "used for fabrication"), kumar2025 Hopkins Center
(interferometry only).

Fab waiting on a now-registered org: pruessner2016 (5; first-person "we fabricated", all authors NRL; NRL registered in round 7:
fab org_united_states_naval_research_laboratory, D72 / D80b; NSI staff thanks stay out), gallacher2018 (1; D84b borderline
fab org_university_of_glasgow). Beyond the facility scope: 133 papers (457 fabricated rows) carry notes naming another round-7
org (university / company / institute) with a "not in the registry / reported" phrase; not triaged here, a general round-7
backfill is needed.

Checked and correctly out: CMAM beam time (bonneville2024, garciablanco2025, jongebloed2026, osorniomartinez2025a), CINT
funding lines (dong2021, dong2025), suk2025 bare node thanks, naraine2024 / bonneville2020 CEDT training and staff thanks,
huang2026 NFF technicians, JWNC staff thanks.

## Coordinator questions

1. Accept audit_patch.yaml? Recommended: yes (bonneville2024 follows D535; wang2016a follows the six sibling WNF papers). If the
   coordinator prefers the batch's facility-as-fab reading for wang2016a, drop its 4 ops and record the rule, since D535 /
   D454 / poulton2016 (CNSE, a college unit rather than a facility) are then the precedents.
2. bonneville2024 fab id: MESA+ Institute (registry host, printed affiliation; recommended) or University of Twente (group
   consistency with lorenzen2026 / gaafar2024)?
3. zanzi2019 / NTC: record that NTC is a facility child of UPV and the D533 / D625 re-point is superseded (recommended).
4. Misses: run a follow-up batch for the 134 clear facility rows above (26 papers) plus pruessner2016 / gallacher2018 fab; the
   borderline list needs one ruling each.
