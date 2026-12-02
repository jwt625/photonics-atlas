---
title: Fresh-context audit of org curation batch_21 (MOSIS and the D891-D898 fab / facility orgs, lit_h83-h87 header strings, component_targets)
date: 2026-12-02
mode: read-only audit subagent; input.csv / decisions.csv / component_targets.csv not modified; real merge not run. Fixes applied to a scratchpad copy of batch_21 only; merge_org_curation.py run as a dry run (STAGING and the log dir redirected to the scratchpad) and as a simulated write into a scratchpad copy of data/registry, then validate() on that copy
fixes: data/_staging/org_curation/batch_21/audit_fixes.csv
verdict: GO with the 11 audit_fixes.csv lines applied (5 decision rows, 6 component_targets note rewrites)
---

# Audit org batch_21 (2026-12-02)

Rules used: `data/_staging/org_curation/INSTRUCTIONS.md` (rules 1-9, optional columns of `scripts/merge_org_curation.py`),
DevLog-007 D847 / D849 / D852 / D866 / D884 / D885 (and D398, D448, D532, D848, D891, D894-D898), DevLog-015 D934,
DevLog-001 D333, Contract v7 and rule 12 of the pic-component-distill skill, the lit_384 audit (stojanovic2018 Q1).
Formats as `2026-12-01-org-batch_20-audit.md` and `batch_20/audit_fixes.csv`.

## Method

- Structure: 41 input rows -> 41 decision rows, printed strings and n_rows identical (92 author / component rows);
  23 new orgs / 14 aliases / 4 skips as stated.
- Registry: every printed key and new name checked against `organizations.csv` names and `org_aliases.csv` aliases
  (`norm_key`), every ROR id against registry ror_ids, plus a keyword search per org (Imperial, Victoria, Sydney, ESO,
  Sungkyunkwan, Hongik, Kanagawa, QuTech, Rome, Mesophotonics, Telcordia, Lebedev, Washington University, IRIS,
  Hochfrequenz / TU Berlin, Sonnenphysik, Quantenoptik, MOSIS, SDL / Spectra, Sacher, ePIX, Cornell, OFS / Lightera, MRL,
  NNIN, INSA, Maryland, NTT, CNIT, CEA, Ericsson, EPFL). No collision; all alias targets and parents exist; no ROR id
  already in the registry.
- ROR: all 13 attached ids read from `cache/ror/v2.15-2026-10-20-ror-data.csv` (display, labels, aliases, acronyms,
  country, place, types, status, relationships, links), plus the withheld 006g31f33, 01jkd3546, 0377t1328, 00reyxa23,
  001nta019, 03c0wvm84, 02e2egq70 and the WUSTL child records.
- Evidence: every quoted sentence of the 41 decision rows and the 6 component_targets papers found in
  `references/<id>/text.md` at the cited page (pages computed from the page markers; hansryd2002 / little2000 need
  `grep -a`). Mechanical check of all 41 targets against `components.csv`: every component exists, every "set (field
  empty)" field is empty, every "append to X" equals the current field, no duplicate, no target already present. Per
  paper the untargeted rows were listed (only franken2021, see below). Other cached papers printing MOSIS, NRF/NNIN or
  the MRL facility were searched for misses.
- Privacy: decisions / component_targets / input / audit_fixes grep for '@', street words, Cedex and 5-6 digit codes:
  one postal routing word in the INSA skip quote (fix 5); grant numbers only otherwise. Several cited headers print
  street lines and postal codes; none copied here.

## Counts

| Group | Rows | ok | fix |
|---|---|---|---|
| Fab / facility org requests (MOSIS, MOSIS Service, Trusted Foundries, WUSTL, NRF/NNIN, MRL SEF, OFS Labs, Spectra Diode, Sacher, Cornell Nanofabrication Facility, ePIXnet) | 11 | 9 | 2 (MRL parent, OFS Labs) |
| Header strings lit_h83-h87 (incl. 2 skips) | 30 | 27 | 3 (Hochfrequenz institute, Rome Laboratory, INSA quote) |
| Decisions total | 41 | 36 | 5 |
| component_targets (41 rows, 6 papers) | 41 | 35 | 6 note rewrites (stojanovic2018; targets kept) |

After the fixes: decisions 22 new orgs / 15 aliases / 4 skips; component_targets 41 rows (same component / org pairs).

## Findings per decision group

### Fab / facility org requests (11)

- ok: MOSIS printed (unknown type, no country; Europractice precedent; no ROR record, only "Ozmosis Research"), "MOSIS
  Service" printed_variant (chung2017 p.1 funding footnote, p.21 acknowledgment, p.22 biography), no supply role (D272).
