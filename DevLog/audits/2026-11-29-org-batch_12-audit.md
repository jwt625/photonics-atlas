---
title: Fresh-context audit of org curation batch_12 (round 7, lit header strings Jiaxing .. Osaka Prefecture University)
date: 2026-11-29
mode: read-only audit subagent; only this record and the fixes file written; merge_org_curation.py not run; no web access
fixes: data/_staging/org_curation/batch_12/audit_fixes.csv
---

# Audit org batch_12 (2026-11-29)

## Scope and method

- Input `data/_staging/org_curation/batch_12/input.csv` (175 rows, all `lit_header`) against `batch_12/decisions.csv`
  (175 rows, same `printed` / `n_rows` order, header identical to batch_9).
- Every alias target opened in `data/registry/organizations.csv`; every new-org ROR id looked up in
  `cache/ror/v2.15-2026-10-20-ror-data.csv` (display, country, city, types, status, parents / successors, acronyms,
  aliases); every new org searched in the registry by id, ROR id, normalized name and key words, and in ROR by name
  words for records the curator did not cite. ROR `established` vs the earliest locator year: no new org predates its
  record. Doubtful strings re-read in `references/<paper_id>/text.md` (header / footnote lines).
- Cross-batch: new ids, ROR ids and name keys compared with the round-7 decisions present at audit time
  (batch_10, 11, 13, 14, 16, 17; batch_15 has no decisions yet).
- Enums against `data/schema/registry.schema.yaml`; per-id field consistency of the 106 new ids (all consistent);
  privacy grep (e-mail, street words, PO box, room, postal codes): clean.

## Counts

| action (curator) | rows | ok | changed |
|---|---|---|---|
| alias | 40 | 40 | 0 |
| new_org | 132 | 128 | 4 (1 -> alias, 2 parent emptied, 1 notes only) |
| skip | 3 | 3 | 0 |
| total | 175 | 171 | 4 |

After the fixes: alias 41, new_org 131, skip 3; new orgs 105 (72 ROR, 33 printed; was 106 / 72 / 34).

## Changes (audit_fixes.csv)

1. Wrong (duplicate org). "NTT Electronics Corporation" (lit:umeki2011 p.1 header, Kanagawa, JP): curator created
   `org_ntt_electronics` stating "no ROR record". ROR 04ww4v994 "NTT Innovative Devices Corporation (Japan)" carries the
   aliases "NTT Electronics Corporation" / "NTT Electronics" and the ja label NTTエレクトロニクス株式会社; that record is the
   registry's `org_ntt_innovative_devices`. Same record = renamed entity -> alias (round-7 brief renamed rule, TowerJazz
   D912 / D934; D641 told the org round to check this org first and never use `org_ntt`). Now alias
   `org_ntt_innovative_devices` printed_variant. batch_16 already maps "NTT Electronics" (same key `ntt electronics`) to
   that org, so the unfixed row would have put one key on two orgs.
2. Parent. "Microelectronics Institute of Barcelona" (IMB-CNM, ROR 04pnym676): parent CSIC -> empty. D333 takes the
   record's only ROR parent when it is in the registry, else empty; the only ROR parent is 03ycqrz18 Centro Nacional de
   Microelectrónica (not in the registry). CSIC is the printed host and CNM's parent (a grandparent). batch_11 created the
   same id with an empty parent for exactly this reason, so the change also resolves a cross-batch clash.
3. Parent. "National Metrology Centre" (ROR 035gbps25): parent `org_astar` -> empty, same D333 reading: the only ROR
   parent 00zgdb249 Science and Engineering Research Council (SG) is not in the registry; A*STAR is the printed host and
   SERC's parent. See Q3 for the rule question.
4. Notes only. "National Institute of Astrophysics (INAF)": the note said "same org as batch_11 INAF strings". That is not
   true. batch_11 creates `org_osservatorio_astronomico_di_cagliari` and `org_fundacion_galileo_galilei_inaf`, and
   neither uses this id. Note corrected. The decision itself is unchanged.

## Checked and kept (selected, with evidence)

- Aliases: the NTT lab strings -> `org_ntt` unit_printed (registry pattern; ROR lists none of these labs except BRL);
  "Laboratoire d'Electronique et de Technologies de l'Information" -> CEA-Leti (kopp2010 prints it with CEA, Grenoble);
  "National Institute of Advanced Science and Technology" -> AIST (kim2014: Network Photonics Research Center, Tsukuba,
  an AIST address; no ROR record has the misprinted name); "National Institute for Standards and Technology" -> NIST
  (stone2022, Gaithersburg); NIST x4 lit-scoped (ROR acronym on 3 records); "Moscow State University" lit-scoped ->
  Lomonosov (ROR 050a13t43 is the Dushanbe branch); KAIST / NUDT unscoped (each the only ROR record with the acronym);
  MESA+, KTH, KU Leuven, KIT, Lomonosov, LioniX International, Liobate (Nanjing), Nubis, NVIDIA Israel, Micron Israel,
  NEC Yamanashi and Oclaro North America all match the registry org named in the string.
- D271 brand roots verified in ROR: Lockheed Martin (US root, parent of the UK / AU / CA records; Orincon has another
  key), Oracle (US root of 8 country records), Nortel (CA, the US / GB records withdrawn with CA as successor), and
  single-record Morton Photonics, OEwaves, Omega Optics, Opris Consulting, Nanoscribe and Lumerical Solutions.
