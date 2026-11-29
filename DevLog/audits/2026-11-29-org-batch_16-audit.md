---
title: Fresh-context audit of org curation batch_16 (round 7, supply vendor requests High Finesse .. Photon Kinetics)
date: 2026-11-29
mode: read-only audit subagent; only this record and the fixes file written; merge_org_curation.py not run; no web access
fixes: data/_staging/org_curation/batch_16/audit_fixes.csv
---

# Audit org batch_16 (2026-11-29)

## Scope and method

- Input `data/_staging/org_curation/batch_16/input.csv`: 218 supply vendor requests (lit 114, pk 30, eo 22, mixed
  corpora 52), "MPI" twice (two source groups). `decisions.csv`: 221 rows = 218 + 3 added rows for printed forms of
  gazetteer-only requests.
- Each row read against its request (locators, supply_notes codes, ROR hints). Every `ror_id` looked up in
  `cache/ror/v2.15-2026-10-20-ror-data.csv` (name, country, type, status, relationships, website); D271 same-key
  families listed for every multi-record vendor. Every printed-only new org searched in ROR by legal-suffix-free key
  over display / label / alias / acronym, and by substring for ~140 name words. Registry `organizations.csv` /
  `org_aliases.csv` searched by id, ROR id and name tokens. Alias, parent and cross-batch ids resolved against the
  registry and `batch_10`-`batch_17` decisions / audit fixes; the batch_12 / 13 / 17 audit records read for clashes.
- Source text re-read (via `photonics_atlas.supply_scan.text_path`) for the doubtful rows: Holoeye, Kayaku,
  PANalytical, Okamoto, Merck, MICROTECH, Mitsui, MPI, NTT Electronics, Lumerical, PhoeniX, Le Verre Fluoré, Luna,
  M Squared / M2, Lake Shore, IntelliEPI, NRL, the Tohoku MNC, the 17 facility strings, the B / B8 service strings,
  NAsPIII/V, NTC-UPV, OIF, OpSIS, LeCroy prints, country prints (NKT, Optec, IR Associates, Photon Kinetics, Koshin,
  J-KEM, IZMO, Joongwoo).
- `supply_roles` re-derived with the coordinator ruling: B and B1-B6 -> foundry_service; B7 -> none; B8 -> osat;
  A nodes -> wafer_supplier (A1-A3, A6, A7, wafer items under top-level A) or materials_supplier (A4, A5).
- Privacy: decisions and fixes grepped for e-mail, street, road, avenue, box, room, building and 5-6 digit codes. Only
  source ids and a product number hit; no address text. Evidence quotes carry organization, city and country only.

## Counts

| action (curator) | rows | ok | changed |
|---|---|---|---|
| new_org | 195 | 172 | 23 (22 fix rows; one fix row covers both "MPI" rows) |
| alias | 11 | 10 | 1 |
| skip | 15 | 13 | 2 |
| total | 221 | 195 | 26 |

After the fixes: new_org 196, alias 12, skip 13. Distinct new-org ids 174 -> 175 (ROR 43 -> 45, printed 131 -> 130),
11 of them shared with batch_12 / batch_13 ids that the merge unifies.

Added rows (all printed as cited): "Kayaku Advanced Materials" (lit:nelan2022b p.7 'Kayaku Advanced Materials, Inc',
lit:zhang2025g p.7, pk:ectc51846.2026.00199 p.4), "PANalytical" (eo:falcone2026 p.8 'PANalytical X'Pert PRO MRD',
eo:suceava2025 p.8 'Panalytical Empyrean'), "Okamoto Machine Tools" (pk:001c.147098 p.3 'Okamoto Machine Tools Co.,
Ltd.'). The matching gazetteer-form skips (Kayaku, Malvern Panalytical, Okamoto) hold (D311: only printed forms are
aliases).

## Changes (audit_fixes.csv, 25 rows)

Org choice / target (5)

1. "HOLOEYE": ROR 02vj4kn98 Holoeye Photonics (DE) dropped; now printed org `org_holoeye` "HOLOEYE" (unknown type, no
   country, instrument_vendor). Neither source names the company (ofc2026:W2A.21 'PLUTO-2, HOLOEYE'; lit:fontaine2019
   p.3 'Holoeye PLUTO-II'), and no cached text prints "Holoeye Photonics". The curated route rests on an unsourced
   attribution of the PLUTO SLM to the German record. The only same-key record, 00wfb0t96 Holoeye (United States)
   (alias 'HOLOEYE Systems, Inc'), is a national systems record, so it is not attached either. This matches how the
   batch treats the Kurt J. Lesker (GB) and Merck (SG) records. See Q1.