- ok: Trusted Foundries skip (class of foundries, D896 / lit_384 audit).
- ok: Washington University in St. Louis, ROR 01yc7t268 (US, education, no parent; he2011 p.1 header, p.12).
- ok: NRF/NNIN as printed, facility, parent WUSTL (printed host "of Washington University in St. Louis", he2011 p.12).
- **fix 1, MRL Shared Experimental Facilities**: parent empty (Q1).
- **fix 2, OFS Labs**: own org under org_ofs_fitel (Q2).
- ok: Spectra Diode skip (see Skips).
- ok: Sacher -> org_sacher_lasertechnik short_name, lit scope (franken2021 p.2 "SOA, Sacher SAL-0690-25"; koyaz2026 p.5
  "Sacher LION" vs sulway2023 p.4 "Sacher Lasertechnik Lion"; W. D. Sacher is an author in the corpus, hence the scope).
- ok: Cornell Nanofabrication Facility -> org_cornell_nanoscale_facility (huang2006 p.1 "ECS 03-35765" = evans2015 p.10
  "ECCS-0335765", same NNIN phrase; earlier name, renamed = alias).
- ok: ePIXnet Silicon Photonics Platform -> org_epixfab (laere2009 p.7 biography "now running as the silicon photonics
  platform ePIXfab"; p.6 acknowledgment; renamed = alias; not the ePIXnet Nanostructuring Platform).

### Header strings (30)

- ok, exact ROR records (display, country, type per the add_ror_orgs map; parents per D333): ESO 01qtasp15 (DE
  Garching picks it over the CL record 0377t1328; facility -> research_institute), Innovative Micro Technology
  03w6g4z68 (company disambiguator dropped; Goleta print vs ROR Santa Barbara), University of Victoria 04s5mat29,
  QuTech 04wf30j82 (two ROR parents; TU Delft printed with it, TNO not), Sungkyunkwan 04q78tk20, UTS 03f0f6041,
  Imperial 041kmwe10, Kanagawa Academy of Science and Technology 04yvd9h56 (nonprofit; funder -> other, GARR / ESA
  precedent), Republic Polytechnic 04qf03327, Hongik 00egdv862 (single record; Sejong print is a campus of the same
  university, ROR place Seoul).
- ok, printed orgs: CENiX Inc. (US from the footnote; ROR 00reyxa23 Cenix BioScience is another company), Kiepenheuer-
  Institut für Sonnenphysik (DE; Q3), OTB Solar (unknown, NL), IRIS Adlershof (unknown, DE; Q4), PN Lebedev Physical
  Institute (RU; Q3), Mesophotonics Limited (company, GB), Aprius Inc. (company; country empty because only the state is
  printed, conservative and acceptable).
- ok, aliases: Ericsson Telecom AB -> org_ericsson subsidiary_printed; Max Planck Institut für Quantentoptik (misprint,
  Garching) -> MPQ; CEA full French name -> org_cea (the same footnote prints CEA, LETI separately); École Polytechnique
  Dédérale de Lausanne (misprint) -> org_epfl; CNIT word-order variant; Technical University of Delft -> TU Delft;
  INSA de Lyon -> INSA Lyon short_name (kopp2011 p.1, Villeurbanne); NTT Global Business Headquarters -> org_ntt
  unit_printed (okuno1999 p.1); Telcordia Technologies -> org_telcordia.
- **fix 3, Institut für Hochfrequenz- und Halbleiter - Systemtechnologien**: alias unit_printed of org_tu_berlin
  instead of a parentless new org. lischke2015 p.1 header prints "Technical University Berlin, Institut für
  Hochfrequenz- und Halbleiter-Systemtechnologien" (lit_h31 already records the institute as the unit of Technical
  University Berlin); rahim2019 p.16 biography: Zimmermann "re-joined TU Berlin where he is currently a Professor".
  A university institute string is a unit of its host (contract rule 1); a separate org would split the same institute's
  author rows (lit_h31 on TU Berlin, lit_h85 on the new org). Answers Q4 for this institute.
- **fix 4, Rome Laboratory (AFMC)**: alias printed_variant of org_rome_air_development_center, not a new org. The
  curator's premise is wrong: soref1993 p.20 biography prints "ten years at Rome Laboratory (formerly R.A.D.C.), Hanscom
  AFB" (same Hanscom site as soref1986's RADC footnote). Renamed = alias (Contract v7, D912 / D934). See Q5 for the
  registry correction.
- **fix 5, INSA skip quote**: the evidence copied a postal routing word from the vivien2006 address; quote shortened to
  the organization and the printed city (D339). Skip itself ok.

### Skips (4): all agreed

- Trusted Foundries: not an org.
- Spectra Diode (mercer1991 p.7 "Spectra Diode SDL-5410-C"): the only tie to org_sdl is the model prefix; org_sdl is a
  lineage row with no name source, and `sources.csv` src_optica_scifres_2023 only says it "documents SDL founding" (no
  cached print of "Spectra Diode Labs"). Corpus prints of "SDL, Inc." (lu1996, goncher1996, nagarajan2005) do not state
  the earlier name. Keep the skip; alias to org_sdl when a source prints the rename.
