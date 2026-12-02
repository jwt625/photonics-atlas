---
title: Fresh-context audit of org curation batch_20 (lit header strings, owner list day 216-217, supply lit_27 / lit_28 vendors, fix_facility_sweep3 missing facility / fab orgs, component_targets)
date: 2026-12-01
mode: read-only audit subagent; input.csv / decisions.csv / component_targets.csv not modified; real merge not run. Fixes applied to a scratchpad copy of batch_20 only; merge_org_curation.py run as a dry run (STAGING and the log dir redirected to the scratchpad) and as a simulated write into a scratchpad copy of data/registry, then validate() on that copy
fixes: data/_staging/org_curation/batch_20/audit_fixes.csv
verdict: GO with the 49 audit_fixes.csv lines applied (3 decision rows, 46 component_targets lines)
---

# Audit org batch_20 (2026-12-01)

Rules used: `data/_staging/org_curation/INSTRUCTIONS.md` (rules 1-9, optional columns of `scripts/merge_org_curation.py`),
DevLog-007 D847 / D849 / D852 / D866 (and D853, D877, D879, D585, D611, D802, D815, D519, D544, D440), DevLog-001 D201 /
D271-D274 / D311 / D312 / D331 / D333 / D335 / D338, DevLog-002 D80 / D82 / D84, Contract v7 and rule 12 of the
pic-component-distill skill. Formats as `2026-11-29-org-batch_19-audit.md` and `batch_19/audit_fixes.csv`.

## Method

- Structure: 94 input rows -> 89 decision rows (one row each for the merged Inha, POSTECH, Raycan, Exalos, PARC inputs);
  every input `printed` present, none extra; 61 new orgs / 22 aliases / 6 skips as stated.
- Registry: every new name / printed key checked against `organizations.csv` names and `org_aliases.csv` aliases
  (`norm_key`), every ROR id against registry ror_ids, plus a keyword search per org (OFS / Fitel, Bosch, PARC / Xerox,
  InnoLight, Spectrum, SET, Maryland, MESA / Sandia, C2N, NNFC / CeNSE, ShanghaiTech, Westlake, Surrey, SUSS, Disco and
  others). Only collision: `Spectrum` (key of org_spectrum, which is no_name_match with an ofc2026-scoped alias, so no
  unification; see Q2). All parents and alias targets exist; no ROR id already in the registry.
- ROR: all 24 ROR ids read from `cache/ror/v2.15-2026-10-20-ror-data.csv` (display, labels, aliases, acronyms, country,
  place, types, status, relationships); also the withheld records 05eqt7s39, 02se0t636, 034fqtg16, 00fj10541, 02q9pw720,
  01mjqhh60, 05s8x7560.
- Evidence: every quoted sentence of the 89 decision rows and of all 42 component_targets papers found in
  `references/<id>/text.md` at the cited page (176 / 176 targets covered at the quote level, i.e. more than the 40
  required). Mechanical check of all 176 targets against `components.csv`: every component exists, every "set (field
  empty)" field is empty, every "append to X" matches the current field, no duplicate (component, field), no target
  already present. Per paper, the untargeted rows were listed to find misses.
- Supply resolution read in `scripts/build_supply_staging.py` (lines resolve with `m.match(vendor_printed, corpus)`).
- Privacy: decisions / component_targets / audit_fixes grep for '@', street words and 5-6 digit codes: hits are facility
  names (Super-Clean-Room), a DOI fragment and a catalog number only. No e-mail, street, building, PO box or postal code
  copied into this audit or the fixes (several cited headers print postal lines; not copied).

## Counts

