---
title: Fresh-context audit of org curation batch_13 (round 7, lit header strings Osram Opto Semiconductors .. U.S. Naval Research Laboratory)
date: 2026-11-29
mode: read-only audit subagent; only this record and the fixes file written; merge_org_curation.py not run; no web access
fixes: data/_staging/org_curation/batch_13/audit_fixes.csv
---

# Audit org batch_13 (2026-11-29)

## Scope and method

- Input `data/_staging/org_curation/batch_13/input.csv` (175 rows, all `lit_header`) against `batch_13/decisions.csv`
  (175 rows, same `printed` set incl. the repeated strings, header identical to batch_9).
- Every alias / joint target opened in `data/registry/organizations.csv`; every new-org ROR id looked up in
  `cache/ror/v2.15-2026-10-20-ror-data.csv` (display, country, types, status, parents / successors, aliases, acronyms);
  every new org searched in the registry by name words, acronym and ROR id, and in ROR by name words for the printed-only
  orgs. Homonym check: active ROR records sharing each new name key (display minus disambiguator, labels, aliases).
  ROR parents of every new ROR org checked against the registry and the round-7 new ids. ROR `established` vs the
  earliest locator year: no conflict.
- Doubtful strings re-read in `references/<paper_id>/text.md` (feng2024, yu2023, zhu2020, wu2025, chen2026c,
  alexander2026, pita2021, hosseini2015, hamaguchi2018, pfeiffer2018a, lin2022b, deng2025, hu2017, wang2023c, rueda2019,
  wei2023, xiang2022a, rasel2026, lu2018, eznaveh2018, zafar2018, margaria2025, coratozanarella2026, maier2022).
- Merge behaviour read in `scripts/merge_org_curation.py` (cross-batch unify by id / ROR id / `norm_key` of the name;
  first decision row per id supplies all org fields; unresolved parents dropped) and `config/org_curation_overrides.yaml`
  (only row override touching this batch: "Swiss Federal Institute of Technology" scope ofc2026; harmless on the skip).
- Enums against `data/schema/registry.schema.yaml`; per-id field consistency of the 115 new ids (all consistent);
  no new name key collides with a registry name or unscoped alias; privacy grep (e-mail, street words, PO box, room,
  building, postal codes): clean.

## Counts

| action (curator) | rows | ok | changed |
|---|---|---|---|
| alias | 34 | 34 | 0 |
| new_org | 138 | 137 | 1 (parent set) |
| joint | 1 | 1 | 0 |
| skip | 2 | 2 | 0 |
| total | 175 | 174 | 1 |

Actions unchanged after the fix: new orgs 115 (75 ROR, 40 printed).

## Changes (audit_fixes.csv)

1. Parent missing. "The Dodd-Walls Centre for Photonic and Quantum Technologies" (ROR 05p61mv27, 6 ROR parents): the
   curator evidence says "several ROR parents, none printed: no parent, D333". lit:rueda2019 p.1 prints both Dodd-Walls
   blocks as "The Dodd-Walls Centre for Photonic and Quantum Technologies, New Zealand and Department of Physics,
   University of Otago, Dunedin, New Zealand"; Otago (ROR 01jmxt844) is one of the ROR parents and the only one printed.
   D333 (several ROR parents -> the one printed in the block when exactly one is; Lab-STICC -> CNRS) gives
   `parent_org_id` = `org_university_of_otago` (batch_14 new org, ROR 01jmxt844). The merge drops the parent if batch_14
   does not create it.

## Checked and kept (selected)

- Renamed same entity -> alias / ROR display: Raytheon BBN Technologies -> RTX BBN; U.S. Army Research Laboratory ->
  DEVCOM ARL (brief example); Tower-Jazz Semiconductors -> Tower (D934); South-Central University for Nationalities and
  Technische Universität Hamburg-Harburg are ROR aliases of the current records.
- Merged / superseded kept distinct with the ROR record: Osram Opto Semiconductors (inactive, successor OSRAM),
  Supélec (inactive, successor CentraleSupélec), The University of Adelaide (inactive, successor Adelaide University;
  batch_14 same id). Topsoe Fuel Cell: ROR record withdrawn, printed org without ROR id (correct).
- D271 brand-level: Siemens, Thales, TE Connectivity, TRUMPF, Rosenberger, Quandela take the parentless brand record;
  Sony Corporation without ROR id is right (two parentless same-key records, Sony (Japan) and Sony Corporation
  (United States): Comsol rule).
- Skips hold: "Swiss Federal Institute of Technology" (ROR alias of both ETH Zurich and EPFL; only the place resolves
  it) and "Trinity College" (8 ROR records whose names contain the string, two with exactly this display name, CA and
  US; only the Dublin place resolves it).