- University of Maryland (elshaari2020 p.1, "NIST/University of Maryland, College Park"): bare multi-campus name, same
  as the batch_14 skips (D301); the College Park reading belongs to the header record, not a global alias.
- Institut National des Sciences Appliquees (vivien2006 p.1, Strasbourg): network name of several schools (INSA Lyon,
  INSA Rennes registered; ROR 001nta019 INSA Strasbourg confirmed); an alias would misroute.

## component_targets (41 rows, 6 papers)

ok (35 rows):

- chung2017 MOSIS (14): p.21 "thank Nankyung Suh Cockerham and Wes Hansford at The MOSIS Service for supporting the
  chip fabrication" on a GlobalFoundries 7RFSOI chip (p.14 / D470); D398 wording ("chip fabrication support" next to the
  foundry's run) and Contract v7 names MOSIS. Staff are named, but the service is credited with fabrication support,
  not training or handling; append to org_globalfoundries.
- abediasl2015 MOSIS (9): p.11 same two staff "from MOSIS for supporting the chip fabrication"; IBM 7RF-SOI (p.3);
  D532 already ruled MOSIS fab on these 9 rows; append to org_ibm.
- he2011 NRF/NNIN facility (4): p.12 "This work was performed in part at the NRF/NNIN ... of Washington University in
  St. Louis", a named facility where the work was performed (rule 12, D80c). Fab stays empty: the sentence does not
  name fabrication or sample processing (D448 / D848 take fab from "were fabricated in" / "Fabrication is performed at"),
  and the toroids are "fabricated" passively with the method cited (D80b; lit_374 audit).
