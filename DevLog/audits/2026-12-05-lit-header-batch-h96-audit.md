---
title: Fresh-context audit of the lit author-affiliation batch lit_h96 (23 papers)
date: 2026-12-05
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h96/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D380, D410, D412, D572); D249, D285, D287, D288, D301 from DevLog-008; format from the lit_h95 audit
verdict: GO with F1 (klein2005 unit strings without the leading article; consistency, not a data error); 189 slots audited, 189 recorded, 0 no_header; 0 wrong fields; 0 missed rows; 2 imprecise unit strings (one paper)
---

# Lit header batch audit: lit_h96 (2026-12-05)

## Scope

Batch lit_h96: 23 papers. Numbered printed blocks for 13 (zhang2025h, phillips2011, yang2021a, gajda2012, lomonte2021,
lukashchuk2024, zhao2023, luo2020, zhou2023c, shamsansari2022a, cole2017, khilo2012, gould2012); IEEE prose footnote
statements for 6 (morito2005, patel2004, kita2016, xiang2021b, liang2022, klein2005); single unmarked blocks for 3
(shoji2012, seimetz2008, li2013g); grouped byline for 1 (arakawa2013). 189 slots in compare.csv, 4 papers
`slots_from_header` (seimetz2008, khilo2012, gould2012, li2013g: exactly the papers.csv rows with `n_authors_meta` 0),
245 rows. Restricted corpus: this record names only authors, orgs, units, cities and countries; no paper text is
quoted, and no contact, street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h96 --corpus lit --codes <id> --pdf`
  (all 23), plus `--pages 22` for zhou2023c (author details); output in the session scratchpad `h96_audit/show/` only.
  For the four preprints / papers whose symbol footnotes are not on page 1 (lukashchuk2024, shamsansari2022a,
  li2013g) and for cole2017 / khilo2012 / gould2012, the symbol lines of `text.md` were located by a symbol grep (only
  the line kind was read: equal contribution, contact, present address, Currently with).
- Per slot: printed name vs the `show` author list (or the header order for the 4 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subject names, was / is now statements, coverage of every statement that names an
  author).
- Committed batches grepped for each form question: University of Colorado + campus Boulder (34 blocks; one older
  present-address block without campus, lit_h51); Hewlett Packard Labs / Enterprise forms (7 x org HPE + unit Hewlett
  Packard Labs); DESY / CFEL forms; Fraunhofer HHI one-string forms (10 x the seimetz2008 string); PETRA forms;
  CeNTech / Center for Soft Nanoscience; end-of-article author details (lit_h04, lit_h05, lit_h79 quack2023 form);
  IEEE Communications Magazine bylines (lit_h72); dagger present-address blocks (lit_h20, h27, h29, h51, h75, h85,
  h91, h92); `skip_between` values (all building / site names, mail or division codes and `<postal box>`; no country
  before this batch); leading article in prose units (875 prose blocks with a unit, 2 start with "the", both
  klein2005).
- All 245 rows of `header_rows.csv` read by block: roles primary 189, additional 45, present address 11 (patel2004 P2 /
  P4 / P6, cole2017 dagger, khilo2012 blocks 5-10 over 7 rows); basis printed 182, prose 50, single 9, grouped 4; grade
  A 245; locators `p.1 header` 187, `p.1 footnote` 50, `p.22 affiliations` 8; org match name 149, alias 44,
  name:no_article 15, name:no_parenthetical 8, ror 3, unmapped 26 (11 strings). `compare.csv`: 189 `recorded`, 0
  `no_header`, `order_differs` true only for zhang2025h.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, www, mail, phone, fax, tel,
  street, str., road, avenue, ave, blvd, rue, suite, room, hall, box, P.O., cedex, building, each street / building /
  district token printed in this batch's blocks searched by its printed spelling and not repeated here, every 2+-digit
  token). Hits: the file comments, type words in notes ("street address", "postal codes", "campus mail box", "ward",
  "district", "province", "county"), "Intel", "Patel", "Beutel", "Nortel", "Neuchâtel" (tel), years, D-numbers,
  markers 10 / 12 and page 22. No street, building, postal code, P.O. box or e-mail text anywhere, notes and the
  `skip_between` value included.
- Probes on scratch copies (`h96_audit/probes/probe.py` + `v1.py` / `v2.py` / `v3.py`, scratch `LIT_BASE`, `RunLog`
  redirected to `h96_audit/logs/`; 33 runs: base write run, 31 variants, fixed write run). BASE_W: 0 errors, 3
  warnings (zhang2025h order differs; morito2005 slot 3; zhao2023 slot 6), derived files byte-identical to the stamped
  ones; `check_stamp.txt` matches `headers.yaml` (sha256 72b9cebc...). Checker `scripts/ofc_headers.py` last modified
  2026-12-02 01:41, before the extractor's check (2026-12-05 19:53), unchanged during the audit. md5 of every repo batch
  file identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h96 | 23 / 23 | 189 | 189 | 0 | 0 | 0 slots; 2 unit strings in klein2005 (6 rows, F1) | 0 |

- Papers ok 23, partial 0, unreadable 0. `slots_from_header` 4; `author_list_differs` 0; explicit slots 2 (morito2005
  #3, zhao2023 #6, both required: MO1 / ZH1); dropped-marker entries 2 (zhao2023 #1, #2 marker 3, equal contribution);
  prose papers 6; grouped 1; present-address rows 11; 11 unmapped org strings (26 rows).
- Per paper (slots / rows): zhang2025h 14 / 24; shoji2012 4 / 4; morito2005 4 / 4; phillips2011 6 / 6; yang2021a 7 / 10;
  gajda2012 10 / 11; patel2004 5 / 8; lomonte2021 7 / 21; lukashchuk2024 11 / 11; zhao2023 13 / 15; luo2020 11 / 13;
  zhou2023c 7 / 8; kita2016 3 / 3; shamsansari2022a 7 / 9; cole2017 5 / 7; xiang2021b 12 / 12; seimetz2008 1 / 1;
  liang2022 17 / 17; khilo2012 27 / 43; gould2012 4 / 4; arakawa2013 4 / 4; klein2005 6 / 6; li2013g 4 / 4.
- Privacy findings: 0. Notes: 23 correct (one convention remark, O3).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (189) | 189 | 0 | 0 | 0 |
| markers (189 readable authors) | 189 | 0 | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (245 rows) | 239 | 0 | 6 rows (klein2005 units, F1) | 0 |
| roles (primary / additional / present address) | 245 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (23) | 23 | 0 | 0 | 0 |

## Per-paper findings

- zhang2025h (14; printed, arXiv): EPFL Institute of Physics, Lausanne; EPFL Center of Quantum Science and Engineering,
  Lausanne (CH); Colorado School of Mines, "Departement of Electrical Engineering" (misspelling as printed), Golden, US;
  SKL of Materials for Integrated Circuits as unit of Shanghai Institute of Microsystem and Information Technology,
  Chinese Academy of Sciences (contract form), Shanghai, CN; Norwegian University of Science and Technology,
  Trondheim, NO (acronym NTNU printed after the name, not copied). Asterisk = equal contribution, dagger / double
  dagger / section sign = contact lines: symbols, no entry needed. Printed order differs from the list (list slot 4
  Riemensberger printed 12th): D363 warning, slots by name. Santamaria-Botello / list Santamaría-Botello and Tobias J.
  / Tobias Jan auto-matched. ok.
- shoji2012 (4; single): Tokyo Institute of Technology, Department of Electrical and Electronic Engineering, Tokyo, JP;
  the ward printed before Tokyo kept out of the locality (SH1 ward as locality passes, review-only; Tokyo is the city,
  D288). ok.
- morito2005 (4; prose): "The authors are with" Fujitsu Laboratories Ltd., Atsugi, JP. Author 3 printed Shuich, list
  Shuichi: plain misspelling (D287), explicit slot 3 required (MO1 2 errors). ok.
- phillips2011 (6; printed): Stanford University, Edward L. Ginzton Laboratory, Stanford, US; IMRA America, Inc., Ann
  Arbor, US. Abbreviated printed forms (C. R., J. S., I.) auto-matched to the full list names. ok.
- yang2021a (7; printed, arXiv): University of Virginia ECE and Physics, Charlottesville, US; KAIST Graduate School of
  Nanoscience and Technology and Department of Physics, Daejeon, KR ("South Korea"). Asterisk equal contribution,
  dagger corresponding author: symbols. ok.
- gajda2012 (10; printed): Technische Universitaet Berlin, Fachgebiet Hochfrequenztechnik, Berlin; IHP GmbH, Frankfurt
  (Oder) (city as printed, the D366 rule); Fraunhofer Institute for Telecommunications Heinrich Hertz Institute,
  Berlin; all DE. Author 10 marker after a space; Tillack 1, 2 (GA1 without 2: 2 errors). ok.
- patel2004 (5; prose): three "was with" Agilent Technologies, Inc., Palo Alto statements (P1 / P3 / P5) each followed
  by a "He is now with" present address: Boeing Company with unit Lasers and Electro Optics Systems, Canoga Park
  (P2; city split across the line); City of Hayward with unit Water Pollution Control Facility, Hayward (P4); Pelikan
  Technologies Inc., Palo Alto (P6); statement 4 Venkatesh and Miller, Agilent, Palo Alto (P7). PA1 (P2 as
  affiliation) 2 errors, PA2 (Patel without P1) 4 errors: present addresses and coverage verified. Printed full names
  vs list S. Venkatesh, J. N. Miller auto-matched. ok.
- lomonte2021 (7; printed): University of Muenster Institute of Physics, Muenster; CeNTech - Center for Nanotechnology,
  Muenster; SoN - Center for Soft Nanoscience, Muenster (blocks 2 and 3 printed without a parent org, recorded as
  printed; lit_h74 has the centre as a unit of University of Münster, a different printed form); all DE; every author
  1, 2, 3. ok.
- lukashchuk2024 (11; printed, arXiv): block 1 EPFL LPQM, Lausanne; block 2 prints the lab, then "Switzerland", then
  EPFL, Neuchâtel, CH: unit AQUA + org EPFL with `skip_between: "Switzerland"`. Required (LU1 without it: unit and org
  not contiguous, 2 errors) and verified (LU2 altered value: 4 errors). The only alternative that passes (LU3: org
  AQUA alone) drops EPFL, so the extractor's form is the right data; the value is a country name, which D380 / D410
  did not name (O1). Locality Neuchâtel is the first printed city; the country is printed. Block 3 Purdue University,
  OxideMEMS Lab, West Lafayette, US. Footnotes not on page 1 (later page): asterisk equal contribution, dagger / double dagger
  contact lines (verified). Edoardo Charbon A (D412) and Sunil Ashok / Tobias Jan auto-matched. ok.
- zhao2023 (13; printed, capitals): Nokia Bell Labs, Murray Hill, US (street not recorded); CityU Hong Kong with the
  department & SKL chain, Hong Kong, HK (place printed "Hong Kong, China", D249); University of Pennsylvania, Department
  of Electrical & Systems Engineering, Philadelphia, US; UCF with CREOL, The College of Optics and Photonics, Orlando,
  US. Marker 3 = equal contribution on authors 1-2, dropped (ZH2 without the entry: 2 errors). AL TATE / Alaric Tate:
  short form with the same initial (D287), explicit slot 6 required (ZH1 2 errors). ZH3 (country CN for block 2)
  passes: review-only, HK is correct. ok.
- luo2020 (11; printed): markers on the line after each name in both layers; Nankai University with the MOE key
  laboratory / TEDA institute / school chain, Tianjin; Shanxi University, Collaborative Innovation Center of Extreme
  Optics, Taiyuan; Shandong Normal University, Collaborative Innovation Center of Light Manipulations and Applications,
  Jinan; all CN. Fang Bo 1, 2, 3. Camel-case printed given names (ZhenZhong etc.) matched. ok.
- zhou2023c (7; printed, `p.22 affiliations`): page 1 footnote prints blocks 1 and 3 and refers to the end of the
  article; page 22 author details print all three. Block 1 KAUST Integrated Photonics Lab, Thuwal, SA (province not
  recorded); block 2 Function Hub, The Hong Kong University of Science and Technology (Guangzhou), only the province
  Guangdong as place: locality "" (D288), country CN (the contract's HKUST (Guangzhou) example); block 3 University of
  California + campus Santa Barbara, Institute for Energy Efficiency, Santa Barbara, US (org_ucsb). Recording all
  blocks from the author details is the lit_h04 / lit_h05 / lit_h79 form (ZC4, block 1 from page 1, also passes:
  either form verifies). ZC1 (locality Guangzhou) and ZC3 (country "") pass: review-only, the recorded values are the
  correct ones. Dagger equal contribution, asterisk corresponding: symbols. E. Alkhazraji / John Edward auto-matched.
  ok.
- kita2016 (3; prose): Kita and Yamada with Tohoku University, Graduate School of Engineering, Sendai (org hyphenated
  across the line, joined by the checker); Tang with The University of Tokyo, Department of Electrical Engineering and
  Information Systems, Tokyo; both JP. KI1 (Tang on P1) 5 errors. ok.
- shamsansari2022a (7; printed, arXiv): Harvard University, John A. Paulson School of Engineering and Applied Sciences,
  Cambridge, US; Max-Planck-Institut für Quantenoptik, Garching, DE (street not recorded); HyperLight Corporation,
  Cambridge, US (street not recorded). Detached accents (Picqué, Lončar) written as intended (D282). Footnotes on a
  later page: asterisk equal contribution, dagger / double dagger contact lines (verified). ok.
- cole2017 (5; printed): NIST, Boulder; University of Colorado + campus Boulder, Department of Physics, Boulder; both
  US. The dagger on Del'Haye points to a "Present address" line: block "†", `role: present_address`, National Physical
  Laboratory (NPL), Teddington, GB (postal code not recorded). CO1 (as affiliation) 2 errors; CO2 (block and marker
  removed) 2 errors (the cue then falls into block 2's window), so the block is required. CO3 (no campus) passes,
  review-only. ok.
- xiang2021b (12; prose): four statements: UC + campus Santa Barbara ECE (7 authors, P1); Hewlett Packard Enterprise
  with unit Hewlett Packard Labs, Milpitas (P2; the lit majority form); Intel Corporation, Santa Clara (P3); Nexus
  Photonics, Goleta (P4); all US. Author-to-statement assignment matches the printed subjects (XI1 Huang on P2: 4
  errors). ok.
- seimetz2008 (1; single, slots from header): Fraunhofer Institute for Telecommunications, Heinrich-Hertz-Institut,
  Berlin, DE (one org string, the committed form in 10 blocks; street and postal code not recorded). ok.
- liang2022 (17; prose): 15 authors "are with the Hewlett Packard Labs", Milpitas (org with the leading article as
  printed, D288; matched name:no_article to org_hewlett_packard_labs; LG1 without "the" also passes); Liu and Bowers
  with UC + campus Santa Barbara ECE, Santa Barbara; all US. Marco Fiorentino B is the D412 artefact; Tossoun /
  Cheung / Kurczveil list variants auto-matched. ok.
- khilo2012 (27; printed, slots from header): all 27 names and marker runs checked in both layers. Blocks: MIT
  EECS-and-RLE unit chain, Cambridge; MIT Lincoln Laboratory, Lexington (lit form); MIT Microsystems Technology
  Laboratories, Cambridge; Center for Free-Electron Laser Science as unit of DESY with University of Hamburg in
  more_orgs, Hamburg, DE (the joint "DESY & University of Hamburg" form; KH1 without more_orgs passes, review-only);
  six "Currently with" present-address blocks: Intel Corp. with unit Intel Labs, Santa Clara, US; Masdar Institute of
  Science and Technology, Abu Dhabi, AE; University of Colorado + campus Boulder, US; Synopsys Inc., Pasadena, US;
  Samsung Electronics, country only (KR, locality ""); BBN Technologies, Cambridge, US. KH2 (block 5 as affiliation) 2
  errors. KH3 (Samsung country "") passes, review-only; KR is printed. ok.
- gould2012 (4; printed, slots from header): University of Washington, Department of Electrical Engineering, Seattle;
  University of Delaware, Department of Electrical and Computer Engineering, Newark; both US. Campus box, street,
  building and postal codes printed in the blocks are not recorded. Author 3 marker before the comma. ok.
- arakawa2013 (4; grouped): the IEEE Communications Magazine byline at the end of the page 1 extraction prints
  "Arakawa, The University of Tokyo" and "Nakamura, Urino and Fujita, PETRA": two groups G1 / G2, no unit, city or
  country (country "" correct: AR1 JP 2 errors). AR2 (Arakawa on G2: G1 unused) 1 error, AR3 (Nakamura on G1) 2
  errors. PETRA as printed (acronym only; alias to the PETRA registry org). ok.
- klein2005 (6; prose): five authors with University of Twente, Integrated Optical MicroSystems Group, Enschede, NL;
  Baker with Nortel Networks, Advanced Technology Networks Group, Harlow, GB (county not recorded; "U.K." printed).
  KL1 (Baker on P1) 5 errors. Both units carry the leading "the" of the statement ("are with the ..."), which the lit
  corpus drops in 873 of 875 prose units (patel2004 P4 in this batch drops it; the committed Twente IOMS units have no
  article): imprecise, F1. Edwin J. / Edwin Jan and the abbreviated list forms auto-matched. ok after F1.
- li2013g (4; single, slots from header, arXiv): Georgia Institute of Technology, School of Electrical and Computer
  Engineering; no city or country printed (locality and country "": LI1 US 2 errors). ok.

## Extractor calls (verified)

1. lukashchuk2024 block 2 "Switzerland" in `skip_between`: confirmed (LU1, LU2; LU3 loses EPFL). Novel value kind, O1.
2. zhou2023c all three blocks from the page 22 author details, block 2 province only with empty locality: confirmed
   (committed form; ZC1, ZC3, ZC4 review-only).
3. khilo2012 six "Currently with" present-address blocks; block 4 DESY + more_orgs University of Hamburg: confirmed
   (KH1, KH2).
4. cole2017 dagger as present-address marker (NPL, Teddington, GB): confirmed (CO1, CO2).
5. arakawa2013 grouped, two blocks, no place: confirmed (AR1-AR3). li2013g single block, no place: confirmed (LI1).
6. UC Santa Barbara (zhou2023c, xiang2021b, liang2022) and U. Colorado Boulder (cole2017, khilo2012) as org + campus:
   confirmed; rows map to org_ucsb / org_university_of_colorado_boulder (CO3 review-only).
7. Explicit slots morito2005 Shuich -> 3 and zhao2023 AL TATE -> 6: confirmed and required (MO1, ZH1).
8. seimetz2008, khilo2012, gould2012, li2013g authors from the printed header (`slots_from_header`): confirmed; the
   four are exactly the papers.csv rows with no metadata author list.
9. No street, building, postal code, P.O. box or e-mail text anywhere in the batch, notes included. Confirmed.

## Fixes (exact YAML edits)

F1 applied alone passes `check` with 0 errors / 3 warnings (the base warnings); `header_rows.csv` changes only the
6 klein2005 rows (unit strings), `unmapped_orgs.csv` only the Nortel row's unit, `compare.csv` unchanged. Probe
FIX_W.

- F1 klein2005 (headers.yaml lines 384-385): drop the leading article from both prose units (lit prose-unit form).
  Replace
  `unit: "the Integrated Optical MicroSystems Group"` with `unit: "Integrated Optical MicroSystems Group"`
  and
  `unit: "the Advanced Technology Networks Group"` with `unit: "Advanced Technology Networks Group"`

## Observations (no YAML change)

- O1 `skip_between` value kind: lukashchuk2024 is the first batch to put a country name (not a building / site name,
  D380, or a postal box, D410) in `skip_between`. It is verified, never stored, required for the unit + org form and
  carries no address data. Suggest recording it in DevLog-011 as an accepted use (a place name printed between unit
  and org) so later extractors and audits read it as precedent.
- O2 Known checker gaps reconfirmed, review-only: a wrong but printed country (ZH3 CN for a Hong Kong place), an empty
  country or locality where one is printed (KH3, ZC3), a province-bearing org name read as locality (ZC1), a ward as
  locality (SH1), dropped more_orgs (KH1), dropped campus (CO3) and a parentless org form (LU3) all pass.
- O3 Notes say "asterisk marks the corresponding author" where the asterisk points only to a contact line (gould2012,
  khilo2012, li2013g, phillips2011, gajda2012, shoji2012, zhao2023, lomonte2021); other notes in the same batch say
  "contact lines". Both are the corpus convention and the markers need no entry; no change.

## Lists for the coordinator

- Re-record list: none.
- D412 candidates: lukashchuk2024 #10 "Edoardo Charbon A", liang2022 #16 "Marco Fiorentino B".
- Org round (11 unmapped strings, 26 rows): BBN Technologies, US; Boeing Company, US; CeNTech - Center for
  Nanotechnology, DE (7); City of Hayward, US; Colorado School of Mines, US (2); DESY, DE; IMRA America, Inc., US (2);
  Masdar Institute of Science and Technology, AE (2); Nortel Networks, GB; Pelikan Technologies Inc., US; SoN - Center
  for Soft Nanoscience, DE (7).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE_W | none | 0 errors, 3 warnings; derived files byte-identical | batch as written |
| LU1 / LU2 / LU3 | lukashchuk2024 block 2 without skip_between / altered value / org AQUA alone | 2 / 4 / 0 errors | skip_between required and verified; LU3 loses EPFL |
| MO1 / ZH1 | morito2005 slot 3 / zhao2023 slot 6 removed | 2 / 2 errors | explicit slots required |
| ZH2 / ZH3 | zhao2023 author 1 without dropped 3 / block 2 country CN | 2 / 0 errors | dropped marker required; ZH3 review-only |
| CO1 / CO2 / CO3 | cole2017 dagger block as affiliation / block and marker removed / no campus | 2 / 2 / 0 errors | present address verified and required; CO3 review-only |
| KH1 / KH2 / KH3 | khilo2012 no more_orgs / block 5 as affiliation / Samsung country "" | 0 / 2 / 0 errors | present address verified; KH1, KH3 review-only |
| ZC1 / ZC2 / ZC3 / ZC4 | zhou2023c block 2 locality Guangzhou / block 1 `p.1 footnote` / block 2 country "" / block 1 default locator | 0 / 0 / 0 / 0 errors | review-only; recorded values correct |
| AR1 / AR2 / AR3 | arakawa2013 G2 country JP / Arakawa on G2 / Nakamura on G1 | 2 / 1 / 2 errors | grouped blocks and empty place verified |
| LI1 | li2013g country US | 2 errors | empty country required |
| KL1 / KLU | klein2005 Baker on P1 / P1 unit without "the" | 5 / 0 errors | statements verified; F1 form passes |
| PA1 / PA2 / PA3 | patel2004 P2 as affiliation / Patel without P1 / P4 unit with "the" | 2 / 4 / 0 errors | present address and coverage verified |
| XI1 / KI1 / GA1 | xiang2021b Huang on P2 / kita2016 Tang on P1 / gajda2012 Tillack without 2 | 4 / 5 / 2 errors | subjects and markers verified |
| LG1 | liang2022 org without "the" | 0 errors | either form passes (org article normalized by the matcher) |
| SH1 | shoji2012 ward as locality | 0 errors | review-only; Tokyo correct |
| FIX_W | F1 applied | 0 errors, 3 warnings; only klein2005 rows and the Nortel unmapped row differ | fix safe |