- "RF SUNY Polytechnic Institute" joint (Research Foundation for SUNY + SUNY Poly, lit-scoped): the expansion is printed
  by lit:yu2023 ("The Research Foundation for State University of New York, State University of New York Polytechnic
  Institute"); kept.
- "Photonics Technology Group at I3A" -> I3A (ROR 04eqgej32, acronym I3A), parent Universidad de Zaragoza (batch_14,
  ROR 012a91z28): resolves.
- Songshan Lake Materials Laboratory no parent: of its two ROR parents only IOP CAS is in the registry, and neither is
  printed in its own wei2023 block (D333).
- Printed state / provincial key labs (Shanxi Key Laboratory ..., State Key Laboratory of Optical Communication
  Technologies and Networks) as orgs without parent: D336 / D339a pattern (hu2017 prints WRI and Accelink on separate
  lines).

## Cross-batch clashes

1. PhoeniX: batch_13 creates `org_phoenix_software` (ROR 00epmfe95 "PhoeniX Software", NL) plus the lit-scoped alias
   "PhoeniX BV"; batch_16 creates `org_phoenix` ("Phoenix B.V.", printed, no ROR, no country, software_vendor) with a
   lit-scoped alias "PhoeniX". Different id, name key ("phoenix software" vs "phoenix b v") and no shared ROR id: the
   merge makes two orgs for one vendor. lit:hosseini2015 ties the forms (header "PhoeniX BV", Enschede; ref. 22
   "PhoeniX Software" with the phoenixbv domain).
2. Supply attributes lost to merge order. The merge takes all org fields from the first decision row per id, and
   batch_13 sorts before batch_16 / batch_17, so these lit-header rows (no supply_roles, origin lit) win over the vendor
   rows: Photon Design (batch_16 software_vendor, origin eo;lit; batch_17 software_vendor), Photon Spot (batch_17
   instrument_vendor), SATRAX (batch_17 instrument_vendor), SolMateS (batch_17 equipment_vendor), TRUMPF (batch_17
   equipment_vendor, origin pk). Same ids and ROR ids, so they unify; only the roles / origins are dropped.
3. SATRAX name: batch_13 "SATRAX BV" vs batch_17 "SATRAX B.V." (same id `org_satrax`, so unified; `norm_key` keeps
   "b v", so the keys differ). batch_13's form wins by order.
4. No clash (same id, ROR id, name, country, type): Australian National University, Draper Laboratory (batch_10);
   United States Naval Research Laboratory (batch_12, batch_14); Sapienza University of Rome, The University of
   Adelaide, University of Arizona, University of Massachusetts Boston, University of New Mexico, The University of
   Queensland, TU Wien, Universidad de Zaragoza parent (batch_14). batch_15 has no decisions yet and no input string
   with the same name key as a batch_13 new org.

## Open questions

1. PhoeniX duplicate (clash 1). Recommendation: `unify_ids: org_phoenix: org_phoenix_software` in
   `config/org_curation_overrides.yaml` and `supply_roles: software_vendor` for `org_phoenix_software` via an `orgs:`
   entry; the batch_16 audit should confirm its sources name the Enschede company.
2. Lost supply roles / origins (clash 2). Recommendation: `orgs:` override entries for org_photon_design,
   org_photon_spot, org_satrax, org_solmates and org_trumpf carrying the batch_16 / batch_17 supply_roles and the union
   of origins, or make the merge union supply_roles and origin across all rows of an id.
3. "Southern Laboratory of Ocean Science and Engineering" (lit:zhu2020, Zhuhai, with Sun Yat-sen University) was created
   as a printed org next to ROR 03swgqh13 "Southern Marine Science and Engineering Guangdong Laboratory (Zhuhai)"
   (same city and field; ROR gives no such alias). Likely one lab, two translations; no local source ties them.
   Recommendation: keep as created (a possible duplicate is less harmful than a wrong alias) and record the candidate in
   the org notes; merge only with a primary source.
4. `org_riken` (name "RIKEN", unscoped) shares the key "riken" with ROR 03ew2pe62 "Riken Corporation (Japan)" (an
   unrelated company). Recommendation: keep name matching (RIKEN is the photonics use); revisit only if a vendor string
   "Riken Corporation" / "Riken Keiki" appears.
5. Shenzhen Futian SUSTech Institute for Quantum Technology and Engineering is now its own org (lit:chen2026c prints it
   "and" International Quantum Academy); the registry's lit-scoped alias "International Quantum Academy and Shenzhen
   Futian SUSTech Institute ..." still maps the combined string to IQA only. Recommendation: leave the alias (D934 choice);
   consider turning it into a joint mapping when the coordinator next touches IQA.