2. "Lumerical Solution" (lit:virot2017 p.3 'Lumerical Solution, Inc.'): alias `org_lumerical` -> the batch_12 org
   `org_lumerical_solutions` (ROR 035gbh774 Lumerical Solutions (Canada)), with software_vendor. Nothing sourced says
   Lumerical Solutions was renamed to Lumerical Inc. (D273 / D312 keep the two apart). Also, `norm_key` gives
   'lumerical solution' for both this print and batch_12's 'Lumerical Solution Inc.', so leaving it would put one key
   on two orgs. The batch_12 audit (Q1) recommends the same change.
3. "La Verre Fluor´e" (lit:hwang2023 p.10, zinc fluoride glass fibre): `org_la_verre_fluore` -> the batch_12 org
   `org_le_verre_fluore` ("Le Verre Fluoré", FR from the lit:anelli2024 p.1 footnote, Bruz). anelli2024 shows that
   company makes the fluoride glass fibres. "La" is a misprint, so the print stays as a printed_variant (the Mitsutoyo
   / J. A. Wollan pattern of this batch). component_vendor is kept. Matches the batch_12 audit Q2.
4-5. "PhoeniX" (lit-scoped short_name) and "Phoenix B.V." (legal_name, now lit-scoped): `org_phoenix` ("Phoenix
   B.V.", printed) -> the batch_13 org `org_phoenix_software` (ROR 00epmfe95 PhoeniX Software, NL), with
   software_vendor. ROR gives phoenixbv.com as that record's website, and lit:vazquezcordova2014 ref. 26 and
   lit:agazzi2010 ref. 28 cite the same site for the FieldDesigner software. The curator's note "batch_13 uses
   org_phoenix" was false: the merge would have made two orgs (batch_13 audit clash 1).

Missed ROR record (1)

6. "Mitsui–Kinzoku" (pk:ectc51846.2026.00194 p.3 'Mitsui–Kinzoku HRDP'): printed org -> `org_mitsui_mining_and_smelting`
   from ROR 027kpf759 Mitsui Mining & Smelting (JP, company, active, ROR alias 'Mitsui Kinzoku'). This is the same
   ROR-alias route as Nitto Denko / IntelliEPI. The en dash makes the key 'mitsuikinzoku', so the print is a curated
   printed_variant (MenloSystems pattern, D273). No parent (the ROR parent 01qw4g764 Mitsui is not in the registry).
   wafer_supplier is kept (A7).

Parents (2)

7. "Micro and Nano Characterisation Facility" (lit:rawat2023 p.10 'MNCF ... at CeNSE, IISc'): parent empty ->
   `org_indian_institute_of_science_bangalore` (batch_11, ROR 04dese585, acronym IISc). This is the same pattern as the
   RMIT parent of MNRF in this batch.
8. "Multi-Foton" (lit:cezar2024 p.4 'Multi-Foton facility of UTFPR in Curitiba'): parent empty ->
   `org_universidade_tecnologica_federal_do_parana` (batch_10 / batch_14, ROR 002v2kq79, acronym UTFPR). The curator's
   "not a round-7 request" was wrong.

Skip -> alias (2)

9. "Lecory" (ofc2026:Th2A.56 'Lecory, SDA 820Zi-A') -> `org_lecroy` printed_variant, ofc2026-scoped.
   ofc2026:W1I.5 prints the same model as 'LeCroy, SDA 820Zi-A'.
10. "LecroyLabMaster" (ofc2026:Th1A.6) -> `org_lecroy` printed_variant, ofc2026-scoped. The brand is printed in the
    run-together string, and eo:chen2022 prints 'Lecroy Labmaster 10Zi'. The target is the batch_17 brand-level org,
    not `org_teledyne_lecroy` (owner not printed), as the batch_17 audit recommends.

supply_roles from the coordinator ruling (11)

11-19. foundry_service: IOPTEE (B3, lithography service), Isu-Petasys (B, optical PCB manufacture), Molex and OCP Asia
    (B, 'chip fabrication support'), Noel Technologies (B2, 'CMOS foundry'), OEM Group (B5, 'foundry services'), OpSIS
    and "Optoelectronic Systems Integration in Silicon" (B6, both rows of one org), Nanophotonics Technology Center.
    The NTC role comes from the B1 line of its NTC-UPV alias row: lit:zanzi2019 p.7 'a flexible small-scale pilot
    foundry (NTC-UPV)'. The B7 line adds nothing. The curator had left all of these empty ("no D272 role mapping for
    B").
20-21. osat: IZMO Microsystems (B8, electrical packaging), Joongwoo M-tech (B8, TGV process). The 17 B7 facility orgs
    correctly carry no role.

Provenance (3)

22. "Merck": origin eo;lit -> lit. The evidence is reduced to lit:zhang2025g p.7 'MDA-98-1602, Merck'. eo:taghavi2024
    p.13 and lit:du2018 p.13 print MicroChemicals, not Merck, and the curator's own note excludes them.
23. "MICROTECH": origin lit;pk -> pk, and the lit:atabaki2010 line is dropped. That paper prints 'Microtech Inc.', an
    RF probe maker that the note itself excludes.
24. "MPI" (both rows): row 1 origin eo;lit -> eo;lit;pk, so the two rows that create `org_mpi` are identical.

Notes only (1)

25. "NAsPIII∕V": `norm_key` with the division slash is 'naspiiiv', not 'naspiii v', so the sentence "same key (no alias
    row)" was wrong. The merge does write this print as a printed_variant alias (alias_type was already set), so the
    data are unchanged.

