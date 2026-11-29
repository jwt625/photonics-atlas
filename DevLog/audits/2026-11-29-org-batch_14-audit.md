---
title: Fresh-context audit of org curation batch_14 (round 7, lit header strings UGA .. ZTE Photonics)
date: 2026-11-29
mode: read-only audit subagent; only this record and the fixes file written; merge_org_curation.py not run; no web access
fixes: data/_staging/org_curation/batch_14/audit_fixes.csv
---

# Audit org batch_14 (2026-11-29)

## Scope and method

- Input `data/_staging/org_curation/batch_14/input.csv` (172 rows, all `lit_header`) against
  `batch_14/decisions.csv` (172 rows, same `printed` / `n_rows` order, header identical to batch_9).
- Every alias / joint target opened in `data/registry/organizations.csv`; every new-org ROR id looked up in
  `cache/ror/v2.15-2026-10-20-ror-data.csv` (display name, country, types, status, established, parent / successor /
  predecessor); every new org searched in the registry by id, ROR id, normalized name / alias and key words (city,
  name words, acronym). Doubtful strings re-read in `references/<paper_id>/text.md` (header / footnote lines).
- Time checks: ROR successor / predecessor records for renamed vs merged entities (contract rule 3, D912 / D934);
  ROR `established` vs the earliest print year of the locators (`source.json` year).
- Enums against `data/schema/registry.schema.yaml`; per-org field consistency across rows of one new id; privacy grep
  ('@', street / road / avenue / box / room / building, 5-6 digit numbers, Cedex, park / site names).
- Merge mechanics read in `scripts/merge_org_curation.py` (first spec per new id wins; batches merged in sorted
  directory order; `valid_from` stored on the alias only). `valid_from` is not read by any matcher code in `src/`.

## Counts

| action (curator) | rows | ok | changed |
|---|---|---|---|
| alias | 35 | 34 | 1 (-> new_org) |
| new_org | 129 | 125 | 4 (evidence / notes text only) |
| joint | 1 | 1 | 0 |
| skip | 7 | 7 | 0 |
| total | 172 | 167 | 5 |

After the fixes: alias 34, new_org 130, joint 1, skip 7; new orgs 101 (94 from ROR, 7 printed), was 100 (93 / 7).

## Changes (audit_fixes.csv, 5 rows)

