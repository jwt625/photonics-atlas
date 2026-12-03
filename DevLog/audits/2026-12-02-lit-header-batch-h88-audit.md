---
title: Fresh-context audit of the lit author-affiliation batch lit_h88 (27 papers)
date: 2026-12-02
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h88/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts; DevLog-011 through D916 (D352-D369, D412, D416, D426, D442, D466, D521, D550, D629, D644, D882, D886); D249, D285, D287, D288, D301 from DevLog-008; format from the lit_h87 audit
verdict: GO with F1-F3 (yang2015a Coriant block to the committed one-org form, kudelin2024 JPL block without the parent Caltech, kok2007 suburb-only locality empty); 217 slots audited, 214 recorded + 3 no_header (kudelin2024 list authors not printed) + 2 header-only (slot 0), all correct handling; 0 wrong; 9 imprecise slots (yang2015a #2 #4 #8 #9, kudelin2024 #20 #23 #25, kok2007 #4 #6), all fixed by F1-F3; 0 privacy findings
---

# Lit header batch audit: lit_h88 (2026-12-02)

## Scope

Batch lit_h88: 27 papers. Numbered blocks for 15 (shen2016a, kashiwazaki2020, perez2023, shang2022, sayyah2015,
franken2025a, streshinsky2013a, guidry2021, pavlov2018, yang2015a, song2016b, kudelin2024, miller2015a, duprez2015,
kok2007), single unmarked blocks for 6 (alibart2016, xue2019a,
matsuo2014, patel2015, kikuchi2012, li2012c), IEEE prose footnote statements for 6 (heck2010, kleijn2013, wu2018c,
hsu2020, wang2019c, dehlinger2004). 217 slots (compare.csv), 7 papers `slots_from_header` (heck2010, sayyah2015,
kikuchi2012, kleijn2013, yang2015a, li2012c, duprez2015: exactly the papers.csv rows with `n_authors_meta` 0); 303
rows. Restricted corpus: this record names only authors, orgs, units, cities and countries; no paper text is quoted
and no contact, street, building, site, postal or box text is copied (such spans are named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h88 --corpus lit --codes <id>
  --pdf` (all 27); output in the session scratchpad `h88_audit/show/` only. guidry2021 text.md read past page 1 for
  the footnote legend of the asterisk / dagger (page 5).
- Per slot: printed name vs the `show` author list (or the header order for the 7 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subject names, verb, was / is now / pronoun / clause statements, coverage).
- Committed lit batches grepped for each form question: Jet Propulsion Laboratory (8 committed blocks JPL alone,
  parent not copied; 1 ledezma2022 with Caltech in more_orgs; none with Caltech as org + JPL unit), Coriant (lit_h31
  ma2015 "Coriant Advanced Technology Group" as one org, registry `org_coriant_advanced_technology_group`), district-
  or suburb-only places (lit_h26 hatori2014 Komaba, lit_h51 weng2021 Glasnevin: locality empty, D521 / D644),
  "Key Laboratory of Quantum Information" under USTC (lit_h05, h06, h41, h70, h79: unit), BNRist (lit_h48 own block,
  lit_h62 he2024 two orgs with BNRist printed first, ofc_h08 slash form as Tsinghua unit), Univ. Grenoble Alpes +
  CEA / LETI structured more_orgs (lit_h07, h09, h10, h13, h14, h21), Université Côte d'Azur + CNRS + lab (lit_h01,
  h20, h24, h48, h52), JQI + NIST / University of Maryland (5 blocks), INRS / ITMO forms (lit_h28, h34, h50, h74,
  h76, h78, h79, h82, h83), HPE + Hewlett Packard Labs unit (lit_h04, h16, h39, h55), D301 campus forms.
- All 303 rows of `header_rows.csv` read by paper: roles primary 256, additional 46, present address 1; basis
  printed 213, single 48, prose 42; grade A 303; locators `p.1 header` 243, `p.1 footnote` 60; match name 218, alias
  33, ror 7, unmapped 45. `compare.csv`: 214 `recorded`, 3 `no_header` (kudelin2024 #15 Yizhi Luo, #18 Junwu Bai,
  #22 Lin Chang); 30 rows `order_differs` true (kudelin2024).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, 3+-digit numbers, street, road,
  drive, avenue, suite, building, room, hall, box, P.O., cedex, mail, phone, fax, UMR number, every street / site /
  campus / ward / mail-code token printed in this batch's blocks, provinces and postal-zone tokens, searched by their
  printed spelling and not repeated here). Hits: the two file comments; type words in notes ("street address(es)",
  "postal code(s)", "a ward", "a science-park site name", "a building name", "a campus mail code", "a campus name and
  a site name", "UMR number"); "Hall" inside the name Halliday; "Queensland" inside the org name. No contact, URL,
  postal code, street, building, P.O. box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h88_audit/probes/probe.py` + `variants.py`, scratch `LIT_BASE`, `RunLog` redirected to
  `h88_audit/logs/`; 38 runs: 35 variants, the base write run, the fix write run and one slot write run). BASE_W:
  0 errors, 4 warnings (explicit slots patel2015 #6, pavlov2018 #4, kudelin2024 #14; kudelin2024 printed order);
  derived files byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml` (sha256 e5cbdf88...).
  Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41, before the stamp (22:52): no checker drift. md5 of
  every repo batch file identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | imprecise | wrong |
|---|---|---|---|---|---|---|
| lit_h88 | 27 / 27 | 217 (+2 header-only) | 205 | 3 (kudelin2024 #15, #18, #22 not printed) | 9 (F1-F3) | 0 |

- Papers ok 27, partial 0, unreadable 0; `slots_from_header` 7; `author_list_differs` 1 (kudelin2024); explicit
  slots 4 (patel2015 #6, pavlov2018 #4, kudelin2024 #14, streshinsky2013a #8; the last is redundant, N1); header-only
  authors 2 (kudelin2024 Franklyn Quinlan, Scott A. Diddams, `slot: 0`); present addresses 1 row (heck2010 P3);
  prose papers 6; clause blocks 1 (wu2018c P6); dropped markers 4 (kashiwazaki2020 a, b contact; li2012c 1 x2 equal
  contribution); 15 unmapped org strings (45 rows), 14 / 41 after F1.
- Per paper (slots / rows): alibart2016 9 / 27; shen2016a 9 / 18; heck2010 8 / 9; kashiwazaki2020 8 / 8; perez2023
  6 / 24; xue2019a 3 / 3; shang2022 12 / 13; matsuo2014 6 / 6; patel2015 7 / 7; sayyah2015 8 / 8; franken2025a
  13 / 18; streshinsky2013a 12 / 17; guidry2021 5 / 6; kikuchi2012 1 / 1; kleijn2013 3 / 3; pavlov2018 8 / 12;
  wu2018c 8 / 10; yang2015a 9 / 10; song2016b 5 / 5; kudelin2024 30 / 34; hsu2020 7 / 7; miller2015a 8 / 11;
  li2012c 4 / 4; duprez2015 9 / 21; kok2007 6 / 8; wang2019c 7 / 7; dehlinger2004 6 / 6. Rows unchanged by F1-F3
  (303).
- Privacy findings: 0. Notes: 24 correct, 3 rewritten by F1-F3 (yang2015a, kudelin2024, kok2007), 1 optional
  wording item (guidry2021, N2).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (217 + 2 header-only) | 219 | 0 | 0 | 0 |
| markers (214 printed authors with rows + 2 header-only) | 216 | 0 | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (303 rows) | 294 | 0 | 9 (F1 4 rows, F2 3 rows, F3 2 rows) | 0 |
| roles (primary / additional / present address) | 303 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (27) | 24 | 0 | 3 (F1-F3) | 0 |

## Per-paper findings

- alibart2016 (9; single): one unmarked block printing Université Côte d'Azur, CNRS, Laboratoire de Physique de la
  Matière Condensée, then only the country (France) and an asterisk to the contact line. Org + two plain more_orgs,
  locality "" (no city printed; C9 locality Nice: 2 errors), FR: the committed UCA form. Marc De Micheli vs list
  "Marc de Micheli" matched. ok. Extractor call (9) confirmed.
- shen2016a (9; printed): blocks 1-4 as printed; block 1 Key Laboratory of Quantum Information, Chinese Academy of
  Sciences as unit chain under USTC (C5 without the CAS part: 2 errors, unit / org not contiguous), the five
  committed USTC key-laboratory blocks use the same unit form; block 4 "State Key Laboratory for Mesoscopic Physics
  and School of Physics" whole chain, Peking University, Beijing, CN ("People's Republic of China"). C.-L. Zou 1, 2,
  3; Y.-F. Xiao 4 only; asterisk / dagger to contact lines. ok. Call (6) confirmed.
- heck2010 (8; prose, header slots): statement 1 (Heck, Chen, Liang, Bowers) University of California Santa Barbara
  without comma -> org + campus Santa Barbara, locality Santa Barbara, US; statement 2 A. W. Fang "was with" the ECE
  department, same campus (affiliation of the work, P2; H1 as present address: 3 errors); pronoun statement 3 "He is
  now with" Aurrion LLC, Santa Barbara, US, present address (H2 as affiliation: 2 errors; H3 Fang without P3: 3
  errors); statement 4 (Koch, Park, Sysak) Photonics Technology Laboratory, Intel Corporation, Santa Clara, US.
  ok. Call (11) confirmed.
- kashiwazaki2020 (8; printed): markers printed with a closing parenthesis; NTT Device Technology Labs, NTT
  Corporation, Atsugi, JP (street and prefecture not recorded); Department of Applied Physics, School of Engineering,
  The University of Tokyo, Tokyo, JP (ward not recorded). Letter markers a (Kashiwazaki) and b (Furusawa) point to
  the two contact lines: `dropped_markers` required (K1 without: 2 errors). ok. Call (10) confirmed.
- perez2023 (6; printed): block 1 Joint Quantum Institute + NIST / University of Maryland, College Park, US (the 5
  committed JQI blocks); block 2 Microsystems and Nanotechnology Division, NIST, Gaithersburg, US. Grégory / Gregory
  T. Moille, Feng / Feng Lei Zhou matched by name. ok.
- xue2019a (3; single): one block Department of Electronic Engineering, BNRist (full name), Tsinghua University,
  Beijing, CN. Recorded as one unit chain under Tsinghua University. Probes: X1 (department unit + BNRist plain
  more_orgs) 2 errors (unit / org not contiguous); X3 (department only) 2 errors; X2 (BNRist org + Tsinghua plain
  more_orgs, department dropped) 0 errors. The recorded chain is the only passing form that keeps the printed
  department, and it matches the contract's "copy the whole sub-unit chain" and the ofc_h08 slash-form record; lit_h62
  he2024 (two orgs) prints BNRist first, a different layout. The rows map to `org_tsinghua_university` only; BNRist
  (a registry org) is not linked (O3). ok. Call (5) confirmed.
- shang2022 (12; printed): University of California Santa Barbara without comma (blocks 1, 2) -> org + campus;
  IQE, Inc., Greensboro; "RF SUNY Polytechnic Institute", Albany as printed (C1 without "RF": 2 errors, the printed
  block starts with it); NAsPIII/V GmbH, Marburg, DE. Daggers equal contribution, asterisk corresponding author
  (symbols, no entry needed). Mukul Debnath vs list Mukul C Debnath matched. ok. Calls (7), (8) confirmed.
- matsuo2014 (6; single): NTT Photonics Laboratories, NTT Corp., Atsugi, JP (unit before org; street, prefecture,
  postal code not recorded). ok.
- patel2015 (7; single): Photonic Systems Group, Department of Electrical and Computer Engineering, McGill
  University, Montréal, CA. "Mohamed Osman" -> slot 6 Mohamed H. Morsy-Osman: name-part variant (D287), S1 without
  the slot: 2 errors. Samir Ghosh vs Samir Kumar Ghosh matched. ok. Call (3) confirmed.
- sayyah2015 (8; printed, header slots): HRL Laboratories, Malibu; Princeton Optronics, Trenton (street addresses
  not recorded). ok.
- franken2025a (13; printed, footnote): 9 blocks in the page-1 footnote, The Netherlands split over lines in
  several blocks (NL accepted); TOPTICA Photonics SE, Gräfelfing, DE; ETH Zurich Department of Physics / Quantum
  Center, Zurich, CH; markers read on both layers (some on separate lines in the text layer): all 13 authors match.
  "A. R. do Nascimento Jr" vs list "A. R. do Nascimento", "K.-J. Boller" vs "Klaus J. Boller" matched. ok.
- streshinsky2013a (12; printed): IME, Singapore (A*STAR parent with expansion, science-park site name not copied);
  NUS and University of Delaware ECE departments; EastWest Photonics PTE LTD, Singapore (street, unit number and
  building name not recorded). "Edward Koh Sing Chee" -> slot 8 Edward Sing Chee Koh: the same name parts in another
  order; S4 without the slot: 0 errors, `compare.csv` slot 8, so the explicit slot is redundant (N1). ok.
  Call (3) confirmed.
- guidry2021 (5; printed): E. L. Ginzton Laboratory, Stanford University, Stanford, US; Max-Planck-Institute for
  Quantum Optics, Garching, DE (street, postal code not recorded; kept as printed, unmapped). Asterisk / dagger
  legend printed at the end of the main text (page 5): asterisk equal contribution, dagger a contact line; the note
  calls the dagger "the corresponding author" (N2, optional). "Jelena Vuckovic A" list artefact (D412). ok.
- kikuchi2012 (1; single, header slot): Department of Electrical Engineering and Information Systems, The
  University of Tokyo, Tokyo, JP (ward, street, postal code not recorded). ok.
- kleijn2013 (3; prose, header slots): "The authors are with" COBRA Research Institute, Eindhoven University of
  Technology, Eindhoven, NL. ok.
- pavlov2018 (8; printed): postal codes printed before the cities (not recorded); Russian Quantum Center,
  Skolkovo; MIPT, Dolgoprudny; Samsung R&D Institute Russia + unit SAIT-Russia Laboratory (unit printed after the
  org), Moscow; Faculty of Physics, M.V. Lomonosov Moscow State University, Moscow; all RU. "A. S. Voloshin" -> slot
  4 Andrey Voloshin (distinctive family name, missing middle initial, D369; lit_h77 kondratiev2017 precedent); S2
  without: 2 errors. G. Lihachev vs G. V. Lihachev matched. ok. Call (3) confirmed.
- wu2018c (8; prose): statements 1-4 as recorded (Swinburne Centre for Micro-Photonics, Hawthorn, AU; RMIT School
  of Engineering, Melbourne, AU; City University of Hong Kong Department of Physics, Hong Kong, HK; SKL of Transient
  Optics and Photonics, Xi'an Institute of Optics and Precision Mechanics, Chinese Academy of Sciences, Xi'an, CN).
  Statement 5 (Morandotti) prints "INSR-Énergie, Matériaux et Télécommunications" (misprint of INRS in both layers;
  C3 with INRS: 8 errors, so it stays as printed), Varennes, CA; then a bare ", with" the National Research University
  of Information Technologies, Mechanics and Optics, St. Petersburg, Russia; then "and also with" the Institute of
  Fundamental and Frontier Sciences, UESTC, Chengdu, CN. The checker's clause anchor (`CLAUSE_RE`) needs "and" or
  "also": W1 (ITMO as its own clause block) 2 errors. The structured more_orgs member on P5 is the only passing form
  that records ITMO with its own place (W3 plain string: 0 errors but ITMO would get Varennes / CA; W2 member
  dropped: 0 errors, gap). Consequence: the ITMO row has role primary (org_k 2 of P5) where a clause would give
  additional (O1). UESTC as P6 `clause: true` required (W5 without: 4 errors; W6 Morandotti without P6: 3 errors). Thach G. Nguyen vs
  Thach Giang Nguyen matched. ok. Calls (1), (7) confirmed.
- yang2015a (9; printed, header slots): block 2 printed "Coriant Advanced Technology Group", New York, US. The
  extractor split it into org Coriant + unit Advanced Technology Group: 4 rows unmapped. The committed lit_h31 ma2015
  record keeps the printed name as one org and the registry holds it (`org_coriant_advanced_technology_group`,
  curated batch_10, no Coriant parent in the registry). F1 (4 rows now map). Other blocks: Delaware ECE, Newark;
  Columbia EE, New York; BAE Systems, Manassas (street not recorded). Call (4) not confirmed: F1.
- song2016b (5; printed): Electrical and Computer Engineering Dept., University of California, Santa Barbara ->
  org + campus + locality Santa Barbara (lit_h84 guo2013 form); M/A-COM Technology Solutions, Ithaca, US; McGill
  Institute for Advanced Materials, McGill University, Montréal, CA. ok.
- kudelin2024 (30 list slots, 29 printed; printed): 9 blocks. Block 2 "University of Colorado Boulder" (no comma)
  and block 9 "University of Colorado, Boulder" both org + campus Boulder (C6 one-string org: 0 errors, neutral; the
  campus form is the committed one), block 2's campus mail code not recorded; block 4 University of California, Santa
  Barbara org + campus. Block 7 prints "Jet Propulsion Laboratory, California Institute of Technology, Pasadena":
  recorded as org Caltech + unit JPL, mapping #20 Wei Zhang, #23 Iltchenko, #25 Matsko to `org_caltech`. Every
  committed JPL block records JPL alone (parent not copied, D416; lit_h81 F1 nehra2022), which maps to
  `org_jet_propulsion_laboratory`: F2. "Sam Halliday" -> slot 14 Samuel Halladay (nickname + spelling variant,
  initials agree, D287; S3 without: 1 error). Franklyn Quinlan and Scott A. Diddams printed, not in the list:
  `slot: 0` (S5 without: 1 error); Yizhi Luo, Junwu Bai, Lin Chang listed, not printed (no_header);
  `author_list_differs` required (S6 without: 1 error). Printed order differs from the list (warning). The note says
  "blocks 4" (typo, fixed in F2). Calls (3), (8) confirmed; block 7 F2.
- hsu2020 (7; prose): "The authors are with the WMG, University of Warwick, Coventry, U.K." -> org University of
  Warwick, unit WMG, GB (no Warwick org in the registry: unmapped, org round). ok.
- miller2015a (8; printed): Cornell School of ECE / School of Applied and Engineering Physics / Kavli Institute at
  Cornell for Nanoscale Science, Ithaca; Faculty of Physics, University of Vienna, Vienna, AT. Markers on both layers.
  ok.
- li2012c (4; single, header slots): T. J. Watson Laboratory of Applied Physics, Caltech, Pasadena, US; marker 1 on
  Jiang Li and Hansuek Lee points to the equal-contributors line: `dropped_markers` (L2 as an affiliation marker: 1
  error; L1 without the entry: 0 errors, D285 single-block "1" rule, so the entry is optional but correct). ok.
  Call (10) confirmed.
- duprez2015 (9; printed, header slots): block 1 Univ. Grenoble Alpes + structured more_orgs CEA / unit LETI,
  Grenoble, FR (committed form in 7 batches; C7 plain strings: 0 errors, neutral), campus and site names before the
  city not recorded; block 2 "ST Microelectronics", Crolles, FR as printed (C4 STMicroelectronics: 0 errors, the checker folds the
  space; the printed spaced form is kept, alias in the org round); block 3
  Université de Lyon + INL, CNRS, Ecole Centrale de Lyon, Ecully, FR (UMR number not recorded). ok. Calls (7), (11)
  confirmed.
- kok2007 (6; printed): Department of Materials, Oxford University, Oxford, GB; Hewlett-Packard Laboratories,
  Bristol, GB (street and a locality before the city not recorded); National Institute of Informatics, Tokyo, JP;
  Centre for Quantum Computer Technology, University of Queensland, "St. Lucia, Queensland", AU; Hearne Institute
  ..., LSU, Baton Rouge, US; Institute for Quantum Studies, Department of Physics, Texas A&M University, US with no
  city (locality ""; C8 College Station: 2 errors). Block 4: St. Lucia is a suburb (the university's district), no
  city printed. The accepted rulings for a district-only place (lit_h26 hatori2014 Komaba, D521; lit_h51 weng2021
  Glasnevin, D644 F2) record locality "" and name the district in the note: F3. Calls (9) block 6 confirmed, block 4
  F3.
- wang2019c (7; prose): "The authors are with Hewlett Packard Labs, Hewlett Packard Enterprise, Palo Alto" -> org
  HPE, unit Hewlett Packard Labs, US (committed form, lit_h04 / h16 / h39 / h55). "Marco Fiorentino B" list artefact
  (D412). ok.
- dehlinger2004 (6; prose): statement 1 G. Dehlinger "is with Infineon Technologie, Villach, Austria" (printed
  without the final s in both layers; C2 "Technologies": 4 errors), AT; statement 2 IBM T. J. Watson Research Center,
  Yorktown Heights, US. Steven J. Koester / S. J. Koester, Q. C. Ouyang / Q. Ouyang matched. ok. Call (7) confirmed.

## Fixes (exact YAML edits)

All in `data/_staging/people/lit_headers/lit_h88/headers.yaml`.

F1 (yang2015a block 2, committed one-org form; rows map to the registry org). Line 292, replace

```
    - {marker: "2", basis: printed, org: "Coriant", unit: "Advanced Technology Group", locality: "New York", country: "US"}
```

with

```
    - {marker: "2", basis: printed, org: "Coriant Advanced Technology Group", locality: "New York", country: "US"}
```

and in the note on line 289 replace

```
block 2 printed as Coriant Advanced Technology Group (org Coriant, unit Advanced Technology Group);
```

with

```
block 2 Coriant Advanced Technology Group recorded as one org name (lit_h31 ma2015 form, registry org);
```

F2 (kudelin2024 block 7, D416 parent rule: JPL alone, as the 8 committed JPL blocks). Line 331, replace

```
    - {marker: "7", basis: printed, org: "California Institute of Technology", unit: "Jet Propulsion Laboratory", locality: "Pasadena", country: "US"}
```

with

```
    - {marker: "7", basis: printed, org: "Jet Propulsion Laboratory", locality: "Pasadena", country: "US"}
```

and in the note on line 323 replace

```
and blocks 4 University of California, Santa Barbara (org + campus, D301);
```

with

```
and block 4 University of California, Santa Barbara (org + campus, D301); block 7 prints the parent California Institute of Technology after the Jet Propulsion Laboratory (not copied, D416);
```

F3 (kok2007 block 4, suburb-only place: locality empty, D521 / D644). Line 435, replace

```
locality: "St. Lucia"
```

with

```
locality: ""
```

and in the note on line 430 replace

```
block 4 prints St. Lucia as the place (first printed place);
```

with

```
block 4 prints only the suburb St. Lucia as place (locality empty, D521 / D644);
```

Probe of the batch with F1-F3 applied (FIX_W, write run on a scratch copy): 0 errors, 4 warnings (unchanged); rows
303 (unchanged): yang2015a #2 #4 #8 #9 Coriant Advanced Technology Group -> `org_coriant_advanced_technology_group`
(was unmapped); kudelin2024 #20 #23 #25 Jet Propulsion Laboratory -> `org_jet_propulsion_laboratory` (was
`org_caltech`); kok2007 #4 #6 locality "" (org mapping unchanged). `compare.csv` header_org_ids change accordingly
(outcomes unchanged: 214 recorded, 3 no_header); `unmapped_orgs.csv` loses the Coriant line (15 -> 14 strings).
After applying, re-run `uv run python scripts/ofc_headers.py check lit_h88 --corpus lit`.

No other required fix: no slot, marker, role, locator or other field is wrong.

### Optional (not required)

- N1 streshinsky2013a #8: `slot: 8` is redundant (S4: matched by name to slot 8, 0 errors, no warning). D629 (h49
  F2 / F3) removed redundant explicit slots, D550 kept them; either is accepted. If removed: line 209
  `{name: "Edward Koh Sing Chee", markers: ["1"], slot: 8}` -> `{name: "Edward Koh Sing Chee", markers: ["1"]}`.
- N2 guidry2021 note (line 217): "asterisks mark equal contribution, dagger the corresponding author" -> "asterisks
  mark equal contribution, the dagger a contact line (legend printed at the end of the main text, page 5)".

## Observations (no YAML change)

- O1 Checker gap: a bare ", with <org>" after the first block of a prose statement (no "and" / "also") is not a
  clause anchor (`CLAUSE_RE`), so wu2018c ITMO can only be recorded as a structured more_orgs member (role primary,
  org_k 2) rather than a clause block (role additional). Candidate: accept ", with" as a clause anchor when it
  follows a country / place of the same statement, then re-record wu2018c P5 as P5 + clause.
- O2 Checker quirk confirmed: `unmapped_orgs.csv` keys an unmapped structured more_orgs member by the block's
  country (`unmapped[(org, xo.unit, x.country)]`, `scripts/ofc_headers.py` line 1899) instead of the member's
  (`xo.country`): wu2018c ITMO is RU in `header_rows.csv` but listed under CA. `aggregate` reads `header_rows.csv`, so
  `org_requests.csv` gets RU; cosmetic, fix with `xo.country`.
- O3 xue2019a: the unit-chain record maps only to Tsinghua; BNRist (registry org) is lost for these 3 slots. The
  checker cannot verify a two-org form when the department precedes BNRist (X1). Org-round or contract question, not
  a batch fix.
- O4 Known gaps reconfirmed, review-only: a structured more_orgs member's wrong country passes (W4 ITMO country CA:
  0 errors), a dropped more_orgs member passes (W2), a ward as locality passes (C11), a district / suburb as locality
  passes (F3 either way).
- O5 Misprints kept as printed (checker requires them): "INSR-" (wu2018c), "Infineon Technologie" (dehlinger2004);
  "RF SUNY Polytechnic Institute" (shang2022) and "ST Microelectronics" (duprez2015) are printed forms. Aliases in
  the org round; never corrected in the YAML.

## Lists for the coordinator

- D412 author-list correction candidates: guidry2021 #5 "Jelena Vuckovic A", wang2019c #6 "Marco Fiorentino B".
- D426 review list: patel2015 #6 (Osman / Morsy-Osman), pavlov2018 #4 (A. S. / Andrey Voloshin), kudelin2024 #14
  (Sam Halliday / Samuel Halladay), streshinsky2013a #8 (name-part order).
- Header-only authors (local list): kudelin2024 Franklyn Quinlan, Scott A. Diddams.
- Org round (14 unmapped strings after F1, 41 rows): Aluvia Photonics B.V.; HRL Laboratories; INSR-Énergie,
  Matériaux et Télécommunications (INRS misprint); Infineon Technologie; LSU (+ Hearne Institute unit); Laboratoire de
  Physique de la Matière Condensée; M/A-COM Technology Solutions; Max-Planck-Institute for Quantum Optics (registry
  has Max Planck Institute of Quantum Optics); National Research University of Information Technologies, Mechanics
  and Optics (RU; registry ITMO University); Oxford University; Princeton Optronics; ST Microelectronics; University
  of Maryland (JQI block); University of Warwick (+ WMG).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE_W | none | 0 errors, 4 warnings; derived files byte-identical to the stamped ones | batch as written |
| FIX_W | F1-F3 | 0 errors, 4 warnings; rows 303; 9 rows change org id / locality as listed | fixes pass |
| F1 / F2 / F3 | each fix alone | 0 / 0 / 0 errors | fixes pass singly |
| C10 | yang2015a split form + empty more_orgs | 0 errors | the split form passes; F1 is a consistency / mapping fix |
| W1 | wu2018c ITMO as clause block P7 | 2 errors | bare ", with" not a clause anchor (O1) |
| W2 / W3 / W4 | ITMO member dropped / plain string / country CA | 0 / 0 / 0 errors | review-only gaps; structured RU form is the correct one |
| W5 / W6 | UESTC block without `clause` / Morandotti without P6 | 4 / 3 errors | clause and its carrier required |
| C3 | wu2018c "INRS-" instead of printed "INSR-" | 8 errors | misprint must stay as printed |
| S1 / S2 / S3 | no explicit slot patel2015 / pavlov2018 / kudelin2024 Halliday | 2 / 2 / 1 errors | explicit slots required |
| S4 (+ S4_W) | no explicit slot streshinsky2013a | 0 errors; slot 8 by name | redundant slot (N1) |
| S5 / S6 | Quinlan without `slot: 0` / no `author_list_differs` | 1 / 1 errors | header-only handling required |
| X1 / X2 / X3 | xue2019a dept + BNRist more_orgs / BNRist org + Tsinghua / dept-only unit | 2 / 0 / 2 errors | unit chain is the only passing form keeping the department (O3) |
| K1 | kashiwazaki2020 #1 without dropped "a" | 2 errors | contact markers verified |
| L1 / L2 | li2012c #1 without dropped "1" / "1" as affiliation marker | 0 / 1 errors | entry optional (single-block rule), correct |
| H1 / H2 / H3 | heck2010 P2 present address / P3 affiliation / Fang without P3 | 3 / 2 / 3 errors | was-with, now-with roles and coverage verified |
| C1 | shang2022 "SUNY Polytechnic Institute" without "RF" | 2 errors | printed block start verified |
| C2 | dehlinger2004 "Infineon Technologies" | 4 errors | printed form verified |
| C4 / C7 | duprez2015 STMicroelectronics / plain CEA, LETI | 0 / 0 errors | neutral; printed / committed forms kept |
| C5 | shen2016a unit without ", Chinese Academy of Sciences" | 2 errors | whole unit chain required |
| C6 | kudelin2024 block 2 org "University of Colorado Boulder" | 0 errors | neutral; campus form is committed |
| C8 / C9 | kok2007 block 6 College Station / alibart2016 Nice | 2 / 2 errors | empty localities required |
| C11 | kashiwazaki2020 block 2 ward as locality | 0 errors | review-only gap (O4) |
