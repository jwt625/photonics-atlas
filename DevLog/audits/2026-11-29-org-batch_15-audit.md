---
title: Fresh-context audit of org curation batch_15 (round 7, supply vendor requests 2D Semiconductors .. Henkel)
date: 2026-11-29
mode: read-only audit subagent; only this record and the fixes file written; merge_org_curation.py not run; no web access
fixes: data/_staging/org_curation/batch_15/audit_fixes.csv
---

# Audit org batch_15 (2026-11-29)

## Scope and method

- Input `batch_15/input.csv` (218 supply vendor requests, corpora eo / lit / pk / ofc2026) against `batch_15/decisions.csv`
  (218 rows, same `printed` / `n_rows` order, header identical to batch_9).
- Every quoted print re-checked in the source text (`photonics_atlas.supply_scan.text_path`, NFKC + de-hyphenation as
  `printed_on`): 358 quote fragments; the 63 automatic misses were Unicode (um / µm, +- / ±), line breaks or ROR names
  inside the evidence, each re-read by hand. No invented quote found. Every printed name of a printed-basis org is on
  its `name_source` page (one case mismatch, Cambridge Nanotech, fixed).
- Every ROR id (46 records) looked up in `cache/ror/v2.15-2026-10-20-ror-data.csv`: display, country, types, status,
  parents / children, aliases, acronyms; D271 root claims re-derived (no active same-key record outside the chosen
  record's children). All printed-basis new orgs and skips re-searched in ROR by stripped display / label / alias /
  acronym key: no missed exact record (only the acronym collisions and the records the curator names).
- Registry search by id, ROR id, normalized name and unscoped alias, plus a first-word search across the other
  round-7 decisions (`batch_10`-`batch_17`, with their `audit_fixes.csv`).
- Merge mechanics read in `scripts/merge_org_curation.py`: every new_org row writes its printed string as an alias
  unless its key equals the org name and it has no scope; aliases are keyed by (org_id, alias); the first spec per new
  id wins and batches merge in sorted directory order (`batch_10` .. `batch_14` before `batch_15`).
- Coordinator ruling applied (2026-11-29): B and B1-B6 -> foundry_service; B7 -> no supply role; B8 -> osat; wafer
  items (A codes) -> wafer_supplier. D311: only printed forms become aliases.
- Privacy grep ('@', street / road / avenue / box / room / building, Cedex, 5-6 digit numbers): the only numeric hits
  are pk source ids (DOI suffixes); no address text in decisions or fixes.

## Counts

| action (curator) | rows | ok | changed |
|---|---|---|---|
| alias | 23 | 22 | 1 (AFR -> new_org) |
| new_org | 188 | 176 | 12 (1 -> skip; 8 supply_roles by the ruling; 3 name / type / origin) |
| joint | 1 | 1 | 0 |
| skip | 6 | 6 | 0 |
| total | 218 | 205 | 13 |

After the fixes: alias 22, new_org 188, joint 1, skip 7. New ids 187 (two rows share org_discovery_semiconductors);
11 of them are specs owned by batch_10 / batch_11 (same id); batch_15's own new orgs 176: 45 from ROR (was 46),
131 printed (was 130), 23 no_name_match (was 22), 11 facility.

## Changes (audit_fixes.csv, 13 rows)

1. **"AFR"** (eo:park2026 p.16-17, TFB and cladding power stripper "AFR PMMPC-...", "AFR PMCPS-..."): alias of
   `org_advanced_fiber_resources_zhuhai` (eo-scoped) -> **new_org `org_afr`** "AFR" (printed, unknown, no_name_match,
   eo-scoped, component_vendor). Evidence: the expansion is printed in no cached text; "Advanced Fiber Resources
   (Zhuhai), Ltd." appears only as an affiliation (eo:qi2024 p.1), never with the acronym; ROR acronym AFR sits on three
   records (CN fiber company, US fuel research, RU phlebology association). The mapping rested on product-kind fit
   only: D278 (TFS) / D337 reject acronym-only strings whose expansion is not printed, and this batch itself did not
   attach the CHA / DVC ROR records on the same ground. FEI pattern as ADT / AMMT / APE. Candidate owner kept in notes.
2. **"Dassault CST"** (7 sources): new_org `org_dassault_systemes` (alias_type brand) -> **skip**. The key is the
   scanner gazetteer label; none of the 7 sources prints it (they print "CST Studio" / "CST Microwave Studio" /
   "CST MicrowaveStudio"; eo:schwarzenberger2026 / 2026a print "Dassault Systèmes"). Per D311 and the ruling no alias,
   and the merge writes the printed string of every new_org row as an alias, so this row cannot create the org
   cleanly. The org spec (ROR 038sc5x72, FR, company, software_vendor, name_source eo:schwarzenberger2026 p.4) is kept
   in the notes (Q2).
3. **Supply roles by the ruling** (8 rows): AEPONYX (B2) foundry_service; Albany NanoTech (B1) foundry_service;
   BAE Systems (B1, lit:guan2014b p.4 "BAE Systems CMOS foundry", lit:shi2013) foundry_service; ePIXfab (B6)
   foundry_service; ePIXnet Nanostructuring Platform for Photonic Integration (B6) foundry_service; Henan Shijia
   Photonics Technology Co., Ltd. (B, PLC chip fabricated there, lit:ma2024 p.5) foundry_service; H-chip Technology
   Group (B1, lit:mao2021 p.11) foundry_service; Cordon Electronics (B8, lit:bundalo2022 p.5 "assembled at Cordon
   Electronics in Italy") osat. The 11 B7 facility_use rows stay without a role. Wafer items already had
   wafer_supplier (Cree 4H-SiC wafer, Crystal Technology LN wafer, Element Six SCD slab); non-wafer A items stay
   materials_supplier (D338).
4. **"H-chip Technology Group"**: spec copied from batch_11 (same id): "H-chip Technology Group Corporation", company,
   CN (lit:zheng2023 p.1 header, Tianjin, CN), name_source lit:zheng2023; the curator had name without the legal word,
   type unknown, no country. Same normalized key, so no alias row.
5. **"Cambridge NanoTech"**: name -> "Cambridge Nanotech" (the only print, eo:sun2026a p.25; "NanoTech" is the
   gazetteer capitalization, D273 names as printed); origin eo;pk -> eo (the four pk request sources print Ultratech
   steppers only, as the curator's own note says).
6. **"Digi-Key Electronics"**: name -> "Digi-Key Electronics Ltd.", type unknown -> company. Both sources print only
   the suffixed form (pk:001c.147108 p.2, pk:ectc51909.2023.00331 p.2); contract rule 5 drops a suffix only when a
   variant prints the name without one (the batch does this for Andor, Buehler, Canyon Materials).
7. **"Allresist"**: origin eo;lit -> lit. Only lit:xie2024a prints the company; the 5 eo sources print resist names only.

## Rows checked and kept (the coordinator's list and other doubtful rows)

- **EXFO** -> new `org_exfo_inc` "EXFO Inc." (printed, CA, company, no_name_match, eo;lit-scoped "EXFO"): kept.
  `org_exfo_solutions` was created in batch_2 from the OFC Th4B.6 header "(6) EXFO" (no city printed) and the OFC
  metadata "EXFO Solutions"; no country, no ROR id. No local source says EXFO Solutions is EXFO Inc.: the names
  differ, so an alias either way would be an unsourced identity. ROR 04ytq7468 "Exfo Electro-Optical Engineering
  (Canada)" (Québec, est 1985, website exfo.com) does not list "EXFO" / "EXFO Inc." and has another key, so not
  attachable (D271). Country CA is printed (eo:wang2024a "EXFO Inc., CA", same sentence "Apex Technologies, FR").
  no_name_match is needed: the name key "exfo" would otherwise compete with the ofc2026-scoped alias that routes OFC
  "EXFO" to EXFO Solutions (D331). Q4.
- **Cree** (lit:lukin2019 p.6, 2019) and **BOC Edwards** (lit:mourgelas2021 p.3): printed as-of-source orgs kept
  (D312 ams AG, D338 OFS Fitel not mapped to Lightera). ROR carries the printed names only as aliases of later
  displays (02127h732 "Wolfspeed, Inc.", 05avn2m80 "Edwards (United Kingdom)"); no local source states a rename.
  Q3 (the batch maps "Facebook" -> Meta by the round-7 rename rule).
- **"Applied Nanotechnology"** -> `org_applied_nanotools`, lit-scoped: kept. lit:yang2024a p.6 prints "Applied
  Nanotechnology (ANT)" with EBL + single-step ICP etch + PECVD SiO2 cladding; the corpus prints "Applied Nanotools
  (ANT)" (lit:izumisawa2026 p.5) and its single-etch EBL NanoSOI service in more than ten papers (ma2019, debevc2022,
  morenopozas2025 / 2026). Misprint pattern (D274 Nanosacle); the lit scope limits the reach.
- **"Canadian Microelectronic Corporation"** (lit:shokraneh2020 p.5, p.10) and **"Canadian Microelectronics
  Corporation"** (lit:patel2014 p.1) -> `org_cmc_microsystems` (ROR 03k70ea39, Kingston CA, est 1984): kept. Both print
  the acronym CMC as the MPW broker; the corpus prints "CMC (Canadian Microelectronics Corporation)" (lit:celo2014) and
  "CMC Microsystems" for the same MPW service (adya2024, anthony2019). Same entity under its long name (round-7 rename
  rule).
- **"Cornell NanoScale Science and Technology Facility"** (lit:turnerfoster2010 p.5) -> `org_cornell_nanoscale_facility`:
  kept. Same facility (CNF): the long form is also printed in lit:li2019 and lit:liang2017, with the same NNIN
  membership phrase used for "Cornell NanoScale Facility" (cardenas2009, levy2010, luo2017 and others). A name
  variant of one facility, not a merged entity.
- **ESTACA** -> new ROR org 02az5b805 (FR, education -> university, D333), ofc2026-scoped abbreviation: kept. The only
  active ROR record with this acronym; ofc2026:Th2A.59 is a French field trial (Orange, École Polytechnique printed in
  the same sentence); lending only, no vendor role. ES France-IMC: printed org, no role, kept.
- **Albany NanoTech** org_type unknown: kept. No type word in the name, no ROR record; "facility" would conflict with
  its B1 fabrication row (D54 am.); host not printed (piggott2020 p.4 names AIM Photonics as the MPW offering and
  "the Albany NanoTech fabrication facility" as the place), so no parent.
- **11 facility orgs** (type facility, D274 / D934): Analytical & Testing Center of NPU (parent org_northwestern_
  polytechnical_university, batch_12; host printed in the name and the header), Australian Microscopy &
  Microanalysis Research Facility (no parent: "at RMIT University" names the node; ROR Microscopy Australia does not
  list the name), Australian National Fabrication Facility (ROR 04ypnrn45, AU, no ROR parent), California NanoSystems
  Institute (ROR 00q7fqf35; two ROR parents UCLA / UCSB, neither printed: no parent, D333), Center for Functional
  Nanomaterials (ROR 035xqz322; parent BNL, its only ROR parent, printed, batch_10 id), Center for Integrated
  Nanotechnologies (ROR 031yh0y38; three ROR parents, two printed as operators: no parent), Center for NEMS and
  Nanophotonics (parent IIT Madras, printed), Centre for Emerging Device Technologies (parent McMaster, printed,
  batch_12 id), Centro de Micro-Análisis de Materiales (ROR 03egs4e35; ROR parent UAM 01cby8j38 printed but in no
  registry or round-7 row: no parent), CNST Nanofab (parent the NIST CNST org, printed in the same paper's header),
  Georgia Tech Institute for Electronics and Nanotechnology (parent Georgia Tech, in the name; separate from
  org_institute_for_matter_and_systems, rule 3). Fondazione Bruno Kessler stays research_institute as batch_10.
- Short-form aliases (Ando, APEX, Arroyo, Bristol, Cargille, Denton, discovery, Excelitas, Femtochrome, Hamamatsu,
  E-O Space, All-resist, AlnairLabs, Eliionix, Ellionix, ESI): each verified against a print of the full company name
  with the same model / item elsewhere in the corpus (D273); common / city / surname words scoped to their corpora.
- Skips (Cambridge, CMSE, Core Technology Platform Facility, Digital, Edinburgh, Hengtong): reasons hold (place word,
  generic or acronym-only facility with no printed host / expansion, two Hengtong companies in one paper). No safe
  decision available.
- D271 / D333 ROR rows: all 45 kept records active, country / type as ROR states, root claims hold. Electro
  Scientific Industries parent `org_mks_instruments` (its only ROR parent 00k17f049 MKS Instruments; registry row has
  no ROR id, same name key). EVIDENT parent `org_olympus` resolves through batch_16's new org (ROR 01v0pgv63).

## Cross-batch consistency

- No ROR id or name-key clash: every org also created elsewhere uses the same id and ROR id (3M, AEPONYX, Aragon,
  ATLA, Bright Photonics, Covesion, Discovery Semiconductors, Eblana, FBK from batch_10; H-chip, Hengtong Optical Fiber
  from batch_11). Parents from other batches: BNL (batch_10), NPU and McMaster (batch_12), Olympus (batch_16).
- **supply_roles clash (merge mechanics)**: the merge keeps the first spec per id and batch_10 / batch_11 rows carry no
  roles, so batch_15's audited roles drop for these ids. Roles accepted here: org_3m materials_supplier;
  instrument_vendor; component_vendor; org_active_ethernet_passive_optical_networks_over_multiplexing foundry_service;
  org_aragon_photonics_labs instrument_vendor; org_atla_lasers equipment_vendor; org_bright_photonics software_vendor;
  org_covesion materials_supplier; org_discovery_semiconductors instrument_vendor; org_eblana_photonics
  instrument_vendor; component_vendor; org_h_chip_technology_group foundry_service;
  org_jiangsu_hengtong_optical_fiber_technology component_vendor (org_fondazione_bruno_kessler none, B7). Q1.
- Cordon: batch_15 `org_cordon_electronics` (brand, now osat) and batch_10 `org_cordon_electronics_italy` come from the
  same paper (batch_10 audit Q1). Q8.
- "FLIR" (lit scope) writes nothing: (org_flir, "FLIR") already exists pk-scoped. Q6.
- Shijia: batch_17 org_shijia / org_shijia_photons_technology and batch_15 org_henan_shijia_photonics_technology stay
  separate (no print ties them); consistent in both batches.

## Open questions

1. Shared-id roles. Recommendation: add `orgs:` entries in `config/org_curation_overrides.yaml` for the 10 ids above
   with the listed supply_roles (or make the merge union supply_roles across rows of one id).
2. Dassault Systèmes. Recommendation: create `org_dassault_systemes` (ROR 038sc5x72, FR, company, software_vendor)
   through a printed key ("Dassault Systèmes", eo:schwarzenberger2026 / 2026a) in the supply stream or a merge option
   that creates an org without writing the request key as an alias; leave product-only prints ("CST Studio") without a
   vendor (inferred basis; CST AG vs Dassault depends on the source year).
3. Cree / BOC Edwards vs the round-7 rename rule. Recommendation: keep the printed as-of-source orgs (vendor precedent
   D312 / D338; an "Edwards" display key is a surname); attach the ROR records only with a sourced rename event
   (org_events).
4. EXFO. Recommendation: keep org_exfo_inc and org_exfo_solutions separate; when a source states the relation, set
   org_exfo_solutions parent = org_exfo_inc and decide whether ROR 04ytq7468 is EXFO Inc. under its former name.
5. Ansoft is an unscoped printed org (lit:novack2013, 2013) while D312 gave Lumerical Inc. no_name_match + a scoped alias
   so later prints are not routed to the acquired brand. Recommendation: apply the D312 treatment to as-of-source
   brands only where the acquisition is sourced; keep Ansoft as is for now (CST already has it).
6. FLIR lit route. Recommendation: widen the existing pk-scoped "FLIR" alias to pk;lit by a registry correction (as
   batch_10 Q3 for Corning).
7. Alias-target registry rows. org_cmc_microsystems and org_applied_nanotools carry no supply_roles although this batch
   maps B6 / B1 lines to them; org_applied_nanotools has no ror_id while ROR 00hjjbv09 "Applied Nanotools (Canada)"
   (active, single same-key record) exists. Recommendation: registry correction adding foundry_service (ruling) and
   that ROR id (D271).
8. Cordon. Recommendation (as batch_10 Q1): keep the brand org (osat), map "Cordon Electronics Italy" as
   subsidiary_printed of it, then decide "Cordon Italy".
9. AFR. Recommendation: keep org_afr until a cached source prints "AFR" with "Advanced Fiber Resources"; then unify
   into org_advanced_fiber_resources_zhuhai by `unify_ids`.
