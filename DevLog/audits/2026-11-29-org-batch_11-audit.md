---
title: Fresh-context audit of org curation batch_11 (round 7, lit header strings FOTON .. Jiangsu University of Science and Technology)
date: 2026-11-29
mode: read-only audit subagent; only this record and the fixes file written; merge_org_curation.py not run; no web access
fixes: data/_staging/org_curation/batch_11/audit_fixes.csv
---

# Audit org batch_11 (2026-11-29)

## Scope and method

- Input `data/_staging/org_curation/batch_11/input.csv` (175 rows, all `lit_header`, 795 author rows) against
  `batch_11/decisions.csv` (175 rows, same `printed` order, header identical to batch_9).
- Every alias / joint target opened in `data/registry/organizations.csv`; every new-org ROR id looked up in
  `cache/ror/v2.15-2026-10-20-ror-data.csv` (display name, labels, aliases, acronyms, country, types, status,
  established, parent / child / successor); every new org searched in the registry by id, ROR id, normalized name /
  alias and key words. Doubtful strings re-read in `references/<paper_id>/text.md` (header / footnote lines), plus
  `eo:gao2024` / `eo:xue2026` for the Hefei mapping.
- D333 parents: for each new org with a ROR record, every ROR parent checked against the registry (by ROR id) and
  against the new orgs of the present round-7 batches (`batch_10`, `12`, `13`, `14`, `17` decisions).
- Time checks: ROR `established` vs the earliest locator year (`source.json`): no print predates its org.
- Enums against `data/schema/registry.schema.yaml`; per-id field consistency across rows; privacy grep ('@', street /
  road / avenue / box / room / campus / building, Cedex, 5-6 digit numbers outside ROR ids): clean.
- Merge mechanics read in `scripts/merge_org_curation.py` and `src/photonics_atlas/orgmatch.py` (first spec per new
  id wins, batches in sorted directory order; an alias is skipped when `(org_id, alias)` already exists, whatever
  its scope; `scope` is a `;` list).

## Counts

| action (curator) | rows | ok | changed |
|---|---|---|---|
| alias | 73 | 72 | 1 (-> new_org) |
| new_org | 90 | 81 | 9 (parent_org_id; 7 orgs) |
| joint | 8 | 8 | 0 |
| skip | 4 | 4 | 0 |
| total | 175 | 165 | 10 |

After the fixes: alias 72, new_org 91, joint 8, skip 4 (12 author rows unmapped); new orgs 69 (ROR 49, printed 20).

## Changes (10 rows in `audit_fixes.csv`)

### A. Alias -> new org (1 row)

| printed | was | now | evidence |
|---|---|---|---|
| Institute for Photonic Integration | alias unit_printed -> org_eindhoven_university_of_technology (lit) | new_org `org_institute_for_photonic_integration`, printed, research_institute, NL, no parent | lit:andreou2019 p.1 footnote: authors are with the Photonic Integration Group, Eindhoven University of Technology, "and also with the Institute for Photonic Integration, Eindhoven, The Netherlands". Two affiliations, relation not stated; the host is not in the string (round-7 generic-unit rule). D335 precedent: Eindhoven Hendrik Casimir Institute, printed beside the university, own org, no parent. No ROR record for the name |

### B. Parent added to new orgs (9 rows, 7 orgs)

