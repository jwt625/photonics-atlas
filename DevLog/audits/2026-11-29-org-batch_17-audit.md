---
title: Fresh-context audit of org curation batch_17 (round 7, supply vendor requests Photon Spot .. Zygo)
date: 2026-11-29
mode: read-only audit subagent; only this record and the fixes file written; merge_org_curation.py not run; no web access
fixes: data/_staging/org_curation/batch_17/audit_fixes.csv
---

# Audit org batch_17 (2026-11-29)

## Scope and method

- Input `data/_staging/org_curation/batch_17/input.csv` (216 supply vendor request strings) against `batch_17/decisions.csv`
  (226 rows: one per input string, none missing, plus 10 added rows for printed forms; header identical to batch_9).
- The 10 added rows were checked against the cited source text: each string is printed there as written (LeCroy in
  ofc2026:W1I.5; PCB Piezoelectronics in ofc2026:Th2A.59, with the registered-mark sign dropped; PlasmaTherm in eo:multani2025 and
  lit:lukin2019; Shanghai Sanctity Laser Technology Co. in lit:mohanty2020; Swabian in lit:ren2025 and lit:shi2024; Thermo Scientific
  in pk:ectc51846.2026.00119; ThermoFisher in eo:yu2024; ThermoFisher Scientific in eo:suceava2025; Thermoscientific in
  pk:estc60143.2024.10712070; VIGO System in lit:zhou2024).
- All 302 single-quoted evidence snippets were matched by script against the source text (`supply_scan.text_path`, case,
  whitespace, ligature and hyphenation normalized). 296 matched as written. The other 6 matched once the differences were
  allowed for: an elided closing quote in dulkeith2006, x vs the multiplication sign in jongebloed2026, a dropped mu sign in
  li2017a, a page break in qiang2018, and the curator's own bracketed completion in logan2018.
- Every ROR id (38) was looked up in `cache/ror/v2.15-2026-10-20-ror-data.csv`: all exist, and name, country, types, status,
  parent / child and alias fields agree with the rows. No ROR id is already a registry `ror_id`. ROR records whose
  name-key matched a printed-basis org were all listed by script; the "no ROR id" reasons hold (PowerPhotonic, Quantum Design
  and Rigaku have several parentless records; for Sigma-Aldrich no same-key record is active; Sensors, Sentech, SCI and TTI do
  not state that they are the printed maker).
- Registry duplicate search: the name key, with and without spaces, of every printed string and new_name was compared with
  registry names and aliases. The only duplicate is VPI photonics -> `org_vpiphotonics` (fixed, C2).
- supply_roles were recomputed from the request codes with D272 / D312 / D338 and the coordinator ruling of 2026-11-29 (B and
  B1-B6 -> foundry_service, B7 -> none, B8 -> osat). Registry precedent for resist vendors: `org_micro_resist_technology` has
  materials_supplier. The registry has no org with foundry_service, osat or wafer_supplier yet.
- Cross-batch: new ids, names and ROR ids were compared with `batch_10`-`batch_16` decisions and the `batch_14` audit fixes.
  `batch_15` has no decisions file yet, so only its input could be checked.
- Merge behaviour read in `scripts/merge_org_curation.py`: the first new_org row per id, in batch-directory order, sets
  the org spec (name, type, country, parent, supply_roles). Later rows for the same id or ROR are remapped and their fields
  dropped. An existing (org_id, alias) pair is skipped, so a scope cannot be widened from a batch row.
- Privacy: no e-mail, street, building, PO box, room or postal-code text in decisions.csv or audit_fixes.csv. The 5-digit
  hits are source ids and model numbers.

## Counts

| action | rows | ok | changed |
|---|---|---|---|
| new_org | 193 | 187 | 6 (1 of them becomes alias) |
| alias | 24 | 24 | 0 |
| skip | 9 | 9 | 0 |
| total | 226 | 220 | 6 |

After the fixes: 192 new_org rows, 25 alias, 9 skip.

## Changes (audit_fixes.csv)

| # | printed | change | evidence |
|---|---|---|---|
| C1 | Rogue Valley Microdevices | supply_roles wafer_supplier -> foundry_service | Coordinator ruling: B2 is the SiN foundry code, so it maps to foundry_service; wafers carry A codes. The request has B2 only (lit:feldmann2019 p.14 SiN-on-oxide wafer; lit:doolin2015; lit:feldmann2021). |
| C2 | VPI photonics | new_org `org_vpi_photonics` -> alias of registry `org_vpiphotonics` (printed_variant) | The registry already has VPIphotonics (ROR 03tdxj229, DE, created in batch_4). The name keys differ only by a space ("vpi photonics" vs "vpiphotonics"), so the merge would have created a second org. eo:zhou2026 p.3 prints the software maker "VPI photonics". |
| C3 | SATRAX | new_name "SATRAX B.V." -> "SATRAX BV" | Same id `org_satrax` as the three batch_13 header rows, which use "SATRAX BV". The merge keeps batch_13's spec, so the two batches should agree. |
| C4 | X-Celeprint | org_type unknown -> company | Same id `org_x_celeprint` as the batch_14 rows, which use company from the printed legal forms Inc. and Limited (lit:groote2016, lit:loi2019 headers). |
| C5 | University of Western Ontario Nanofabrication Facility | parent empty -> `org_western_university` | The host is named in the string. batch_14 created `org_western_university` (ROR 02grkyz14) with "The University of Western Ontario" as its printed variant. This is the same pattern the batch already uses for the batch_14 parents `org_university_of_minnesota` and `org_university_of_utah`. |
| C6 | SONNET Software | new_name "Sonnet Software" -> "SONNET Software" | name_basis is printed, but the mixed-case form is not printed in any cited text. eo:multani2025 p.18 prints "SONNET Software", and eo:witmer2020 prints only "Sonnet". The key is the same, so the aliases are unchanged. |

