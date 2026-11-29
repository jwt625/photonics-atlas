---
title: Fresh-context audit of org curation batch_10 (round 7, lit header strings 2Pi Inc. .. Fondazione Bruno Kessler)
date: 2026-11-29
mode: read-only audit subagent; only this record and the fixes file written; merge_org_curation.py not run; no web access
fixes: data/_staging/org_curation/batch_10/audit_fixes.csv
---

# Audit org batch_10 (2026-11-29)

## Scope and method

- Input `data/_staging/org_curation/batch_10/input.csv` (175 rows, all `lit_header`, 161 distinct printed strings; one
  string can carry several localities) against `batch_10/decisions.csv` (161 rows, one per distinct string, none missing
  or extra; `n_rows` equals the input sum per string for all 161; header identical to batch_9).
- Every alias / joint / parent target opened in `data/registry/organizations.csv` (all exist, or are round-7 new ids:
  `org_united_states_air_force_research_laboratory` (this batch), `org_universite_de_montpellier` (batch_14)).
- Every new-org ROR id (59 distinct) looked up in `cache/ror/v2.15-2026-10-20-ror-data.csv`: all exist; display name, country,
  types, status, parents, aliases / acronyms checked against the row. None is already a registry `ror_id`; no new
  `new_name` key collides with a registry name or unscoped alias (the merge would unify it silently otherwise).
- ROR searched by name words for the printed-only orgs, the skips and the rows that say "no ROR record".
- Doubtful strings re-read in `references/<paper_id>/text.md` (header / footnote lines): barwicz2016, rouvie2008,
  keyvaninia2013, zhang2021c, hinumwagner2025, kopp2010, li2025c, duan2014, kaspar2015, leonsaval2014, kashyap1993,
  ibrahimi2021, veiga2026, camus2020, tsakyridis2020, hoffman2016, radosavljevic2017, quack2019, ribeiro2016,
  guerber2018, clemmen2009, zhang2021a, qi2024, jiang2018, tabatabavakili2017 / 2019, morichetti2021, bogaerts2020,
  chen2023b, primiani2019, bundalo2022, ma2015, zhou2022b, yu2023a, oldenbeuving2012, marinins2022, he2026,
  lapointe2025, franco2005, hu2021b, denicola2013, xiao2013, scarcella2017, stone2026, takenobu2008, papatryfonos2014,
  albert1999, loi2019, singaravelu2019, lake2016, dheer2018, sutherland2019, babichev2025, tsarev2011, sun2026, yi2022,
  gaafar2024, velha2016, zhang2021d, sundaram2025, hakobyan2025, lorenzen2025, guan2014b.
- Merge behaviour read in `scripts/merge_org_curation.py` (empty alias_type -> printed_variant; scoped alias kept for a
  string equal to the org name; existing (org_id, alias) pairs skipped; first decision row per new id sets the org spec).
- Cross-batch: new ids, ROR ids, name keys and spec fields compared with batch_11 .. batch_17 decisions (all present at
  audit time).
- Enums (`data/schema/registry.schema.yaml`): all action / alias_type / org_type / name_basis / origin / scope values
  valid. Privacy grep (e-mail, street words, PO box, room, building, postal codes, site / park / campus names): one hit,
  fixed (change 2).

## Counts

| action (curator) | rows | ok | changed |
|---|---|---|---|
| alias | 43 | 43 | 0 |
| new_org | 111 | 109 | 2 (1 ROR record attached + type, 1 evidence privacy only) |
| joint | 1 | 1 | 0 |
| skip | 6 | 6 | 0 |
| total | 161 | 159 | 2 |

Actions after the fixes are unchanged (alias 43, new_org 111, joint 1, skip 6). New org ids 100 (111 rows); with ROR id
60 (was 59), printed 40 (was 41).

## Changes (audit_fixes.csv)

1. Missed exact ROR record. "Cork Institute of Technology" (lit:loi2019 p.1 footnote, lit:singaravelu2019 p.1 header;
   Cork, IE). The curator wrote "ROR lists the name only as an alias of 013xpqh61 Munster Technological University" and
   created a printed org of type unknown. ROR 012qxnm65 "Cork Institute of Technology" (IE, facility; funder, status
   inactive, successor 013xpqh61) is the exact record of the institute as printed in 2019; the input's own `ror_hits`
   lists it as `exact_name`. Fix: name_basis ror, ror_id 012qxnm65, country IE (ROR), org_type research_institute
   (D333: type from ROR, facility -> research_institute), name_source empty (the merge uses the ROR id). Rule 3 and the
   batch's own "City, University of London" row (inactive record, not the merged successor) are followed; the org id
   and name are unchanged.
2. Privacy (D339). "Center for Interdisciplinary Research and Innovation" (lit:tsakyridis2020 p.1 footnote): the
   evidence quote carried the site name printed between the org and the city. Quote shortened to org, host unit, city
   and country; decision unchanged (printed org, no_name_match, lit-scoped alias).

## Rows checked and accepted (notable)

- Former names of the same entity -> alias (brief renamed rule): Asahi Glass Co. / Co., Ltd. -> org_agc (AGC Electronics
  printed as its unit in the same footnote), Austriamicrosystems AG -> org_ams_ag (ROR 03vz6gs79 alias), Facebook Inc ->
  org_meta (ROR 01zbnvs85 alias), BT Laboratories (1993, Martlesham Heath) -> org_bt_research, Commissariat à l'Energie
  Atomique (two accent forms) -> org_cea, Alcatel-Thales III–V Laboratory (2008, Marcoussis) -> org_iii_v_lab, AT&T Bell
  Laboratories -> org_bell_labs (lit_203 audit precedent).
