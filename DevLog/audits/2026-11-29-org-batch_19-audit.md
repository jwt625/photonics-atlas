---
title: Fresh-context audit of org curation batch_19 (lit header strings left after org round 7, plus orgs named by the day's component distills)
date: 2026-11-29
mode: read-only audit subagent; decisions.csv / input.csv not modified; merge_org_curation.py not run; matcher behaviour checked in memory only (registry loaded, candidate aliases added to the in-memory Matcher, nothing written)
fixes: data/_staging/org_curation/batch_19/audit_fixes.csv
---

# Audit org batch_19 (2026-11-29)

Brief: `org_round7_audit_brief.md` (session scratchpad), N = 19. Contract `data/_staging/org_curation/INSTRUCTIONS.md`, round-7
adaptations (`org_round7_brief.md`), DevLog-001 D270-D276 / D312 / D331-D339, DevLog-015 D934, D912 (rename rule), D398 / D422
(fab / broker roles), `config/org_curation_overrides.yaml`.

## Counts

| Action | Rows | ok | changed |
|---|---|---|---|
| new_org | 17 | 17 | 0 |
| alias | 6 | 6 | 0 |
| joint | 0 | - | - |
| skip | 0 | - | - |
| total | 23 (for 24 input strings) | 23 | 0 |

`audit_fixes.csv` is header only (no row changes).

Structure: header identical to batch_9; every input `printed` value present, none extra. "Rutgers University" appears twice
in the input (lit_header 7 rows, component_fab 1 row) and has one decision row with n_rows 8: the merge reads decisions only and
applies overrides by exact `printed`, so one row serves both inputs. All alias targets exist in `organizations.csv`; all parents
exist (org_cnrs, org_mitsubishi_electric, org_consejo_superior_de_investigaciones_cientificas, org_university_of_maryland_college_park).
No new name / printed key collides with a registry name or alias key; no ROR id is already on a registry org. Enums valid
(org_type university / company / research_institute / facility / other / unknown; name_basis ror / printed; alias_type
printed_variant / abbreviation / short_name / native_name / unit_printed; origin lit; scope lit). Privacy grep ('@', Street,
Strasse, Road, Ave, Box, Room, Building, 5-6 digit codes): no e-mail, street, building, PO box or postal code; hits are ROR ids,
"College Park" (city) and the ROR name "Kansas City National Security Campus". The cited headers carry street / postal lines
(agrell2016, yuan2012, schlieer2012, zaske2012, fandino2016); none was copied.

Cross-batch: no other round-7 batch (batch_10-batch_18 inputs and decisions) names any org of this batch (searched by name words,
acronyms and the ROR ids 05eqt7s39, 01gm5f004, 0211r2z47, 05591te55, 00e2e3n51, 05vt9qd57, 00mkhxb43, 01jdpyv68, 03e7mhc87,
031mpgh04). No clashes. The FAU row reuses the registry org that batch_10 / batch_14 variants already alias.

## Points checked (the brief's list)

1. British Telecom -> org_bt_group (alias, unscoped): ok. Printed in agrell2016 (J. Opt. 18 063002, received 2015-09-14,
   published 2016-05-03; p.2 affiliation 12 and the p.26 section byline of the long-haul section), so a 2016 print, after BT
   Group plc became the holding company (2001). ROR keeps one record for the lineage: 00kv9pj15 BT Group (GB, est 1980, alias
   "British Telecommunications"), and the registry row has founded_on 1980; "British Telecom" is the short form of that ROR alias
   for the operating company inside the group. No rename / acquisition between distinct entities is involved, so contract rule 3
   does not split it; rule 1 (brand-level company for a legal entity / subsidiary) gives the same target. The string names no
   research unit, so not org_bt_research (its ROR aliases are "British Telecom Research" forms). Matcher check: after the alias,
   "British Telecom" resolves to org_bt_group in lit and ofc2026.
2. "Swiss Federal Institute of Technology (ETH)" -> org_eth_zurich (unscoped): ok, and it fixes a latent wrong route. The
   override `"Swiss Federal Institute of Technology": {scope: ofc2026}` is applied by `merge_org_curation.py` by exact `printed`
   only, so it does not touch this row. norm_key keeps the parenthetical word ("swiss federal institute of technology eth"),
   so the alias key differs from the EPFL-scoped bare key. In-memory run of `map_org` (registry as is, header Zurich / CH):
   - before the alias: lit -> unmapped; ofc2026 -> org_epfl via `alias:no_parenthetical` (the bare string's ofc2026-scoped EPFL
     alias), i.e. a "(ETH)" print in an OFC header would today map to EPFL;
   - after the alias: lit and ofc2026 -> org_eth_zurich (`alias`, variant 1 "as printed" wins before the parenthesis is dropped).
   The only print in the cached corpora is koeber2015 p.1 footnote ("Now with: Institute of Electromagnetic Fields, Swiss
   Federal Institute of Technology (ETH), Zurich, Switzerland"). Not org_eth_ief: the string names no institute (the unit is a
   separate field).
3. University of Erlangen-Nuremberg -> org_friedrich_alexander_universitat_erlangen_nurnberg: ok. furst2010 p.1 header
   (Department of Physics, Germany; MPL Erlangen in the block above); ROR 00f7hpc57 aliases include "FAU Erlangen-Nuremberg"; the
   only university of that name.
4. Xanadu -> org_xanadu_quantum_technologies, short_name, scope lit: ok. arrazola2021 p.1 header (Xanadu, Toronto, ON, Canada);
   ROR 05qj0n416 Xanadu Quantum Technologies (CA, Toronto). Scope and alias_type follow the D331 brand short forms (Adtran, EXFO
   short_name scoped; Toptica short_name lit-scoped). Matcher check: lit -> the company, ofc2026 unmapped (as intended).
5. "Corporate Research & Development Center, Toshiba Corporation" -> org_toshiba, unit_printed: ok. silverstone2013 p.1
   affiliation 2 (Kawasaki, Japan). No ROR record for the unit (Toshiba 0326v3z14 children are national companies and
   Toshiba Nanoanalysis); same treatment as "NTT Musashino R&D Center" / "NTT Yokosuka R&D Center" (unit_printed of org_ntt) and
   the Fujitsu R&D Center rows (D332). Not the Toshiba Europe Cambridge lab (GB).
6. Kansas City Plant (KCP) -> new org_kansas_city_national_security_campus (ROR 03e7mhc87): ok. ROR record: Kansas City National
   Security Campus, US Kansas City, type facility, est 1949, alias "Kansas City Plant", acronym KCNSC, parent 01bj3aw27 US
   Department of Energy (not in the registry), related NNSA and Honeywell. One ROR record spanning the former name = a rename,
   so the former name is an alias of the ROR org (D912 / D934 TowerJazz pattern); contract rule 3 does not apply. Type facility:
   ROR type kept as the D934 KNI precedent does (D333's facility -> research_institute mapping is for research units; this is a
   production site). Parent empty (D333: the only ROR parent is not in the registry). Quotes verified: orcutt2012 p.4 ("submitted
   for mask aggregation at the Kansas City Plant (KCP) as part of a Trusted Access Program Office (TAPO) shuttle run"), sun2015 p.5
   acknowledgments.
7. Freescale Semiconductor -> new printed org, no ROR, not NXP: ok. ROR has only national records (05tx4n890 GB withdrawn,
   0033v8v27 DE inactive, 0438g3j88 FR inactive; GB / DE list NXP 059be4e97 as successor); no active parentless brand-level
   record, so D271 gives no ROR id. Prints: li2012a p.4 ("Freescale's 130nm SOI CMOS process", 2012), mekis2010 p.2, soref2006
   p.3, all before the NXP transaction; time-aware rule 3 keeps it distinct. Type unknown and country empty per D273 (no legal
   suffix, no country printed).
8. Trusted Access Program Office (TAPO) -> new printed org, type unknown: ok. No ROR record, no registry row; the schema enum has
   no plain government type (government_lab / national_lab name labs), and "Program Office" is not a type word of contract
   rule 5, so unknown is the rule's answer. No country printed. See question 2.
9. Mitsubishi Electric Research Laboratories -> new org (ROR 00e2e3n51), parent org_mitsubishi_electric: ok. ROR display minus
   " (United States)" (D200 / D271); type company (ROR company; funder); US Cambridge. ROR's parent is 0234cd281 Mitsubishi Group
   (not in the registry), not 033y26782 Mitsubishi Electric (whose ROR children do not list MERL); the parent comes from contract
   rule 2 (company research lab with its own identity, parent = the company org), as for org_nec_laboratories_america ->
   org_nec and org_nokia_bell_labs -> org_nokia. Registry precedent for parents set outside ROR: org_kavli_nanoscience_institute ->
   Caltech, org_ntt_basic_research_laboratories -> NTT. yuan2012 p.1 also prints "Advanced Technology R&D Center, Mitsubishi
   Electric Corporation" (Amagasaki) as its own block.
10. Athens Information Technology Center -> new printed org, ROR 05eqt7s39 not attached: ok under D934. ROR 05eqt7s39 is
    "Athens Information Technology" (GR, Athens, nonprofit, est 2002, acronym AIT); the printed name has an extra "Center", and
    no cached text (lit references, OFC 2026 extracted texts) prints the bare "Athens Information Technology" or "AIT" to bridge
    the two. D934 (International Quantum Academy) withholds a ROR record whose exact lookup does not resolve the printed name.
    Type unknown (D335: "Center" alone is not a type word), country GR from the header. See question 1.
11. University of Maryland Nanocenter fabrication laboratory -> new printed facility, parent org_university_of_maryland_college_park:
    ok. gatkine2017 p.18 acknowledgments (staff thanks); the host resolved to College Park by the same paper's p.1 header
    (D334 campus org); country empty as for the D934 facility orgs whose country is printed only for the host (Birck, CCMR,
    Myfab Chalmers, NanoLab@TU/e). ROR 02s54wa56 "Nanocenter" is the Ljubljana (SI) facility, correctly not used.

Other rows (all ok):
- CIBER-BBN -> new org from ROR 01gm5f004 (ES, funder; other -> other; acronym CIBER-BBN held by this record only), unscoped
  abbreviation alias; estevez2011 p.2 header.
- Institut des Sciences Moléculaires d'Orsay -> ROR 0211r2z47, type facility -> research_institute (D333), parent org_cnrs
  (of the two ROR parents, Paris-Saclay and CNRS, only CNRS is printed; Université Paris-Sud printed in the block is not a ROR
  parent; D333 Lab-STICC rule). Curly vs straight apostrophe give the same key, so no alias row is needed (alias_type empty).
- Ludwig-Maximilians-Universität München (ROR 05591te55), University of Notre Dame (ROR 00mkhxb43; header Notre Dame IN picks
  the US record over the Australian and other homonyms), Saarland University (ROR 01jdpyv68, de label "Universität des
  Saarlandes" -> native_name), Rutgers (ROR 05vt9qd57, alias "Rutgers University"; the Camden / Newark records are withdrawn,
  00rcvgx40 "Rutgers" is a Dutch NGO).
- Research Center on Nanoscience and Nanotechnology -> printed org, research_institute (D335), parent CSIC (printed host), ES;
  ICN2 (ROR 00k1qja49, est 2014) correctly not attached. See question 3.
- SPINS Photonics Inc (US, company from "Inc"; distinct from the Stanford SPINS software cited in the same paper), VLC Photonics
  S.L. (ES, company from "S.L."; printed 2016, before any later owner), Sun Microsystems (US, unknown; 2009 print, not
  org_oracle), Linkra (ROR 031mpgh04, single same-key record, D271), TU Delft (ROR nl alias of 02e2c7k09).

## Side observation (outside this batch)

The ofc2026-scoped bare "Swiss Federal Institute of Technology" alias to EPFL is reached through `alias:no_parenthetical` by any
OFC print of the form "Swiss Federal Institute of Technology (<anything>)" that has no alias of its own. This batch's alias
closes the "(ETH)" case; another parenthetical (e.g. a Zurich acronym variant) would still route to EPFL in ofc2026.

## Open questions

1. Athens Information Technology Center vs ROR 05eqt7s39 "Athens Information Technology": keep the printed org without ROR
   (D934 rule) for now; if the owner accepts name + city + country as identity (the printed form = ROR name + "Center"), attach
   05eqt7s39 and rename to the ROR display name, keeping the printed string as an alias; otherwise a later bare "Athens
   Information Technology" print would create a second org from ROR. Recommendation: owner decision; default keep.
2. TAPO org_type: keep unknown (contract rule 5; no plain government enum). Recommendation: keep; revisit only if a
   government / agency type is added to the schema.
3. "Research Center on Nanoscience and Nanotechnology" becomes a global name key. It is the English name printed for CIN2
   (estevez2011 p.46 biographies) and no other org with this exact wording is in the registry or the cached texts, but the
   wording is descriptive. Recommendation: keep as is; set `no_name_match` (the printed "(CSIC)" alias still routes the header)
   only if another org with this exact English name turns up.
4. Side observation above: recommendation, the coordinator checks the OFC 2026 crosswalk for rows mapped to org_epfl with basis
   `alias:no_parenthetical` from a "Swiss Federal Institute of Technology (...)" print whose block says Zurich.