## Checked and kept (the points the coordinator named, plus selected rows)

- iXblue: ROR 00cjejy66 iXBlue (FR) is `inactive` (successor 01sh68675 Exail). Attaching the record of the printed
  company is right (contract rule 3: Exail is a separate org). The merge sets status `unknown` for a non-active record.
  Photline prints are not routed here (batch_13 creates `org_photline_technologies`).
- ROR-alias routes, each the printed form = a ROR alias of the record:
  - Tohoku: 03r1fag83 "Smart System Super Integration Research Center, Tohoku University" (facility; aliases
    'Micro/Nano-Machining Research and Education Center', 'MNC'; only parent Tohoku University = `org_tohoku_university`).
    The print is in pk:ectc51846.2026.00208 p.7 and 00424 p.6.
  - Nitto: 01kq4az79, alias 'Nitto Denko'; root of the US record.
  - NRL: 04d23a975, alias 'Naval Research Laboratory'; the same id, name and type as batches 12 / 13 / 14. The facility
    ROR type maps to research_institute (D333).
  - IntelliEPI: 01fz30h98, alias 'Intelligent Epitaxy Technology'; lit:hsu2025 prints '(Intelligent Epitaxy Technology
    Inc.)'.
- NTT Electronics -> `org_ntt_innovative_devices` (former-name alias) is right:
  - The registry org carries ROR 04ww4v994 NTT Innovative Devices Corporation, whose aliases are 'NTT Electronics' /
    'NTT Electronics Corporation' (ja NTTエレクトロニクス株式会社). It is one record, i.e. a renamed entity (round-7
    brief).
  - The registry `founded_on` 1982 predates the new name.
  - The clash with batch_12's `org_ntt_electronics` is resolved by batch_12 audit fix 1.
  - The lit:watanabe2013 NTT-AT line grouped under this request is NTT Advanced Technology (ROR 00fmedr36) and is not
    routed.
- Curated short forms, all scoped and printed with the company's products:
  - Lake Shore / Lakeshore: eo;lit; eo:hsu2024 'Lake Shore M91 FastHall', lit:wu2025b 'Lakeshore 336'; ROR 03fd07264.
  - M Squared (lit) and M2 (eo;lit): every print is the SolsTiS Ti:Sapphire laser (lit:yang2024c, lit:lu2018,
    eo:renaud2023, lit:nie2019, lit:liu2018b); ROR 05f4w0r25.
  - LUNA Technology (lit): kept, see Q5.
  - Lumerical Solution: changed (fix 2).
- D271 families verified in ROR (root active, parentless or with another-key parent, parent of every other active
  same-key record): Horiba JP, JEOL JP, Nikon JP, Olympus JP, ID Quantique CH, Lam Research US, Nitto JP, National
  Instruments US (its only parent, Emerson, has another key), Leica Microsystems DE (the GB / CH records withdrawn),
  Nortel CA (US / GB withdrawn). Single-record vendors: every other ROR id exists with the stated name, country,
  type and status.
- "No exact ROR record" claims hold for every printed-only org except Mitsui (fix 6). The not-attached same-key
  records are reasoned: Logitech CH (peripherals), Nicolet CZ, Ophir Corporation US, Janis Ltd. JP, Mentor Graphics
  US / GB (both inactive, parentless), Merck SG, Kurt J. Lesker GB (Q2). The different-key records are reasoned too:
  IMRA America, ORC Manufacturing, Okamoto Machine Tool Works, Optiwave Systems, Optech, Molex LLC JP. No registry org
  already covers any new org.
- Facility orgs: every host is printed in the cited acknowledgement (Rochester x2, Tohoku, MESA+, RMIT, UW, NTU,
  Swinburne, UPV, UC Davis, NRL, ANFF, Arizona, Aalto). The parent ids exist in the registry or in a round-7 batch.
- Countries are printed in the cited text: J-KEM SE, IZMO IN, Joongwoo KR, Koshin JP, Luster CN, Mahr DE, MICROTECH IT,
  NAsPIII/V DE (lit:feng2024 p.1 header), NKT DK (lit:karunakaran2024 p.1), Novoptel DE, Optec BE, OtaNano FI, IR
  Associates US, Photon Kinetics US, NTC ES. Noel Technologies stays empty ('Campbell, CA'; D934 rule).