1. **"University of Rennes 1"** (2 rows; lit:ding2014, lit:ding2015 p.1 header "FOTON Laboratory, ENSSAT, University of
   Rennes 1, Lannion, FR"): alias of `org_universite_de_rennes` -> **new_org `org_universite_rennes_1`** "Université
   Rennes 1", ROR 00crteh33 (FR, education -> university, inactive, est 1969, successor 015m7wh34), no parent. Evidence:
   the curator relied on the alias "University of Rennes 1" listed on the successor record 015m7wh34 Université de
   Rennes (est 2022), but ROR keeps a separate inactive Rennes 1 record whose successor is Université de Rennes. The
   2014 / 2015 prints name the predecessor entity; per contract rule 3 it stays distinct (the batch applies the same
   reasoning to Université Paris-Sud vs Université Paris-Saclay). This was the only wrong alias found. No other
   round-7 input prints Rennes 1. The curated alias takes precedence over the ROR alias route of the matcher only if
   alias matching precedes ROR matching (match_basis order name, alias, ror); worth a check after the merge.
2. **"Université de Paris"** (2 rows; poulvellarie2021, lim2021): mapping kept (ROR 05f82e368 Université Paris Cité,
   est 2019, lists "Université de Paris" as an alias, renamed entity; its predecessor is Sorbonne Paris Cité, not a
   separate Université de Paris record). Notes corrected: they said `valid_from` 2019 stops an older print from mapping;
   the merge only stores `valid_from` on the alias and no matcher reads it.
3. **"X-Celeprint Inc." / "X-Celeprint Limited"** (2 rows): evidence / notes quoted the research-park locality name of
   the Inc. header line; reduced to "X-Celeprint Inc., US" (D339: no site / park names). Decision unchanged.

## Rows checked and kept (summary of the evidence)

- Aliases to registry orgs: UGA (lit-scoped; the only `UGA` print in the lit corpus is skandalos2026 "CNRS/UGA
  CEA/LETI/Minatec", Grenoble; ROR acronym UGA also on University of Georgia 00te3t702, so the scope is needed);
  Univ. Grenoble Alpes / University Grenoble Alpes (all prints 2016-2023, UGA est 2016); United Microelectronics
  Center Co., Ltd. (cheng2023, Chongqing) -> CUMEC; Univ Rennes (kervazo2025, 2025) and Université Rennes -> Université
  de Rennes (see question 1); Universität / University Erlangen-Nürnberg / -Nuernberg -> FAU; UPV (3 rows); UCSB;
  Carlos III (2); Heidelberg; UIUC en-dash; Münster; UT Austin (2); VI Systems GmbH (ROR 013g3g638 alias "VI Systems");
  Virginia Polytechnic Institute and State University (ROR alias of Virginia Tech); WNLO (2, D332 unit_printed -> HUST;
  ding2019 prints HUST with it); WRI (2); XIOPM (3); Yiwu Research Institute of Fudan University (unit_printed);
  Zhejiang Laboratory / Zhejiang Labs (wang2023a prints "Zhejiang Labs", Hangzhou) / Zhijiang Lab (ROR 02m2h7991
  zh label 之江实验室; ning2022 "Zhijiang Lab", Hangzhou) -> Zhejiang Lab; ZTE Photonics Technology Co., Ltd.
  (zhong2026, Nanjing; subsidiary_printed as the registry's Japan entity).
- Joint: "University of Michigan and Shanghai Jiao Tong University Joint Institute" (zou2014, Shanghai) -> both
  universities, contract rule 4.
- New orgs from ROR (94 after fix): every ROR id exists; display name, country and type match (education ->
  university; facility -> research_institute for US NRL, W.M. Keck Observatory, Yongjiang Laboratory; government ->
  government_lab for VLAIO; nonprofit records VTT and WEHI typed research_institute from the name's words, D335);
  no ROR id or name already in the registry. Companies by D271 single same-key record: Ultra Communications, Vertilas,
  Vistec Electron Beam (ROR alias Leica Microsystems Lithography; separate from org_vistec_lithography), XiO Photonics.
  Homonyms: University of New Mexico and University of Oregon take the only active record, in the header city.
  Inactive records used as the source-date entity: Université Paris-Sud (8 rows, successor Paris-Saclay, rule 3),
  Université de Franche-Comté, Université Européenne de Bretagne, The University of Adelaide. Parent: Lyon 1 Université
  (display name as ROR gives it) -> org_universite_de_lyon, its only ROR parent, created in this batch (D333).
  Other ROR parents absent from the registry -> no parent, stated per row.
- New printed orgs (7): University of Karlsruhe (koos2007, DE; no ROR record, not KIT est 2009, rule 3), Vanguard
  Photonics GmbH (DE; not Vanguard Automation), Westlake Institute for Advanced Study (sun2026a and zhong2021 print it
  beside Westlake University as a separate affiliation; ROR acronym WIAS on Westlake University has no expansion),
  Wuxi Suntech Power Company Ltd. (chen2025b, CN), X-Celeprint (brand level; Cork IE and US entities printed in
  groote2016), Xi'an Sino Huaxin Measurement & Control Co., Ltd. (li2021a, CN), Zia Laser, Inc. (bakonyi2003, US).
- Skips (7), all hold: UMR INAC-UJF (cavalier2011 "CEA, UMR INAC-UJF": two orgs, neither in the registry; INAC ROR
  02w3v0826 and UJF ROR 02aj0kh94 both inactive); Université Montpellier 2 - CNRS (gassenq2012; Montpellier 2 ROR
  00wh4bp03 inactive, not in the registry); University of Colorado and University of Maryland x2 (multi-campus names,
  ROR 00jc20583 University of Colorado System carries the bare alias; campus only from the locality, D301 / D334);
  University of Science and Technology (chu2023 "KIST School at University of Science and Technology, Seoul"; exact
  ROR display 05bj7sh33 is in Yemen, the Korean record 000qzf213 has it only as an alias; a global or lit-scoped
  alias would catch other prints); University of Singapore (zhang2013a, zhang2014b; no ROR record by the name;
  NUS would be a correction of the print).
- Privacy: no e-mail, street, building, PO box, room or postal code in decisions.csv; the only pattern hits were the
  city College Park and the research-park locality fixed in change 3.

## Cross-batch consistency

At audit time only batch_14 has a decisions.csv (batch_10-13 and 15-17 have inputs only), so no clash between
decisions exists yet. Strings in the other round-7 inputs that name orgs created here; their curators need the same
ROR id (unify by ROR) or, for printed orgs, the same normalized name:

| batch | printed | batch_14 org (ROR) |
|---|---|---|
| 10 | CNRS-Université de Montpellier | org_universite_de_montpellier (051escj72), joint with org_cnrs |
| 10 | Fed. Univ. of Technology - Paraná | org_universidade_tecnologica_federal_do_parana (002v2kq79) |
| 10 / 11 | CPE Lyon, INSA Lyon, INSA-Lyon, École Normale Supérieure Paris-Saclay | possible parents org_universite_de_lyon / org_universite_paris_saclay (only if ROR gives the parent) |
| 11 | Glasgow University | org_university_of_glasgow (00vtgdb53) |
| 12 | Naval Research Laboratory (NRL) | org_united_states_naval_research_laboratory (04d23a975) |
| 13 | U.S. Naval Research Laboratory | same (04d23a975) |
| 13 | Sapienza Università di Roma | org_sapienza_university_of_rome (02be6w209) |
| 13 | TU Wien, Technische Universität Wien | org_tu_wien (04d836q62) |
| 13 | The University of Adelaide / Arizona / New Mexico / Queensland | 00892tw58 / 03m2x1q45 / 05fs6jp91 / 00rqy9422 |
| 13 | The University of Massachusetts, Boston | org_university_of_massachusetts_boston (04ydmy275) |
| 15 | Albany NanoTech | possible parent org_university_at_albany_state_university_of_new_york (only if printed) |
| 16 | Naval Research Laboratory (supply), NRL Nanoscience Institute | 04d23a975 (vendor / parent) |
| 17 | X-Celeprint (supply) | org_x_celeprint, printed name "X-Celeprint" (name unify) |
| 17 | VTT (supply) | org_vtt_technical_research_centre_of_finland (04b181w54) |
| 17 | Vistec (supply) | ambiguous: org_vistec_electron_beam (02yxqev59) or org_vistec_lithography |
| 17 | Yunnan University (supply) | org_yunnan_university (0040axw97) |
| 17 | University of Minnesota Nanofabrication Center, University of Utah USTAR shared facilities | possible parents org_university_of_minnesota, org_university_of_utah |

Merge-order caveat: `sorted(batch_*)` puts batch_12 and batch_13 before batch_14 (their spec wins for NRL, Adelaide,
etc.) and batch_14 before batch_15-17 (batch_14's spec wins for X-Celeprint, VTT, Vistec Electron Beam, Yunnan
University). batch_14 rows carry no supply_roles (lit_header input), so roles from the batch_15-17 vendor requests
would be dropped (question 3).

## Open questions

1. **"Université Rennes" (boust2020, ibrahimi2021, billet2022) and "Univ Rennes" (kervazo2025) -> Université de
   Rennes (ROR est 2022).** The 2020-2022 prints come before that entity (they print "Université Rennes, INSA Rennes,
   CNRS, Institut FOTON"); ROR lists "Univ Rennes" as an alias of 015m7wh34, not of Rennes 1. Recommendation: keep
   both aliases (the string is the registry name without "de", ROR-backed); note the date gap in the coordinator
   ruling; no local source states which entity the 2020-2021 signature meant.
2. **XiO Photonics founded_on.** The merge sets founded_on from ROR established 2016, but the org is printed in
   oldenbeuving2012 (2012) and hosseini2015 (2015). Recommendation: keep ROR 0381mdg49 (same name, Enschede) and add a
   `config/org_curation_overrides.yaml` `orgs:` entry emptying founded_on (D311 CNST precedent).
3. **supply_roles lost by first spec.** Recommendation: after round-7 decisions are in, the coordinator sets
   supply_roles for the orgs whose vendor request sits in a later batch (X-Celeprint F5 -> equipment_vendor per D272;
   VTT, Vistec, NRL, Yunnan University as their batch decides) through `orgs:` overrides, or the merge unions
   supply_roles across specs of one org.
4. **Skips that need new orgs first** (UMR INAC-UJF; Université Montpellier 2 - CNRS). Recommendation: keep skipped
   now; if a later round needs them, create Institut Nanosciences et Cryogénie (02w3v0826), Université Joseph Fourier
   (02aj0kh94) and Université Montpellier 2 (00wh4bp03) from ROR (inactive, source-date entities), then write joint rows.
5. **Campus names** (University of Colorado, University of Maryland; substring hits in 26 cached lit texts each, campus forms included). Recommendation: keep
   skipped; resolve campus rows by locality in the header extractor (D301 / D334) rather than by a global alias.
6. Cosmetic, not changed: org_vanguard_photonics rows carry different name_source values (lit:dietrich2018 /
   lit:billah2018; the merge takes the first); the University at Albany notes repeat the "ROR parent 01q1z8k08 not in
   the registry" sentence. Recommendation: leave.