## Rows checked and held as written (focus points of the brief)

- B-code roles under the ruling:
  - Radiant Technologies B5 -> foundry_service (lit:lihachev2024 p.7, PZT layer fabricated at Radiant Technologies Inc.).
  - SHIJIA B -> foundry_service (lit:zeng2023 p.6 PLC foundry; lit:wang2025d p.2).
  - VTT B1 -> foundry_service, plus E8 -> materials_supplier.
  - Reichle & De Massari AG B8 -> osat (lit:shi2023 p.3, MT receptacle assembly carried out by R&M).
  - Every B7 facility row has no role.
- Misspelling aliases:
  - Yennista -> `org_yenista_optics` (lit-scoped). lit:deng2019 prints the same TUNICS T100S-HP model that other cached
    texts print with Yenista. Sound.
  - Wavelength Reference -> `org_wavelength_references` (lit-scoped). Both prints are gas cells: lit:rees2020 "Wavelength
    Reference Inc." acetylene cell, and lit:suh2016 H13CN cell "Wavelength References, Inc.". Sound.
  - Transcene / Transence -> `org_transene` (lit- / pk-scoped). Each is one letter from Transene, carries "Inc." and names a
    wet etchant, as Transene does. No cached text prints GE-8148 or Cu Etch 49-1 next to Transene, so the link rests on
    spelling and item kind only. Kept, see Q4.
- ROR edge cases:
  - Spectra-Physics: 02ad9kp97, Austria, is the only Spectra-Physics record (D271 "single active same-key record"); see Q1.
  - Staib: 02vqkgx45, Staib Instruments (US), is the only Staib record. Its full name is printed in eo:deng2026, and the
    short form is printed with the same RHEED item.
  - Silvaco: the only "Silvaco" key record (05bs32x30, GB) has the root 05cd7jh29 as parent, and the root's alias field is
    "Silvaco". The root's ROR predecessor 04n0rvp85 is Tech-X Corporation, not a Silvaco name.
  - Toray: the bare key has the parentless Toray (China) 041zqvj62 besides the children of 029xh1r47, so D271 does not
    resolve it. The curated route to 029xh1r47 (alias field "Toray"; full legal name printed in pk:ectc51846.2026.00424) is
    sound.
  - SPTS: 02pg8gw87 is inactive, with KLA (02rqhpa98) as successor. The vendor is kept as printed and the successor is not
    followed (contract rule 3).
  - Sumitomo Chemical: 03nyxmy82 is the root of the US and GB same-key records. "Sumitomo Chemicals" is a plural variant,
    and no Sumitomo Electric or other Sumitomo org is touched. The bare "Sumitomo" skip holds.
- Brand / time-aware rows:
  - Polatis gets its own org rather than `org_huber_suhner` (Keithley precedent, D338).
  - LeCroy and Teledyne LeCroy are separate orgs.
  - Thermo Scientific is a brand-level org (COORD_RULINGS R21); TFS stays rejected (D278).
  - Research Center Rossendorf is not mapped to HZDR (R14; ROR 01zy2cs03 lists no such former name). See Q6.
  - UCSD Nano3 is not mapped to SDNI (R14).
- Skips: the reasons hold for Piezoelectronics, SENJU, Shanghai Sanctity Laser and VIGO (truncated or never-printed
  forms; their printed forms are created or mapped in the added rows), and for Sumitomo, SRS, TA Company, Teledyne FLIR
  and Vistec.
  - SRS: no cached lit text prints "Stanford Research Systems (SRS)". lit:yan2025 prints "(SRS, SR830)" only, and the key
    is the stimulated-Raman acronym in many texts.
  - TA Company: keep it held (Q8).

## Cross-batch consistency

The merge keeps only the first batch's new_org spec, which drops this batch's supply_roles for 8 orgs. These orgs are
created first in an earlier batch without roles. Coordinator `orgs:` overrides in `config/org_curation_overrides.yaml` are
needed:

| org_id | first spec | batch_17 roles lost |
|---|---|---|
| `org_photon_spot` | batch_13 | instrument_vendor |
| `org_photon_design` | batch_13 | software_vendor (batch_16 also gives software_vendor) |
| `org_satrax` | batch_13 | instrument_vendor |
| `org_solmates` | batch_13 | equipment_vendor |
| `org_trumpf` | batch_13 | equipment_vendor |
| `org_vtt_technical_research_centre_of_finland` | batch_14 | foundry_service;materials_supplier |
| `org_x_celeprint` | batch_14 | equipment_vendor |
| `org_yunnan_university` | batch_14 | none (see Q7) |