| printed (rows) | parent now | evidence |
|---|---|---|
| Grenoble INP (1) | org_universite_grenoble_alpes | ROR 05sbt2524 has one parent, 02rx3b187 = registry org (D333); UGA also printed beside it (lit:brisson2023, lit:wilmart2020) |
| INSA Lyon, INSA-Lyon, Institut National des Sciences Appliquées de Lyon (3) | org_universite_de_lyon | ROR 050jn9y42 has one parent, 01rk35k63 = batch_14 new org (same parent batch_14 gives Lyon 1 Université); printed beside INSA Lyon in lit:qu2024 |
| INSA Rennes (1) | org_universite_de_rennes | ROR 04xaa4j22 has one parent, 015m7wh34 = registry org (D333); printed beside it in lit:billet2022 |
| INAF - Osservatorio Astronomico di Cagliari (1) | org_national_institute_for_astrophysics | ROR 045dz8764 has one parent, 02gh4kt33 = batch_12 new org (same ROR id); the curator's reason "not in the registry" no longer holds; INAF printed in the string |
| Fundación Galileo Galilei - INAF (1) | org_national_institute_for_astrophysics | host printed in the name itself, same "- INAF" form as the Cagliari row whose ROR record confirms INAF as parent (D274 printed-host rule; this batch already uses printed hosts for ISCE2 / IHPC -> A*STAR). The curator's reason ("INAF not in the registry") no longer holds after batch_12. See question 4 |
| Institute of Electronics, Microelectronics, and Nanotechnology (1) | org_universite_polytechnique_hauts_de_france | D333 several-parents rule: of six ROR parents of 02q4res37 exactly one is printed in the lit:cao2021 block (Université Polytechnique Hauts-de-France, Valenciennes; no CNRS or Lille printed) = batch_14 new org 02ezch769. Evidence text gains the printed host |
| Instituto de Microelectrónica de Barcelona (1) | org_consejo_superior_de_investigaciones_cientificas | lit:blascosolvas2024 prints "IMB-CNM (CSIC)"; CSIC is the ROR grandparent (04pnym676 -> CNM 03ycqrz18 -> CSIC 02gfc7t72); direct parent CNM not in the registry. Resolves the batch_12 clash below |

## Verified ok (165 rows, highlights)

- Existing-org aliases: FOTON (lit-scoped, UMR 6082 Lannion), Fraunhofer HHI (2), FSU Jena (2), GlobalFoundries (3),
  Ghent University / imec joints (8) and imec variants (5), Harbin IT Shenzhen, Hewlett Packard Labs (3 + lit-scoped
  "HP Labs"; "Hewlett-Packard Laboratories" shares the normalized key of "Hewlett Packard Laboratories", so it cannot
  diverge), HPE Belgium, Honeywell (5), Huawei UK R&D, Hubei Optical Fundamental Research Center, IBM (Canada, brand,
  Watson, Zurich forms), IHP (5, bare form lit-scoped), III-V Lab (3), IIT Madras (2), INPHYNI (2), INRS (2), A*STAR
  IMRE (2), CAS IME, CAS IoS, Intel (2), iNEMI (lit-scoped; gradkowski2023 footnote: Morrisville, NC, iNEMI funding
  line and an iNEMI address domain), International Quantum Academy, iPronics, IQE, USC Information Sciences Institute
  (lit-scoped; taha2021 prints the USC form).
- Hefei National Laboratory -> org_hefei_laboratory: registry name_source is the hfnl website; eo:gao2024 and
  eo:xue2026 print "Hefei National Laboratory, Hefei" and map to that org in `data/people/affiliation_observations.csv`.
- New orgs from ROR (49 ids): display name, country, type (facility -> research_institute, education -> university,
  nonprofit -> other, funder / government -> government_lab, as registry practice) all match the dump; withdrawn records
  not attached (IEF 02t3j7969, ICU 04q0ys014; D274); inactive ITME kept distinct (rule 3); IES former name = ROR alias
  of 0431hh004; INESC-Porto = ROR en alias of INESC TEC; JPL parent Caltech printed in lit:ledezma2022; Fraunhofer IAF /
  IOF parent Fraunhofer-Gesellschaft (only ROR parent). Several-parent records with no or several printed parents
  (ICFO, ICMCB, IMEP-LAHC, IMS, INL, FEMTO-ST, IES, IPAG) correctly have no parent.
- Printed new orgs (19 ids): names, countries and types match the cited headers (Huawei Heisenberg: "Munich, Germany"
  printed in the palmer2026 footnote; PECST printed with PETRA "and also", no parent; ISCE2 / IHPC "A*STAR" printed).
- Skips (4): IEU (acronym never expanded), Institute of Electromagnetics Fields (host not printed in the block), Institute
  of Engineering and Management Univ. Grenoble Alpes (designation not resolvable from the cached text), Institute of
  Photonics (generic unit): reasons hold.

## Cross-batch consistency

