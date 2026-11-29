---
title: Fresh-context audit of org curation batch_18 (shared fabrication facilities named in lit acknowledgments / methods, for fix_facility_sweep2)
date: 2026-11-29
mode: read-only audit subagent; decisions.csv / input.csv not modified; merge_org_curation.py not run on the repo (run only on a scratchpad copy of data/ + config/ + scripts/ + src/ + cache/ror to check the effect)
fixes: data/_staging/org_curation/batch_18/audit_fixes.csv
---

# Audit org batch_18 (2026-11-29)

Brief: `org_round7_audit_brief.md` (session scratchpad), N = 18. Contract `data/_staging/org_curation/INSTRUCTIONS.md`, round-7
adaptations (`org_round7_brief.md`), D274 / D934 facility orgs, D80d / R14 (D342) time-correct facility names, D847 (B7 shared
cleanrooms carry no supply role), D912 renames, contract rule 1 brand-level companies.

## Counts

| Action | Rows | Distinct ids | ok | changed |
|---|---|---|---|---|
| new_org | 18 | 17 | 18 | 0 |
| alias | 7 | 6 | 6 | 1 (evidence / notes only, action and target unchanged) |
| joint | 1 | 2 | 1 | 0 |
| skip | 0 | - | - | - |
| total | 26 | | 25 | 1 |

Structure: header identical to batch_9; one row per input string (26 / 26, same `printed`); all alias / joint targets exist in
`organizations.csv` or are new ids of this batch; all parents exist; enums valid (org_type facility, name_basis printed / ror,
alias_type printed_variant / joint_printed, origin lit, scope lit); no `supply_roles` on any row (D847 B7). Privacy grep: no
e-mail, street, building, PO box or postal code (the only hit, "Room", is the facility name "TIA Super Clean Room").

Effect on a scratch copy (`merge_org_curation.py` over all 18 batches): decisions 2266, +17 orgs, +10 alias records, no other
registry row changed (0 deleted / modified lines in `organizations.csv`). The 10 alias records: MAF (lit-scoped), the joint
string on WNF and MAF (2), "University of Washington Nanofabrication Facility", "Nanoelectronics Fabrication Facilities (NFF)",
the two Southampton spellings, the UCLA, Swinburne and Wuhan ANPI variants. "TIA Super Clean Room" adds nothing: its
normalized key equals the registry name "TIA Super Clean-Room" (harmless no-op).

## Row checks (every row; text read at the cited locator)

New orgs (all `facility`, printed name unless stated, no country unless ROR gives one, no supply role):