- Era-specific Bell Labs strings: "Alcatel-Lucent Bell Laboratories", "Bell Laboratories/Alcatel-Lucent" (2012-2014) ->
  org_alcatel_lucent_bell_labs; "Alcatel-Lucent Bell Labs France" subsidiary_printed (as "Nokia Bell Labs France");
  bare "Bell Laboratories" skipped (spans four registry eras).
- Unit strings whose host is not printed in the block but is unique by name: the four NB-Photonics forms -> Ghent
  University (keyvaninia2013 prints the center with Ghent University; batch_1x prints it as a Ghent unit) and DEIB ->
  Politecnico di Milano (bogaerts2020 prints the pair); both lit-scoped.
- Bare acronyms scoped to lit: C2N (ROR C2N Diagnostics shares the key), CELIA, CERN.
- Time-aware distinct orgs: CNRS Laboratory for Photonics and Nanostructures (2014; ROR record withdrawn, successor
  C2N) not mapped to C2N; ams-OSRAM Group (2025) separate from ams AG and ams OSRAM International GmbH; City, University
  of London (inactive record) not mapped to City St George's.
- Type deviation accepted: Argonne / Brookhaven `national_lab` matches the registry typing of Sandia, LBNL, NIST and
  DEVCOM ARL.
- Skips hold: AMS Beijing (expansion not printed), Bell Laboratories, Colleges of Nanoscale Science and Engineering
  (D278 / D934), Cordon Italy (see Q1), CRHEA and CRHEA-CNRS (expansion not printed; the only ROR CRHEA record is a US
  healthcare association).

## Cross-batch

No ROR-id, id or name clash. Shared new ids with identical new_name / ROR / type / country / parent: ANU and Draper
(batch_13), UTFPR (batch_14); batch_15 reuses 3M, AEPONYX, Aragon Photonics Labs, ATLA Lasers, Bright Photonics,
Covesion, Discovery Semiconductors, Eblana Photonics, FBK with the same ids. Joint target org_universite_de_montpellier
is the batch_14 id.

Spec clash (supply_roles): batch_15 sets supply_roles on 7 shared ids that the batch_10 rows leave empty: org_3m
(materials_supplier; instrument_vendor; component_vendor), org_aragon_photonics_labs (instrument_vendor),
org_atla_lasers (equipment_vendor), org_bright_photonics (software_vendor), org_covesion (materials_supplier),
org_discovery_semiconductors (instrument_vendor), org_eblana_photonics (instrument_vendor; component_vendor). The merge
takes the org spec from the first decision row per id, and `batch_10` sorts before `batch_15`, so these roles would be
dropped. Not changed here (the roles rest on batch_15 supply evidence, audited with that batch).

## Open questions

1. Cordon. batch_15 creates a brand-level `org_cordon_electronics` from bundalo2022 p.5 ("assembled at Cordon
   Electronics in Italy"), the same paper whose p.9 affiliation gives batch_10's `org_cordon_electronics_italy`: two orgs
   for one company in one paper. Recommendation: keep one; map "Cordon Electronics Italy" as subsidiary_printed of
   `org_cordon_electronics` (D332 brand-level rule, as "Ericsson Canada"), and then "Cordon Italy" (primiani2019,
   Cornate d'Adda) as subsidiary_printed of the same brand org; otherwise keep the batch_10 org and alias batch_15's
   string to it.
2. supply_roles clash above. Recommendation: after the batch_15 audit, copy its accepted roles onto the 7 batch_10 rows
   (contract: rows creating the same org carry the same spec), or have the merge union supply_roles across rows.
3. "Corning Optical Communications" (lit:sutherland2019, Keller, US) -> org_corning, scope lit. The registry already
   holds the pair (org_corning, "Corning Optical Communications") scoped ofc2026, so the merge skips this row.
   Recommendation: widen the existing alias scope to ofc2026;lit by a registry correction (the curator's note says so).
4. A.V. Rzhanov Institute of Semiconductor Physics SB RAS: ROR 03napcw37 is the same institute (Novosibirsk, ru label
   with the Rzhanov name, acronym ISP SBRAS) but its display is the generic "Institute of Semiconductor Physics".
   Recommendation: keep the printed org without the ROR id (D934 IQA precedent; avoids routing the generic key), revisit
   if the matcher can drop the ROR display route for one org without no_name_match.
5. ams family. Austriamicrosystems AG -> org_ams_ag rests on the ROR alias only; ams-OSRAM Group is a new printed org
   with no relation to ams AG. Recommendation: accept both; list the Austriamicrosystems -> ams AG -> ams-OSRAM rename
   chain for a sourced org_events decision.
6. AEPONYX is named by the ROR display "Active Ethernet Passive Optical Networks Over λ MultipleXing" (D333 / D200),
   which a user will see instead of the brand. Recommendation: accept per D333; if the owner prefers brand names for
   companies, set the name by an override for this id.
7. AFRL type: research_institute (D333 facility rule) while the registry types DEVCOM Army Research Laboratory
   national_lab. Recommendation: keep research_institute (no "National" in the name); align both only if the owner rules
   a type for military labs.
8. Alferov University: printed org; ROR 05ne3s142 Saint Petersburg Academic University (same city) not attached because
   no local source states the rename. Recommendation: keep.