- Skips that hold: JDS, KLayout, Mitsubishi, MUSASHI, Nano Research Facility, Nanoscience Institute (needs the 'at NRL'
  host), NMC, NNfC (the NNFC acronym belongs to KR 05k1va520 and is a batch_12 header string), NTT-ATN, Perking Elmer.

## Cross-batch consistency

- Resolved by the fixes above: Lumerical (batch_12), Le Verre Fluoré (batch_12), PhoeniX (batch_13), LeCroy target
  (batch_17). NTT Electronics was resolved by batch_12 audit fix 1.
- These ids match the other batch on name, ROR id, type and country: `org_nanoscribe`, `org_naspiii_v`,
  `org_nkt_photonics`, `org_nortel`, `org_novoptel`, `org_oewaves` (batch_12); `org_photon_design` (batch_13 /
  batch_17); `org_united_states_naval_research_laboratory` (batch_12 / 13 / 14).
- Merge hazard. `merge_org_curation.py` keeps the first new_org spec in batch-directory order, and batch_12 / batch_13
  sort before batch_16. So the lit-header rows (no supply_roles, origin lit) win for all 11 shared ids. The batch_16
  supply_roles and the eo / pk / ofc2026 origins are dropped (batch_13 audit makes the same point). See Q3.
- Parents that depend on other batches:
  - `org_rmit_university` (b13), `org_university_of_arizona` (b13 / b14), `org_indian_institute_of_science_bangalore`
    (b11), `org_universidade_tecnologica_federal_do_parana` (b10 / b14), `org_united_states_naval_research_laboratory`
    (b12-14).
  - `org_australian_national_fabrication_facility` comes from a batch_15 request with ROR 04ypnrn45, but batch_15 has
    no decisions yet. If batch_15 uses another id, the merge drops the OptoFab parent with a log event.
- UW facilities: `org_microfabrication_facility_of_the_university_of_washington` is kept separate from the two batch_17
  UW facility orgs. Both batches reason the same way (no local source states a rename; batch_17 audit Q3).

## Open questions

1. Holoeye (fix 1): should a printed-only `org_holoeye` stand until a cached source names the PLUTO maker?
   Recommendation: yes. Attach 02vj4kn98 only when a source prints "Holoeye Photonics" with an SLM.
2. Kurt J. Lesker: ROR 04jrey505 "Kurt J. Lesker (United Kingdom)" is the only same-key active record, and its website
   lesker.com is the brand site. Read literally, D271 ("a single active same-key record is used directly") would attach
   it, with country GB. The curator did not attach it (national disambiguator). Recommendation: keep it unattached and
   state the rule in D271: a single same-key record whose display carries a country disambiguator, and whose brand
   country is not printed, is not attached. That covers Holoeye US, Merck SG and Molex JP as well.
3. Supply roles lost at the merge for shared ids. Recommendation: `config/org_curation_overrides.yaml` `orgs:` entries
   with the batch_16 supply_roles and the origin union:
   - org_nanoscribe: materials_supplier;equipment_vendor
   - org_naspiii_v: wafer_supplier
   - instrument_vendor: org_nkt_photonics, org_nortel, org_novoptel, org_oewaves
   - software_vendor: org_photon_design, org_lumerical_solutions, org_phoenix_software
   - org_le_verre_fluore: component_vendor
4. NRL supply role: component_vendor follows mechanically from D272 (C line: 'Naval Research Laboratory for providing a
   MWQ SA', lit:kim2004 / kim2005). That is a sample from a government lab, a D291 usage fact. Recommendation: keep the
   usage row and give the org no supply role (leave it out of the Q3 override).
5. "LUNA Technology" (lit:zhang2019c) and the grouped "Luna Technologies" prints (lit:li2017a) map to Luna Innovations
   (lit-scoped) through the OVA 5000 product line, which is also printed under 'Luna' and 'Luna Innovations'. The name
   relation itself is not stated. Recommendation: keep (scoped, product-line evidence). Revisit if an event source
   shows a separate company.
6. Optelligent: the B8 line ofc2026:M1E.4 ('optically packaged and wirebonded at Optelligent') gives osat under the
   ruling. The org already exists (D934, registered only), and alias rows cannot add roles. Recommendation: an `orgs:`
   override `supply_roles: osat` if the ruling applies to existing orgs.
7. NTC foundry_service (fix 19): the org is a university centre typed facility, and the role rests on zanzi2019's 'pilot
   foundry (NTC-UPV)'. Recommendation: keep.
8. "OCP Asia, MOLEX" (lit:yen2020 p.8) may name one org with its host. The curator made two printed orgs, each now
   foundry_service. Recommendation: keep both, with no parent (the relation is not stated).