| Org | Locator read | Parent | Verdict |
|---|---|---|---|
| MIT.nano | zeng2026 p.7 ("fabricated in the ... MIT.nano cleanrooms"), he2026 p.17 ("using the facilities of MIT.nano") | org_mit (host in the name) | ok; no registry / ROR row |
| Molecular Analysis Facility | lim2026 p.5 (WNF "and the Molecular Analysis Facility", NNCI at UW), chen2022c p.17 and 4 more (joint string) | org_university_washington (printed host) | ok; no_name_match + lit-scoped alias right for a generic name (MNRF precedent) |
| University of Delaware Nanofabrication Facility | xiao2022 p.8 ("fabricated by AIM Photonics and post-processed at the University of Delaware Nanofabrication Facility"), isti2025 p.1 (UDNF in the funding line) | org_university_of_delaware | ok |
| Münster Nanofabrication Facility | pfister2025 p.5 (MNF "for providing the tools") | none | ok (Texas Nanofabrication Facilities precedent: no host printed with it) |
| Yale SEAS cleanroom | guo2016 p.5, lu2019 p.5 ("Facilities used for device fabrication were supported by Yale SEAS cleanroom and YINQE") | org_yale_university | ok |
| Micron Technology Foundation Inc. Microscopy Suite | shen2015 p.5 ("University of Utah shared facilities of the ... Microscopy Suite") | org_university_of_utah | ok; facility, not org_micron_technology (foundation name inside a facility name) |
| Bertucci Nanotechnology Laboratory | sun2025a p.8 ("at Carnegie Mellon University") | org_carnegie_mellon_university | ok |
| E6NanoFab | chen2021a p.9 ("facilities at National University of Singapore") | org_national_university_of_singapore | ok |
| Nanoelectronics Fabrication Facility (2 rows, singular and "Facilities (NFF)") | geng2014 p.6, yang2014 p.12 (both "of HKUST", 2014) | HKUST | ok: time-correct printed name held as its own org (D80d, R14; UCSD Nano3 batch_17 precedent). The registry org_nanosystem_fabrication_facility is what 2022+ papers print (xue2022 "NFF ... of HKUST", huang2026 "Nanosystem Fabrication Facility (CWB)"); no local text states the rename, so no alias |
| Micro and Nanofabrication Platform of CEA-Leti MINATEC | brun2014 p.11 ("support provided during the fabrication") | org_cea_leti | ok; ROR 035vrxy57 (MINATEC campus) correctly not attached |
| Molecular Foundry | chang2026 p.13 ("Molecular Foundry at Lawrence Berkeley National Laboratory") | org_lawrence_berkeley_national_laboratory | ok: ROR 01fdhpk75 exists in the 2026-10-20 dump (display name Molecular Foundry, US, types facility, status active, established 2006, relationship parent 02jbv0t02 = the registry LBNL ror_id); paper 2026 is after 2006 |
| James Watt Nanofabrication Centre | zhang2017 p.7 (staff), wessling2022 p.9 ("partially fabricated in the James Watt Nanofabrication center at the University of Glasgow") | org_university_of_glasgow | ok; registered only (no row uses it, correct: staff thanks / no row) |
| Caltech Microanalysis Center | wu2023 p.3 (support by KNI and CMC) | org_caltech | ok (D430 org-round item) |
| Advanced Micro-Nano Fabrication Center of Huazhong University of Science and Technology | li2026b p.20 ("for facility support"); gao2026 p.27 also prints it | HUST | ok; distinct from the registry HUST facilities (CMFC, CNCD, WNLO facility) by name |
| Materials Research Laboratory at MIT | zhang2019 p.12 ("characterization facility support") | org_mit | ok (name keeps the host as printed, needed for a generic name) |
| MNF Facility of Fondazione Bruno Kessler | samusenko2016 p.8 ("for device fabrication") | org_fondazione_bruno_kessler | ok; ROR 05167te60 (an FBK unit) correctly not attached |
| Cell Sciences Imaging Facility | hamrouni2024 p.7 ("Fabrication was performed at" SNF, SNSF and CSIF) | none | ok (no host printed) |

Aliases and joint:

| Printed | Target | Verdict |
|---|---|---|
| Washington Nanofabrication Facility / Molecular Analysis Facility | joint WNF + MAF | ok (contract rule 4; lim2026 p.5 names them as two facilities; 5 papers print the slash form, all with "a ... site at the University of Washington") |
| University of Washington Nanofabrication Facility | org_washington_nanofabrication_facility | ok: naghdi2016 p.4 prints the acronym WNF with it, eid2016 p.13 the same string (2016); time-correct (the 2013 name "University of Washington Microfabrication/Nanotechnology User Facility" is its own org, shi2013a) |
| Southampton Nanofabrication Centre | org_southampton_nanofabricaton_centre | ok: bucio2017 p.11, croce2026 p.8, perez2017 p.8 all name the facility with the University of Southampton; same words as the registry name except the nedeljkovic2014 p.2 misprint. See Q1 |
| Southampton Nanofabrication Center | same | ok: skandalos2026 p.8 ("part of the ORC, at the University of Southampton") |
| University of California Los Angeles Nanolab | org_ucla_nanolab | ok (chang2026 p.13) |
| Swinburne Nano Lab | org_nanolab_at_swinburne_university_of_technology | ok (wu2018 p.13; krasnokutska2019 p.6 prints the registry form); lit scope harmless |
| TIA Super Clean Room | org_tia_super_clean_room | ok (ikeda2020 p.8 "of AIST"); no-op at merge (same key as the registry name) |
| Wuhan ANPI Corporation | org_wuhan_anpi_optoelectronics | ok, evidence strengthened (change 1, Q2) |