- piels2013 MRL SEF facility (7): p.1 footnote "made use of the MRL Shared Experimental Facilities" (rule 12 "made use
  of"); all seven rows are fabricated parts of the same chip; the Aurrion borderline fab on four rows (D898) is
  unaffected. Facility role holds with an empty parent (fix 1).
- franken2021 Sacher fab (1): purchased SOA "SAL-0690-25" (p.2), vendor as fab (rule 12). The five untargeted rows are
  correct: SiN chip, rings, heater and fiber taper are not Sacher parts, and the SOA-to-chip coupling and the hybrid
  laser are assemblies with no stated maker (D399 / D450).

Fixes (6 lines, `ct_op` renote; the target stays):

| # | Rows | Op | Reason |
|---|---|---|---|
| 6-11 | stojanovic2018, 6 rows, MOSIS fab | renote | Keep the target: the coordinator accepted the lit_384 audit Q1 ("add MOSIS when it is registered", D896), the paper names MOSIS with the foundry staff "involved in handling the design submissions" (p.16) of its multi-project wafer runs (p.8, p.10), which is the MPW broker role (orcutt2012 KCP / TAPO pattern, D866). But the curator's note ("MPW access provider as fab ... Europractice precedent") reads like the chung2017 / abediasl2015 fabrication-support case; no stojanovic2018 sentence names MOSIS for fabrication. The note now says borderline (D84b) and cites the actual wording and rulings |

Line numbers are data rows of audit_fixes.csv (header excluded). Lines 1-5 are the decision fixes (MRL, OFS Labs,
Hochfrequenz institute, Rome Laboratory, INSA): full replacement rows keyed by `printed`, in the batch_21 columns. The
trailing columns are as in batch_20 (`fix_target`, `component_id`, `field`, `ct_op`, `ct_org_id`); op `renote` (new in
this file) replaces the target's `note` with the line's `notes` and changes nothing else.

Misses searched, none found: other cached papers printing MOSIS (fahrenkopf2019 describes MOSIS as the aggregator of
AIM Photonics MPW customer designs, not of its own PDK rows; hung2020 / lim2014 mention MOSIS generically; alboresmejia2010,
stabile2013, yu2013 only "OSMOSIS"); "Shared experimental facilities of CMSE" in du2018 / zhang2019c is MIT's CMSE, not
this org; NRF/NNIN appears only in he2011.

## Answers to the curator questions

1. **MRL parent UCSB vs empty**: empty (fix 1). The footnote names the facility without a host; the parent would come
   from the authors' affiliation alone, which rule 9 and the batch_20 Peter Brojde Laboratory ruling (D884: "no parent:
   the host is not printed with the lab") exclude. The bare acronym is not self-identifying in this corpus: "MRL" is
   IBM's Microelectronics Research Laboratory in barwicz2015, campenhout2009, mcnab2003, vlasov2004, yang2010, and the
   registry holds Materials Research Laboratory at MIT. The facility role on piels2013 does not depend on the parent.
   Do not add an "MRL" alias. The coordinator can set org_ucsb through `config/registry_corrections.yaml` once a source
   prints the host.
2. **OFS Labs**: separate org (fix 2): "OFS Labs", industrial_lab, US, parent org_ofs_fitel. Contract rule 2 covers
   exactly this (separate research labs with their own identity stay separate; create the lab with the company as
   parent), and the registry already models the successor's lab that way (Lightera Laboratories under Lightera); Cisco
   Quantum Lab and Verizon Laboratories set the type and the parent-from-name pattern. The IBM MRL / MIT-LL
   Microelectronics Laboratory aliases are process lines inside a host site, not affiliation-level labs. zhu2010 fab
   stays org_ofs_fitel (company level, correct). richardson2013 p.1 prints "OFS Laboratories" (same place): a later
   printed_variant of org_ofs_labs if its header string comes up. OFS Labs and Lightera Laboratories stay unlinked
   (rule 3, no text).
3. **Near-name ROR records**: leaving them off in the batch is right (D934 exact lookup; Shenzhen International Quantum
   Academy precedent). Both are the same institutes on ROR's own data, so attaching them via
   `config/registry_corrections.yaml` with the printed names kept (org_ofs_fitel pattern, D884) is sound:
   01jkd3546 "P.N. Lebedev Physical Institute of the Russian Academy of Sciences" (Moscow; ROR alias "...Institute of
   Physics. PN Lebedev, the Russian Academy of Sciences") and 006g31f33 "Institut für Sonnenphysik" (Freiburg im
   Breisgau; alias "Institut für Sonnenphysik (KIS)", acronym KIS, the record's Wikipedia link
   Kiepenheuer_Institute_for_Solar_Physics). Recommended, not counted as a fix. Unlike Athens Information Technology
   (D884), the records state the identity themselves.
4. **Parents left empty**: IRIS Adlershof empty, agreed (one print, elshaari2020 p.1 "Humboldt Universität zu Berlin &
   IRIS Adlershof", which is the lit_h85 more_orgs reading; "&" does not state a host relation; no ROR record). The
   Hochfrequenz institute is no longer a new org: fix 3 makes it a unit alias of org_tu_berlin from the lischke2015
   print.
5. **Rome Laboratory vs Rome Air Development Center**: one org (fix 4), because soref1993 p.20 prints "Rome Laboratory
   (formerly R.A.D.C.)". Coordinator follow-up outside the append-only merge, in `config/registry_corrections.yaml` on
   org_rome_air_development_center: ror_id https://ror.org/02q9pw720, country US, org_type research_institute (ROR
   facility, D333); optionally name "Rome Laboratory" (ROR display) with "Rome Air Development Center" added as a
   printed_variant alias (D852 Southampton pattern). AFRL (02e2egq70, successor by merger) stays distinct.
6. **NRF/NNIN as printed**: keep. The expansion is not printed anywhere in the corpus; the name joins the facility to
   its network the way the cached Cornell prints do ("a member of the National Nanotechnology Infrastructure
   Network"); the key "nrf nnin" only matches this print. No "NRF" alias: in the corpus NRF is the noise reduction
   factor (arrazola2021) and the National Research Foundation Singapore (cao2021, chen2021a).
7. **Skips**: all four agreed (see Skips). Spectra Diode needs a source that prints the rename before an alias to org_sdl.

## Validation (scratchpad copy)

- Scratch copy (`org_b21_audit/apply_and_dry.py`, session scratchpad): all `batch_*/decisions.csv` copied to a scratch
  STAGING; batch_21 decisions and component_targets with the 11 fixes applied (fixed copies at
  `org_b21_audit/staging/org_curation/batch_21/`): decisions 22 new_org / 15 alias / 4 skip; component_targets 41 rows,
  6 notes rewritten.
- `merge_org_curation.py --dry-run` (module run with STAGING and the RunLog dir patched to the scratchpad): rc 0;
  decisions 2419 from 21 batches; new orgs 22, new aliases 15, skipped strings 72 (135 rows). Baselines: original
  batch_21 -> 23 orgs / 15 aliases; without batch_21 -> 0 / 0 (2378 decisions, 20 batches), so every count comes from
  this batch.
- Simulated write: the same merge (non-dry) into a scratchpad copy of `data/registry` (repo registry mtimes asserted
  unchanged), then `validate()` on that root: 0 errors, 74 warnings, identical to the no-batch_21 baseline and to the
  original batch_21 (0 new errors, 0 new warnings).

## Verdict

GO with `audit_fixes.csv` applied (5 decision rows, 6 component_targets note rewrites). Coordinator follow-ups (not
counted): the Rome Laboratory ROR / country / type correction on org_rome_air_development_center (Q5); optional ROR
attachment for PN Lebedev and Kiepenheuer (Q3).