Other clashes and links:

- ROR ids and names agree for all 8 shared ids above once C3 and C4 are applied. No other batch creates a batch_17 org under
  another id or ROR id.
- `org_trumpf`: batch_17's note calls "TRUMPF Scientific Lasers" a separately named company. batch_13 actually maps that
  string to `org_trumpf` as subsidiary_printed. The note is inaccurate but changes no data, because batch_13's spec and notes
  are kept.
- batch_16 skips "Lecory" (ofc2026:Th2A.56) and "LecroyLabMaster" (ofc2026:Th1A.6) and recommends aliasing them to the
  batch_17 Teledyne LeCroy org. Both prints are the bare LeCroy brand, so the target should be `org_lecroy` (the added row
  here), not `org_teledyne_lecroy`.
- University of Washington facilities: these may be one facility under different names, and no local source decides it
  (Q3).
  - batch_16 created `org_microfabrication_facility_of_the_university_of_washington` (lit:burla2015).
  - This batch created `org_university_of_washington_microfabrication_nanotechnology_user_facility` (lit:shi2013a) and
    `org_washington_nanofabrication_facility`.
  - All three are kept separate with the same R14 reasoning, so the batches agree with each other.
- batch_15 (no decisions yet) has requests related to orgs here: Henan Shijia Photonics Technology Co., Ltd. (vs SHIJIA /
  Shijia Photons Technology), FLIR (vs the Teledyne FLIR skip, which needs the same `org_flir` scope widening), and
  CST / Dassault CST (vs SIMULIA). Its audit should check these.
- Scope widenings the merge cannot apply from a batch row (existing pair skipped), so they need overrides:
  - `org_shf_communication_technologies` "SHF": eo -> eo;lit (see Q5).
  - `org_toptica_photonics` "Toptica": lit -> lit;eo.
  - `org_flir` "FLIR": pk -> pk;lit.

## Open questions

1. Spectra-Physics country AT: ROR has only the Austrian record 02ad9kp97, with no parent and the brand website. D271
   applied as written gives a brand-level org with country AT. Recommendation: keep the ROR id but empty the country by
   override, unless the coordinator accepts AT. The registry convention for a single national record is to take its
   country (Schott, Santec), so accepting AT is also consistent. Staib Instruments (US record only) is the same case;
   keep it as is.
2. A / A1 wafer_supply -> wafer_supplier: Silicon Quest International (A) and WaferPro (A1, SOI wafer). D272 names only A7
   -> wafer_supplier, and D338 sends A -> materials_supplier. The batch reads the wafer_supply usage role as wafer_supplier.
   Recommendation: accept, and record "A* with usage role wafer_supply -> wafer_supplier" as a D272 extension next to the B
   ruling.
3. University of Washington facility names (cross-batch above). Recommendation: keep the three orgs separate until a
   source states the rename. Record an org_event candidate per R14.
4. Transcene / Transence -> Transene. Recommendation: keep the scoped aliases (one-letter variants, legal form and item kind
   all agree, scope limits the reach). The alternative is to hold both strings until a cached text prints GE-8148 or Cu
   Etch 49-1 with Transene.
5. "SHF" lit scope: lit:hu2023 p.9 expands SHF as "super high frequency" for the same commercial 66 GHz driver. The company
   form is printed in lit:starnault2026 p.10. Recommendation: widen the scope to lit (vendor strings only), and note the
   hu2023 expansion on that supply line.
6. Research Center Rossendorf vs HZDR: ROR 01zy2cs03 lists no former name, and no local source states the rename.
   Recommendation: keep it as a separate printed org (R14) and record an org_event candidate.
7. Yunnan University (C, SPAD chip supplied, lit:ren2025): D312 C -> component_vendor would apply mechanically. The batch
   left it empty, and batch_14's spec wins anyway. Recommendation: leave it empty. A university that supplied one chip is
   a usage fact, not a vendor role.
8. TA Company: probably TA Instruments, but nothing ties it locally. Recommendation: keep it held.
9. Vytran (D5 splicer) -> equipment_vendor, against D272 D -> component_vendor. Recommendation: accept by the item-kind
   analogy of D338 (fusion splicers are tools). Codify "D5 -> equipment_vendor" with the B ruling.
10. TIP (Telecom Infra Project): C -> component_vendor by D312. The item is a TIP whitebox transponder running another
    company's software (ofc2026:M4A.2), and TIP is a project, not a seller. Recommendation: no supply_role, and re-check the
    review line's vendor.
11. Polatis vs `org_huber_suhner`: the registry maps "HUBER+SUHNER Polatis Ltd" (ofc2026:Th4C.2) to Huber+Suhner as a
    subsidiary print, while bare Polatis now gets its own ROR org. Recommendation: accept, and consider moving that
    alias to `org_polatis` (it names the Polatis entity) in a later correction.