## Change (audit_fixes.csv, 1 row)

1. "Wuhan ANPI Corporation" (alias kept, evidence and notes extended). The curator called it a name match only. Additional local
   evidence: the EO atlas text `eo:li2026aa` p.1 prints "Wuhan ANPI Optoelectronics Company Ltd, Wuhan, China" (the registry
   name) as a co-affiliation inside a HUST Wuhan National Laboratory for Optoelectronics author list that includes both
   corresponding authors of li2026b and two of the four corresponding authors of gao2026, the two lit papers that print "Wuhan
   ANPI Corporation" (li2026b p.20, gao2026 p.27). Same distinctive name, same city, same research group, thin-film LN / LT
   devices in all three. eo:huang2026 (SJTU) also prints the Optoelectronics form. No local text prints any other "Wuhan ANPI"
   entity. Residual risk (stated in the notes): "Corporation" could name a parent group of the Optoelectronics company; the
   mapping is then still brand-level (contract rule 1). Safe enough for an unscoped alias.

## Cross-batch consistency

No clash. None of batch_10-17 creates or aliases any of the 17 new names or the alias strings (checked by normalized printed
string, new_name and proposed id). The only overlap is "TIA Super Clean-Room" (batch_17 new_org, now the registry org), which
batch_18 targets by id. WNF (batch_17), Southampton (batch_17), UCLA NanoLab (batch_17), Swinburne Nanolab (batch_16) are used
by id, so the merge unifies nothing by name.

## Questions

1. Southampton registry name misprint ("Southampton Nanofabricaton Centre", from nedeljkovic2014 p.2 only; four papers print
   "Nanofabrication"). Recommended fix path: keep the id `org_southampton_nanofabricaton_centre` (ids are stable keys; it is
   already used by 1 row of `data/supply/product_usage.csv`, the batch_17 decision row and 25 component ops of
   fix_facility_sweep2) and correct the display name in `config/registry_corrections.yaml` `orgs:`
   (`org_southampton_nanofabricaton_centre: {name: Southampton Nanofabrication Centre, name_source: "lit:bucio2017", why: ...}`),
   applied with `scripts/apply_registry_corrections.py` after the batch_18 merge; add the misprint as an alias via `add_aliases`
   (printed_variant, origin lit, note "nedeljkovic2014 p.2 misprint") so the supply scanner and the batch_17 string still resolve
   (the next `merge_org_curation.py` run would also add it from the batch_17 new_org row, since its printed form then differs from
   the name). `config/org_curation_overrides.yaml` `orgs:` is not a path: the merge applies it to newly created orgs only. The
   batch_18 alias "Southampton Nanofabrication Centre" then equals the name (redundant record, harmless; may be dropped).
2. Wuhan ANPI alias. Recommended: accept with the audit_fixes evidence (li2026b fab in fix_facility_sweep2 depends on it).
3. HKUST NFF pre-rename name. Recommended: keep the distinct org (D80d, R14). An org_event (Nanoelectronics -> Nanosystem
   Fabrication Facility) needs a source that states the rename; none is cached.
4. "Materials Characterization Facility" (sun2025a p.8, the same sentence as Bertucci at Carnegie Mellon University) was not
   requested as generic, while "Molecular Analysis Facility" was created with no_name_match + a scoped alias for the same kind of
   name. Recommended for the next org round: create it the MAF way (parent org_carnegie_mellon_university, no_name_match, no
   global alias) so the 5 sun2025a rows can carry it; the lit_99 audit already listed it as a facility candidate.