| Group | Rows | ok | fix |
|---|---|---|---|
| Lit header strings (BAE ... hQphotonics; aliases and ROR / printed orgs) | 22 | 21 | 1 (OFS) |
| Owner list day 216-217 aliases (Disco, PARC, MIT-LL ML, AIST Super-Clean-Room, Discovery) | 5 | 5 | 0 |
| Supply lit_27 / lit_28 vendor requests (incl. 3 skips) | 22 | 22 | 0 |
| fix_facility_sweep3 facility / fab orgs (incl. 3 skips) | 29 | 27 | 2 (MESA, Maryland Nanocenter) |
| Historical fab orgs (GE, Thomson-CSF, WE ERC, NELC, RADC) | 5 | 5 | 0 |
| Alias gaps (TIA SCR x3, Albany, IBM MRL, imec Xplore) | 6 | 6 | 0 |
| Decisions total | 89 | 86 | 3 |
| component_targets (176 rows, 42 papers) | 176 | 132 | 44 rows changed + 2 missed rows added = 46 lines |

After the fixes: decisions 58 new orgs / 25 aliases / 6 skips; component_targets 141 rows (37 dropped, 1 moved to
fab, 6 retargeted, 2 added).

## Findings per decision group

### Lit header strings (22)

- ok: BAE Systems Advanced Technologies -> org_bae_systems unit_printed (langrock2006 p.1, Washington); British Telecom
  Research Laboratories -> org_bt_research (walker1990 p.1, Ipswich; ROR alias "British Telecom Research Labs"); DEVCOM
  U.S. Army Research Laboratory (isichenko2023a p.1, Adelphi); "Institute of Semiconductors, CAS" (fang2011a p.1, Beijing);
  Ludwig-Maximilian University (picque2019 p.1, soft-hyphen print, Munich); TU Eindhoven (barbarin2004 p.1, COBRA);
  XIOPM "Chinese Academy of Science" (kues2017 p.1).
- ok, exact ROR records (display, country, type match; education -> university, facility -> research_institute per D333;
  parents empty where the ROR parent is not in the registry): Bilkent 02vh8a032, Inha 01easw929 (fab statement kim2015a
  p.4), Lehigh 012afjb06, NII 04ksd4g47, ORNL 01qz5mb56, PARC 0529fxt39 (acronym PARC shared by three ROR records, so the
  "PARC" alias is lit-scoped), POSTECH 04xysgw12, Texas Tech 0405mnx93 (other same-name records withdrawn), Palermo
  044k9ta02 (IT, header country picks it over the Buenos Aires record), Sussex 00ayhx656, Hqphotonics 04vda4c44 (same key
  as "hQphotonics Inc.").