- Renamed / merged: NREL -> ROR 036266993 National Laboratory of the Rockies (same record, NREL acronym and former
  name as alias) as a new org from ROR; National Chiao Tung University (no ROR record; NYCU kept distinct), National
  Kaohsiung University of Applied Sciences and Osaka Prefecture University (ROR inactive, successor recorded) and
  National ICT Australia (only an alias of ROR Data61) are created as their own orgs (contract rule 3).
- Parents: L2C -> CNRS (the only registry org among its 3 ROR parents; printed); NLSSM -> Nanjing University and NNFC
  -> KAIST (only ROR parent, in the registry); LTM / LPCNO / LMOPS / NINT empty (D333); NTT BRL -> `org_ntt` and Oracle
  Labs / Lockheed Martin ATL -> their companies (contract rule 2, company named in the string).
- Homonyms: Northwest University -> CN record 00z3td547 (Xi'an headers; D333 header-country rule).
- Skips hold: "Microelectronics Center Co., Ltd." (li2025h; the header prints no "United" / CUMEC, so a global alias would
  rest on the city only); "National Research Council" x2 (Bologna = CNR, Ottawa = NRC Canada; D275).

## Cross-batch clashes

1. Lumerical, hard clash. batch_12 creates `org_lumerical_solutions` (ROR 035gbh774) for "Lumerical Solution Inc." /
   "Lumerical Solutions, Inc.". batch_16 maps "Lumerical Solution" (lit:virot2017) as an alias to `org_lumerical`
   (Lumerical Inc.) and calls the batch_12 strings "the same company". `norm_key("Lumerical Solution Inc.")` =
   `norm_key("Lumerical Solution")` = `lumerical solution`, so one key would point to two orgs. See Q1.
2. Le Verre Fluoré. batch_12 creates `org_le_verre_fluore` ("Le Verre Fluoré", FR, lit:anelli2024). batch_16 creates
   `org_la_verre_fluore` ("La Verre Fluoré", no country, lit:hwang2023, component_vendor). The keys differ, so the merge
   would keep two orgs for one company. See Q2.
3. IMB-CNM parent (batch_11 empty, batch_12 CSIC). Resolved by fix 2.
4. NTT Electronics key (batch_12 new org vs the batch_16 alias). Resolved by fix 1.
5. Consistent across batches (no action): `org_united_states_naval_research_laboratory` (batch_13 / 14 / 16, same ROR
   04d23a975, name, type and empty parent); `org_nanoscribe`, `org_naspiii_v`, `org_nkt_photonics`, `org_nortel`,
   `org_novoptel` and `org_oewaves` (batch_16, same ids, ROR ids and names; batch_16 adds the supply_roles).
6. Side note for batch_16 (not this batch): `norm_key("NAsPIII∕V")` (division slash) = `naspiiiv`, not `naspiii v`.
   batch_16 says "same key, no alias row", so that print needs its own alias row.

## Open questions

1. Lumerical: which org gets the "Lumerical Solution(s)" strings? Recommendation: `org_lumerical_solutions` (ROR
   035gbh774, the name as printed in the source). batch_16 should retarget its "Lumerical Solution" alias there and
   carry software_vendor on it. Keep `org_lumerical` for "Lumerical Inc." (D273 / D312). Neither ROR nor any cached text
   seen here states the Solutions -> Inc. rename, so record it as an event only once a source is cached.
2. Le Verre Fluoré: recommendation: one org, `org_le_verre_fluore` (the anelli2024 header gives the name and country FR).
   batch_16 should map "La Verre Fluor´e" to it as a printed_variant alias and move component_vendor onto it.
3. Printed host that is a ROR grandparent (IMB-CNM -> CNM -> CSIC; NMC -> SERC -> A*STAR): should D333 be extended?
   Recommendation: empty parents now (fixes 2-3, as batch_11). If the owner prefers the printed host, adopt a D333
   extension ("the printed host when it is a ROR ancestor in the registry"). The registry already has that shape for
   `org_astar_ime` -> `org_astar`. Then set both parents and fix batch_11 the same way.
4. "NUS Suzhou Research Institute" -> NUS unit_printed. The curator did not cite ROR 03ebk0c60 "Suzhou Research
   Institute" (CN, facility, related to NUS 01tgyzw49, not a child). Recommendation: keep the alias. The printed name is
   not the ROR display, and D934 did not attach the International Quantum Academy record when the names differed. The
   other option is a printed org "NUS Suzhou Research Institute" with that ROR id and no parent.
5. LioniX BV time-awareness: taddei2019 (2019) prints "Lionix BV" with a LioniX International contact domain. It has the
   same key as the 2011-2015 LioniX BV, so it maps to `org_lionix`. Recommendation: keep (name as printed); use a
   per-paper resolution only if the owner wants that row on LioniX International.
6. NTT before 2025: the NTT lab strings (1996-2016 prints) map to `org_ntt` (NTT, Inc.). The registry also holds
   `org_nippon_telegraph_and_telephone` as the predecessor in `event_ntt_rename_ntt_inc_2025`. Recommendation: keep
   `org_ntt` (ROR 00berct97 spans the rename; the brief maps renamed names to one entity). The owner decides whether the
   predecessor org should be folded into it.
7. Pre-existing registry alias "KIT" -> Karlsruhe is unscoped, while ROR also gives KIT to Kyoto Institute of Technology
   (created in this batch). Recommendation: scope "KIT" in a later registry correction (outside this batch).
8. After the merge, batch_11's `org_osservatorio_astronomico_di_cagliari` has its only ROR parent (INAF 02gh4kt33) in the
   registry. Recommendation: set parent `org_national_institute_for_astrophysics` per D333 in the coordinator pass.