| org | batch_11 | other batch | status |
|---|---|---|---|
| Institut de Microelectrònica de Barcelona (ROR 04pnym676) | same id, parent empty | batch_12 same id, parent CSIC | clash on parent; the merge takes the batch_11 spec first (sorted order), so CSIC would be dropped. Fixed (B) |
| University of Glasgow (ROR 00vtgdb53) | same id / name / ROR | batch_14 | consistent |
| Parents pointing at other batches' new orgs | org_universite_de_lyon, org_universite_polytechnique_hauts_de_france (batch_14), org_national_institute_for_astrophysics (batch_12) | - | resolve only if those rows survive their audits; otherwise the merge logs `parent unresolved` and empties them |
| H-chip Technology Group | `org_h_chip_technology_group` | batch_15 input (supply, no decisions yet) "H-chip Technology Group" | same normalized key ("corporation" is a dropped legal suffix): unifies by name |
| Jiangsu Hengtong Optical Fiber Technology | `org_jiangsu_hengtong_optical_fiber_technology` | batch_15 input "Hengtong", "Hengtong Optical Fiber" | different keys: batch_15 must alias them to this id if the sources mean this company, else a second org appears |

batch_15 and batch_16 have no decisions yet; batch_17 decisions share no org with batch_11.

## Open questions

1. **"Institut FOTON" lit rows will stay unmapped.** Both rows are correct lit-scoped aliases, but `org_aliases.csv`
   already holds `(org_fonctions_optiques_..., "Institut FOTON")` with scope `ofc2026`, and the merge skips an
   existing `(org_id, alias)` pair whatever its scope. 10 lit author rows are affected. Recommendation: set the existing
   alias scope to `ofc2026;lit` with a registry correction (or make the merge key on scope too).
2. **Fujitsu subsidiaries -> org_fujitsu** (Advanced Technologies, Optical Components x2, Quantum Devices).
   Fujitsu Advanced Technologies is the former name of NTT Device Cross Technologies according to ROR 03mkmth39.
   Recommendation: keep brand-level (round-7 subsidiary rule; the 2018 print is from before the acquisition, and
   rule 3 keeps an acquired entity apart from its acquirer). Revisit Fujitsu Optical Components if the supply corpus
   needs it as a component vendor (Furukawa FITEL Optical Components is a separate registry org).
3. **IBM Research - Tokyo parent.** Its only ROR parent 0265w5591 is the Watson center, which is `org_ibm_watson` by
   identity, but that row has no ror_id. Recommendation: leave empty, as for IBM Research - Zurich. Separately, attach
   0265w5591 to `org_ibm_watson` with a registry correction.
4. **Fundación Galileo Galilei - INAF parent (audit change).** The parent comes from the printed name form, not from a
   ROR record. Recommendation: keep it. Drop it if the owner wants parents only from ROR or an explicit "part of"
   statement.
5. **Lit-scoped acronyms are corpus-wide.** INL also stands for the International Iberian Nanotechnology Laboratory
   (ROR 04dv3aq25) and Idaho National Laboratory. IMS, IPAG and ICMCB acronyms are also shared, and bare "Humboldt
   University" / "HP Labs" are ambiguous. Recommendation: keep (D331 precedent; every cached lit print is the mapped
   org), and re-check when a new lit header prints one of these with another city.
6. **Institute of Electromagnetics Fields (skip).** watanabe2019 prints only Zurich. ETH Zurich appears in the funding
   line and in the author's address domain, and ROR has a different Swiss "Electromagnetic Fields Laboratory"
   (00bea3106). Recommendation: keep the skip. A lit-scoped alias to `org_eth_ief` is acceptable only if address-domain
   evidence is allowed.
7. **Islamic Azad University** is a printed org, not ROR root 01kzn7k21 "Islamic Azad University, Tehran" (alias
   "Azad University", parent of the branch records). Recommendation: keep the printed org; the branch records are
   campus orgs (D334) and the display name carries a city.
8. **Jiang Su University -> Jiangsu University.** The only evidence is the spelling (zhang2021c prints the province,
   not the city). Recommendation: keep.
9. **No-name-match caveat.** `org_institute_of_applied_physics_russian_academy_of_sciences` has new_name "Institute of
   Applied Physics". The merge's cross-batch name unification ignores `no_name_match`, so a new org with exactly that
   name in batch_15 / batch_16 would be folded into it. None in the present batches. Recommendation: the coordinator
   checks batch_15 / 16 decisions for that name before merging.