- ok: Bosch LLC -> new org_robert_bosch from 01fe0jt45 (D271: active, parentless, parent of all 13 "Robert Bosch
  (<country>)" records incl. 02venad53 US); the ROR alias "Bosch" sits on the US / India / Taiwan records, not on
  01fe0jt45 as the evidence text says (wording only, no effect); the paper's "Robert Bosch LLC" (p.8) gives the key;
  "Bosch LLC" lit-scoped subsidiary_printed (bare "bosch" key).
- ok: Institute for Microelectronics Technology (novoselov2004 p.1, Chernogolovka) printed, research_institute, RU;
  ROR 034fqtg16 (longer name with "and High Purity Materials") correctly withheld (D934).
- ok: Verizon Laboratories printed, industrial_lab (Hewlett Packard Labs / Fujitsu Laboratories / Oracle Labs
  precedent), parent org_verizon, country empty (the place is only in a biography).
- **fix 1, OFS**: see Q1. Alias of org_ofs_fitel instead of a second org.

### Owner list aliases (5): all ok

Disco Hi-Tec America, Inc. -> org_disco subsidiary_printed (jankowski2021 p.7 "Facet preparation was done by");
MIT-LL's Microelectronics Laboratory -> org_mit_lincoln_laboratory unit_printed (soraceagaskar2019 p.2; D877); Super-Clean-Room
at AIST Tsukuba west -> org_tia_super_clean_room (baba2013 p.4; D879); Discovery Semiconductor (fortier2011 / kharas2020 /
taddei2019, D881) -> org_discovery_semiconductors; PARC lit-scoped abbreviation.

### Supply vendor requests (22): all ok

All quotes found at the cited pages. D273 printed orgs (type unknown without a legal suffix, no country unless printed):
Raycan, Design Workshop Technologies, FiberControl, Navitar, OptoElectronics Components, Chemtronics, Marki Microwave
(lower-case "microwave" print, same key), Midwest Microwave, Perkin Elmer (05s8x7560 "PerkinElmer" has another key;
batch_16 precedent), SCONTEL (RU as printed), Smart Equipment Technology (Q3), InnoLight and Spectrum (Q2, no_name_match).
D271 ROR orgs: Exalos 03fpb6q62, QPS Photronics 03pty3341, Umicore 00zwdnt53 (parent of the DE / US records),
ColdQuanta 049ykdj13 (ROR alias / label "ColdQuanta"; Infleqtion is the same record's DBA name, D912). Supply roles per
D272 / D312 / D847 (C -> component_vendor, H -> instrument_vendor, G / F -> equipment_vendor, J -> software_vendor,
E -> materials_supplier, A -> wafer_supplier). Freescale -> org_freescale_semiconductor short_name (li2012a p.4). Skips
ok: SET (gazetteer form, not printed in dangel2015, D311), Institute of Photonic Technology (li2013c p.9; 02se0t636 is
"Leibniz Institute of Photonic Technology"; no cached print of the full name; Athens rule), University of Maryland
Nanocenter (scanner truncation; the review line should carry the explicit org id).

### fix_facility_sweep3 orgs (29)

- ok: C2N micro nanotechnologies platforms (facility, parent C2N) with the French "Plateforme de Micro-Nano-Technologie/C2N"
  as native_name alias: the 2018-2019 French prints and the 2023-2026 English prints both name the platform "partially
  funded by" / "supported by" the Conseil General de l'Essonne / General Council of Essonne, which ties the two forms.
- ok: RENATECH (ROR 01grrhm91, type other; support-network acknowledgement only, no component role, D80c).
- ok: Boulder Microfabrication Facility (parent NIST); Lincoln Laboratory Microelectronic Laboratory unit_printed of MIT
  LL (ros2022 p.13); NNfC (Q5); USTC Center for Micro and Nanoscale Research and Fabrication; Core Facility Platform of
  Electronics of ShanghaiTech University; ShanghaiTech Quantum Device Lab; Service Center for Physical Sciences at
  Westlake University; Nano-Processing Facility (no_name_match, the ", AIST" print as alias); C2MI (ROR 054q94y45, type
  facility kept, D440); CNR-IMM (ROR 05vk2g845, parent org_national_research_council = the only ROR parent); University of
  Surrey Ion Beam Centre (parent org_university_of_surrey; 00fj10541 UK National Ion Beam Centre withheld); SiEPICfab
  Consortium (consortium, MPW access) with "SiEPICfab" abbreviation; Simon Fraser University (ROR 0213rcc28) and 4D Labs;
  Peter Brojde Laboratory (no parent: host not printed with the lab); Europractice (unknown, MPW access, D398 / D544);
  SUSS Micro-Optics -> ROR 0275t9a95 Suss Microoptics (de label "SUSS MicroOptics" = gradkowski2023 ref. [16]; kept apart
  from SUSS MicroTec); InPhenix Inc. (company from "Inc."); PhotonX (printed vendor, white2024 p.15; stays registered,
  but its only component target is dropped, see line 37).
- ok with a note: Henry Royce Institute typed research_institute although the ROR type is education (registry map:
  education -> university). Rule 5 allows the name's word "Institute"; the record is not a degree-granting university.
  After the fixes it has no component role (zhang2025g target dropped).
- ok: skips Varian Semiconductor (unit of Applied Materials, rows already carry org_applied_materials; a Varian org
  would be the pre-acquisition company), ACMAL (characterization laboratory only, no facility role). Michigan Tech MFF:
  see open question 1.
- **fix 2, MESA facility**: alias unit_printed of org_sandia_national_laboratories, no new org, no facility role
  (see Q8, jones2013). The prints describe Sandia's own CMOS production / foundry line: jones2013 p.4 "within the CMOS
  foundry at Sandia National Laboratories' MESA facility", stanfield2019 p.8 "Sandia National Labs' low-volume CMOS
  production facility, MESA", zhou2023a p.9 "MESA CMOS production and research facilities", wang2016 p.4 a multi-project
  run at MESA. Same category as MIT-LL's Microelectronics Laboratory (D877, "not a facility, alias") and IBM Microelectronics
  Research Laboratory (alias of IBM Watson, this batch). The two earlier audits disagreed (lit_20 audit 2026-10-29 asked for a
  MESA facility on wang2016; lit_58 audit 2026-10-30 ruled no facility role and the merged jones2013 / boynton2020 notes say
  so); no coordinator decision settled it. The curator's facility reading was also applied inconsistently: stanfield2019
  (8 Sandia-fab rows, "production facility, MESA") and boynton2020 (6 rows, "Sandia MESA complex") were not targeted.
- **fix 3, Maryland Nanocenter**: alias short_name of the batch_19 org
  org_university_of_maryland_nanocenter_fabrication_laboratory (Q4).

### Historical fab orgs (5): all ok as orgs

GE from ROR 013msgt25 (brand-level, est 1892, 1962 print in the lineage); Thomson-CSF printed (withdrawn ROR 01mjqhh60 not
used; not Thales); Western Electric Engineering Research Center printed (research_institute, D335); Naval Electronics
Laboratory Center from inactive ROR 01nejhz12 (D849 Rennes 1 precedent); Rome Air Development Center printed (02q9pw720
"Rome Laboratory" lists no such name). Component roles: see below (martin1975 dropped).

### Alias gaps (6): all ok

TIA SCR (matsumoto2018 p.6; hatori2014 "TIA-SCR" same key), TIA Super Cleanroom (konoike2020 p.1), AIST SCR (konoike2020
p.3 expands SCR on p.1; konoike2022 p.6), Albany Nanotech Complex (hossain2026 p.1), IBM Microelectronics Research
Laboratory -> org_ibm_watson (campenhout2009 places the MRL in the Watson Research Center), imec Xplore lab.

## component_targets (176 rows, 42 papers)

ok (132 rows): jankowski2021 Disco (2; facet preparation is a fabrication step by a named company), kittlaus2016 POSTECH
(3; "E.A.K. and H.S. fabricated", H.S. at Pohang, D80b two-org fabricators), zhang2019i Raycan (1, purchased VCSEL),
kim2015a Inha (11; "We have fabricated ... at the National Nanofab Center", all authors Inha), siddharth2022 Exalos (2,
"provided by Exalos AG") and PARC (1, Q8), C2N platform (39 rows in liu2018, oser2019, gonzalezandrade2019 "performed at";
cabo2024, korcek2023, lucia2026 "done / performed within"), chiles2017 Boulder (8, "prototyped at"), xie2022 (6, facility
role ok, id retargeted by Q4), rawat2023 NNfC (6, "for the facility support", design rows correctly left out), cheng2024
USTC (2, "partially carried out at"), chang2026a (4, "device fabrication and characterization support"), li2026 (7, Q8),
sun2025 QDL (3, "fabricated at"; design row left out), sun2026a (4, "support in providing facilities"), shoji2010 (5,
borderline: "supported ... by IBEC Innovation Platform at the Nano-Processing Facility, AIST" names the facility; D80c
named facility, kept with note), barazani2023 C2MI (1, D440), liu2022 Surrey (6, "performed via facilities at"; passive
edge-coupler chip correctly left out), chowdhury2024 SiEPICfab (1, "multi-project run via SiEPICfab", D398) and 4D Labs
(2, "technical support ... to conduct the fabrication and assembly process flow"), dana2024 Brojde (5, "fabricated ... at"),
Europractice desmet2020 (1, "fabricated via the Europractice MPW fabrication service"), ribeiro2016 (4, "through the
Europractice MPW service"; Ti-heater row fab Ghent only, correctly out), velha2016 (6, Q8), gradkowski2023 SUSS (1,
purchased lens), starnault2024 InPhenix (2, "SOAs are from InPhenix"), holonyak1962 GE (1, borderline: "Most of our diodes
have been fabricated on ... GaAsP prepared by the ... procedure we have previously described", own-process wording D84a,
both authors GE; note as borderline), papuchon1975 Thomson-CSF (1, "We report the realization", D971 smit1988), miller1978
WE ERC (1, "developed and produced by C. M. Schroeder at"), soref1986 RADC (2, first-person "we developed mechanical
polishing", "We utilized a plasma etch machine", all authors RADC).

Fixes (46 lines, audit_fixes.csv `fix_target` = component_targets.csv):

| # | Rows | Op | Reason |
|---|---|---|---|
| 4-15 | jung2021, 12 rows, Boulder facility | drop | p.8 "The authors thank ... Jeff Chiles and the Boulder Microfabrication Facility": bare thanks with no stated use (D802 suh2018, D815 li2012, D611; the fix_facility_sweep3 BATCH_REPORT item 3 says the same). D585 (2026-11-15) had listed the org as a jung2021 facility; D802 / D815 are the later rule. Rewrite the row note |
| 16-36 | MESA, 21 rows (gehl2017 7, wang2016 4, zhou2023a 4, jones2013 6) | drop | fix 2: Sandia's own production line, fab Sandia already set; rebase the stale "MESA facility not in the registry" notes |
| 37 | white2024 dfb_laser_chip_free_running | drop | the row's values (p.11-12, Fig. 4) are the UCSB-provided laser chip (p.17 contributions); PhotonX is named only in the separate Methods frequency-splitting setup (p.15); the identity is not stated |
| 38 | zhang2025g lc_metasurface_phase_modulator | drop | access-scheme acknowledgement ("supported by the Henry Royce Institute ... through the Equipment Access Scheme enabling access to the ... EBL System at Cambridge"): program, D80c / D83e; the tool's place is Cambridge, not a named facility of the Institute |
| 39-40 | martin1975, 2 rows, NELC fab | drop | passive "fabricated", single author at NELC, staff thanks without an org: affiliation only (D80b, D543); no own-work wording (D971) |
| 41 | denicola2013 ridge_wg | move facility -> fab (append to org_oclaro) | "The ion implantation was performed at the 1.7 MV Tandetron accelerator of CNR-IMM Laboratory in Bologna" (p.2): stated place of a fabrication step at a research institute with two co-authors (D448 per-step fab), not a shared facility |
| 42-47 | xie2022, 6 rows | retarget org_maryland_nanocenter -> org_university_of_maryland_nanocenter_fabrication_laboratory | Q4 |
| 48-49 | chiles2017 xtalk_p1p2_dw80, xtalk_p1p3 | add facility Boulder Microfabrication Facility | missed: same chip and D851 back-fill as the targeted xtalk_p1p2_dw0; "prototyped at the Boulder Microfabrication Facility at NIST" (p.4 Sec. II) covers all fabricated rows |

Line numbers are data rows of audit_fixes.csv (header excluded). Lines 1-3 are the decision fixes (OFS, MESA, Maryland
Nanocenter): full replacement rows keyed by `printed`, in the batch_19 columns. The file adds five trailing columns for the
component_targets lines: `fix_target` (decisions.csv | component_targets.csv), `component_id`, `field`, `ct_op` (drop |
move_field | retarget | add) and `ct_org_id`; on those lines only `evidence` and `notes` of the decision columns are
filled.

## Answers to the curator questions

1. **OFS (ROR 03c0wvm84) vs org_ofs_fitel**: one company, so alias, not a second org. The corpus ties them: jung2018 p.3
   "two-mode group fiber (OFS Fitel Denmark)" and li2013c p.9 "from OFS Denmark" print the same Danish fiber maker with and
   without "Fitel"; ROR lists 03098ta78 OFS (Denmark) as the child of 03c0wvm84 OFS (United States) (Norcross, alias
   Optical Fiber Solutions); ryf2011 prints "OFS, Norcross". huang2019a prints the US legal form "OFS Fitel, LLC". Fix 1:
   "OFS" -> org_ofs_fitel short_name, lit-scoped (bare three letters; "OFS" is also the Optical Fiber Sensors conference in
   reference lists). Coordinator follow-up (outside the append-only merge): set ror_id https://ror.org/03c0wvm84 and country
   US on org_ofs_fitel in `config/registry_corrections.yaml`; keep its name (renaming to the bare "OFS" would expose a
   three-letter global name key). Time-aware: 2011-2019 prints, not Lightera.
2. **org_innolight_laser / org_spectrum_package**: keep. No legal form is printed to disambiguate (the registry's same-key
   pairs, e.g. Coherent / Coherent, Inc., use the printed suffix), so a descriptive suffix is the only option; ids are
   internal and the displayed names stay as printed. Both are no_name_match with no alias row, so no print routes to them
   by name; the merge's unify pass does not fold them into org_innolight / org_spectrum (org_spectrum is no_name_match with
   an ofc2026-scoped alias; no unscoped "innolight" key exists; dry run confirms 2 separate new orgs). The two held review
   verdict lines (furst2010, orcutt2012) need explicit org ids when turned into fact lines.
3. **Smart Equipment Technology not mapped to org_set**: keep separate. org_set is "SET Co., Ltd." (pk ECTC 2026, bonder
   ACCµRA100); no cached text says that company is Smart Equipment Technology. The corpus does tie the short form "SET" to
   Smart Equipment Technology through the FC 150 bonder (dangel2015 p.12 and soganc2013 "FC 150 / FC150 by Smart Equipment
   Technology"; kharas2020 "SET FC 150"; bernabe2012 "FC150 from Replisaurus/SET"), so a later lit-scoped "SET" short_name on
   org_smart_equipment_technology is sourced if a lit line needs it; the link to "SET Co., Ltd." stays unsourced.
4. **Maryland Nanocenter vs the batch_19 UMD Nanocenter fabrication laboratory**: one org. Both prints name the College
   Park Nanocenter in a fabrication context (gatkine2017 "University of Maryland Nanocenter fabrication laboratory"; xie2022
   "engineering team at the Maryland Nanocenter for fabrication support"); two facility orgs would split one cleanroom in the
   org hub. Fix 3 makes "Maryland Nanocenter" a short_name alias of the batch_19 org and retargets the 6 xie2022 rows. The
   gatkine2017 supply line (B7 facility_use, printed truncation) should carry that org id explicitly (the curator's skip
   note says the same; facility_use requires a facility-typed org, which it is).
5. **NNfC "fabricaiton" corrected**: accept "National Nano fabrication Centre" with the misprint as printed_variant. Unlike
   D852 (Southampton, where other papers printed the correct spelling) no cached text prints this centre correctly
   (searched: only rawat2023), so the correction rests on the letter swap alone; it changes no word and the acronym NNfC fits
   it. Keep the acronym unaliased (ROR NNFC = National NanoFab Center, KR, already org_national_nanofab_center).
6. **Wada Laboratory without supply role**: agree. D847 gives foundry_service to foundries, post-processing services and MPW
   access (B, B1-B6) and no role to B7 shared facilities; a university research laboratory that ran one growth step for the
   authors is closer to facility use than to a vendor. Leave supply_roles empty; no component row needs it (tsuchizawa2010
   has no Ge row). If the line is re-filed as B7 facility_use, note that build_supply_staging requires a facility-typed org.
7. **Explicit org ids for PARC and Wada supply lines**: not needed for staging. `build_supply_staging.py` resolves a line
   with `m.match(vendor_printed, corpus)` and the corpus of a `lit:` source is `lit`, so the lit-scoped "PARC" alias and the
   lit-scoped "Wada Laboratory" alias (written because the decision has scope lit) resolve. Only the request-ledger refresh
   (`m.match(printed, "")`) ignores scoped aliases; setting the explicit ids anyway is harmless and keeps the ledger
   resolved. Explicit ids are required for: University of Maryland Nanocenter (truncated print), InnoLight and Spectrum
   (no_name_match, no alias).
8. **Borderline component targets**:
   - PARC fab on siddharth2022 ld_410_parc: keep (D84b borderline, note). "Christopher Chua and Max Batres at PARC for their
     contributions in laser fabrication" names PARC staff for fabrication of the custom 410 nm diode; four co-authors are at
     PARC; puckett2021 Honeywell (D463) precedent.
   - jones2013 MESA: no facility on jones2013 or anywhere (fix 2 and lines 16-36).
   - jung2021 thanks-only: drop (lines 4-15).
   - li2026: keep (borderline). "thank the ShanghaiTech Material Device Lab (SMDL), Core Facility Platform of Electronics of
     ShanghaiTech University, ... for their technical support": facilities thanked for technical support are kept (D80c, D774
     xue2021 HKUST NFF), as SMDL already is on these rows.
   - Henry Royce: drop (line 38).
   - denicola2013: fab, not facility (line 41).
   - velha2016 reference-only Europractice: keep. "manufactured by IMEC in a multi-project wafer run [11]" with ref. 11
     "Europractice multi project wafer": the fabrication sentence cites the MPW service; D544 (lit_115 audit) already ruled
     Europractice fab next to imec on velha2016 (D398 / D420).
   - white2024 PhotonX: drop (line 37).
   - Not flagged by the curator but borderline: holonyak1962 GE kept (D84a own-process wording), martin1975 NELC dropped
     (lines 39-40), shoji2010 Nano-Processing Facility kept (named facility in the support sentence).

**Athens Information Technology Center**: confirmed, no ROR id. 05eqt7s39 is "Athens Information Technology" (GR,
nonprofit, acronym AIT); the only cached print is agrell2016 "Athens Information Technology Center" and no text prints the
bare name or "AIT" to bridge them (D934). Not touched by this batch.

## Open questions (not counted as fixes)

1. Michigan Tech MFF (karki2019 p.7 "Part of the work was conducted using Michigan Tech. University's microfabrication
   facility (MFF)"): "conducted using" is a facility role (rule 12 "made use of") on the 7 karki2019 rows. The curator
   skipped it as an unnamed description; batch_18 / batch_19 registered lower-case printed facility names ("Yale SEAS
   cleanroom", "University of Maryland Nanocenter fabrication laboratory"), and the acronym MFF self-identifies.
   Recommendation: register it as printed without the acronym ("Michigan Tech. University's microfabrication facility",
   facility, parent org_michigan_technological_university) and set the 7 rows, or keep the skip if the owner prefers named
   facilities only.
2. Consistency outside this batch's scope: with MESA an alias, the gehl2017 / wang2016 / zhou2023a notes that report a
   missing MESA facility are stale and should be rewritten in the fix batch that applies these targets (as D853 rebased
   stale notes).
3. sun2025 "The device is fabricated at the ShanghaiTech Quantum Device Lab": a strict D448 host reading would also set fab
   ShanghaiTech University (desiatov2019 / D848 pattern); no author is at ShanghaiTech, and the fix_facility_sweep3 audit
   (kumar2025) kept host fab off in that situation. Left as the curator has it (facility only).

## Validation (scratchpad copy)

- Scratch copy: all `batch_*/decisions.csv` copied to a scratch STAGING; batch_20 decisions and component_targets with
  the 49 fixes applied (`org_b20_audit/apply_and_dry.py`, session scratchpad): component_targets 176 -> 141; decisions
  58 new_org / 25 alias / 6 skip.
- `merge_org_curation.py --dry-run` (module run with STAGING and RunLog log dir patched to the scratchpad; the script has
  no batch-path option): rc 0; decisions 2378 from 20 batches; new orgs 58, new aliases 34, skipped strings 68 (131 rows).
  Baselines: original batch_20 -> 61 orgs / 33 aliases; without batch_20 -> 0 / 0, so every count comes from this batch.
- Simulated write: the same merge (non-dry) into a scratchpad copy of `data/registry` (+58 orgs, +34 aliases; repo
  registry untouched, mtime 2026-11-29), then `validate()` on that root: 0 errors, 90 warnings, identical to the repository
  (0 new errors, 0 new warnings). The original batch_20 also validates clean, so the fixes are semantic, not structural.

## Verdict

GO with `audit_fixes.csv` applied (3 decision rows, 46 component_targets lines) and the OFS registry correction (ROR id and
country on org_ofs_fitel) made by the coordinator.
