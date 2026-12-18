---
title: Fresh-context audit of the lit author-affiliation batch lit_h133 (16 papers)
date: 2026-12-18
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders, probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected; aggregate and the people build not run; no network; one read-only `git status` on the batch path, no git writes)
scope: data/_staging/people/lit_headers/lit_h133/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011; committed batches as precedents
verdict: GO with F1-F3; F1 drops a campus site name from hennessy2007 block 1 (field, note and 8 derived rows; D380 / D742 site-name class), F2 and F3 are note-only; 88 of 88 slots recorded; 96 rows; 0 wrong names, slots, markers, units, places or roles
---

# Lit header batch audit: lit_h133 (2026-12-18)

## Scope and method

- 16 papers, all `ok`; 8 `slots_from_header`; 88 authors / slots, 37 blocks, 96 rows. Paper order equals papers.csv.
- Every paper printed with `ofc_headers.py show ... --pdf`; page 1 of mair2001, hennessy2007, baxter2006 and pascar2015
  (the non-prose layouts) also read on page renders. The 12 prose papers read statement by statement in both layers.
- Probes on scratch copies (`h133_audit/probe.py`, `mkfix.py`). BASE: 0 errors, 1 warning (baxter2006 explicit slot 2),
  the three derived CSV files and check_stamp.txt byte-identical to the batch; check_stamp matches headers.yaml (sha256
  adf99dbc...); batch md5 unchanged afterwards.
- Address / contact scan of all batch files: no street, building, room, postal code, P.O. box, e-mail, phone or URL,
  notes included (only the type words "street address" / "postal code" / "building"). One campus site name is stored
  (hennessy2007, F1).

## Counts

| field | ok | to fix |
|---|---|---|
| name / slot / order (88) | 88 | 0 |
| markers (88 authors) | 88 | 0 |
| blocks: unit, more_orgs, locality, country, role, locator, clause (37) | 37 | 0 |
| blocks: org / campus (37) | 36 | 1 (hennessy2007 block 1: F1) |
| notes (16) | 14 | 2 (hennessy2007: F1, F2; bai2017: F3) |

- Rows: primary 88, additional 7, present address 1; basis prose 70, printed 11, single 11, layout 4; grade A 92,
  grade B 4 (mair2001 layout block); match name 60, name:no_article 4, ror 5, alias 3, unmapped 24 (8 org strings).
- Header-slot counts, counted on the page (8 papers, 39 names): mair2001 4, hennessy2007 9, nedeljkovic2015 6,
  padmaraju2014a 5, wang2015g 4, zong2015 4, dwivedi2015a 3, pascar2015 4. All agree with the YAML and the notes.

## Findings per paper

- mair2001 (4, header): see ruling 2. ok.
- hennessy2007 (9, header): 9 names, markers 1,2 / 1 / ... / 2 / 1 as printed; asterisks are the equal-contribution
  symbol (ignored, correct). Block 1: F1. Block 2: see ruling 3. Note: F1, F2.
- xie2020c (9, list): three statements, Harbin Institute of Technology (Shenzhen) kept with its parenthesized campus
  (D301); authors 1-5 and 9 / 6 / 7-8 assigned as printed. ok.
- zhao2021a (5, list): statement 1 authors 1, 2, 4; statement 2 authors 3, 5 plus the Ningbo Research Institute clause
  (clause block P3, Ningbo). ok.
- nedeljkovic2015 (6, header): Southampton 1, 3, 6; Institute of Optics + Spanish National Research Council (unit
  chain, maps by ROR to CSIC) for author 2; National Research Council Canada, Ottawa for authors 4, 5. ok.
- wohlfeil2016 (6, list): Zuse Institut Berlin (author 1); Institut für Hochfrequenztechnik/Photonics, Technische
  Universität Berlin (2, 3, 4, 6); the IHP legal name with its legal form, Frankfurt (5). ok; optional N1.
- gao2016 (4, list): statements 1 and 2 each with an "and also with" clause (P2, P4), statement 3 for author 4. Places
  West Melbourne, Parkville, Stanford as printed first. ok.
- bai2017 (4, list): one "The authors" statement, Peking University with the laboratory and school chain. Rows ok;
  note F3.
- nespola2018 (7, list): five statements in printed order; authors 4 and 6 share statement 3, author 5 is the "was with"
  statement 4 (affiliation of the work, role affiliation). See ruling 4. ok.
- padmaraju2014a (5, header): Columbia 1, 2, 5; Cornell 3, 4. ok.
- wang2015g (4, header): one "The authors" statement, McGill University, Montréal, CA. ok.
- zong2015 (4, header): one "The authors" statement, Transmission Technology Research Department, Huawei Technologies
  Company, Ltd., Shenzhen. ok.
- dwivedi2015a (3, header): statement 1 authors 1, 2; statement 2 author 3 plus the Luceda Photonics clause
  (Dendermonde). Ghent University-imec kept as printed (D426), maps to both orgs. ok.
- lu2015d (7, list): one "The authors" statement, Shanghai Jiao Tong University with the laboratory and department
  chain. ok.
- baxter2006 (7, list): see ruling 5. ok.
- pascar2015 (4, header): see ruling 6. ok.

## Rulings on the extractor's calls

1. hennessy2007 block 1, ETH with campus "Hönggerberg" (D301): not confirmed, F1. The printed site follows "ETH" without
   a comma and names a campus site of one institution in the same city, not a distinct institution or a homonym. D301
   was written for UC Davis, CUHK Shenzhen, IIT Delhi type campuses; the committed precedents for a campus site of one
   institution leave it out: lit_h27 sun2021 (Southeast University - Sipailou Campus, campus not recorded, D522) and the
   lit_h65 notes that say "a campus site name" instead of naming the site (D742 F2 / F3; D699 treated a stored site name
   as a privacy fix, D380). Recording it stores the site name in `campus`, in the note and in 8 derived rows plus
   unmapped_orgs.csv ("ETH, Hönggerberg"), and by D301 it would never fall back to ETH Zurich. Both forms are unmapped
   today (probes E_nocampus, E_joined: 0 errors); after F1 the org round sees the string "ETH" (CH, Zurich), an alias
   candidate for org_eth_zurich. The building and room code is correctly absent from every field.
2. mair2001: confirmed. The block is printed without a marker under the author line, and the only printed marker
   (1, author 1) points to the Present address footnote, so the unmarked block is a D286f `layout` block (grade B) and
   author 1 gets it as primary plus the present address: the lit_h92 park2005 form. `basis: single` also passes
   (MA_single, checker gap of D727) but would claim grade A for an inferred grouping. Role affiliation on block 1 fails
   (MA_aff); dropping the block fails (MA_nopa). Institute before the university, Wien, AT as printed; street and postal
   code absent.
3. hennessy2007 block 2: confirmed. "University of California, Santa Barbara" with campus Santa Barbara and locality
   Santa Barbara, country "" (only "California" and a postal code follow): the lit_h102 derickson1992 form (same print,
   committed with country empty). "US" fails (HE_us). Without the campus the rows are unmapped (HE_nouccampus); with it
   they map to org_ucsb. Locality empty would also pass (HE_uclocempty); the committed UCSB blocks use Santa Barbara.
4. nespola2018 statement 4: confirmed. "S. Anderson was with CISCO System, Inc." is the affiliation of the work (lit
   contract), recorded as its own block P4 (two statements with the same org are two blocks). Role present_address fails
   (NE_pa); merging author 5 into statement 3 fails (NE_merge). "CISCO System, Inc." kept as printed (the misprinted
   company name; org round).
5. baxter2006: confirmed. Single unmarked block; the building name and the technology park between the company and the
   suburb are not recorded (note does not name them); locality Eveleigh, the first printed place (Sydney is not printed,
   BX_loc fails). Slot 2: printed "Steven Frisken", list "Steve Frisken": short form of the same given name with the same
   initial, a D287 nickname / name-part case; without the explicit slot the checker fails (BA_noslot). This is the
   batch's one warning, as intended. Other list forms (Glenn W. Baxter, Ian G. Clarke, A. Bartos, S Poole) match by name.
6. pascar2015: confirmed. Single unmarked block, "Department of Applied Physics, The Hebrew University of Jerusalem,
   Israel": no separate city, so locality "" (lit_h131 wang2007 Baltimore County ruling). "Jerusalem" passes (PA_jer)
   only because it is inside the org name; do not use it.
7. "and also with" clauses (zhao2021a P3, gao2016 P2 / P4, dwivedi2015a P3): confirmed as separate `clause: true`
   blocks (D366); removing `clause` fails (DW_noclause, GA_noclause).
8. Unmapped strings (org round, no YAML change beyond F1): "CISCO Photonics Italy Srl" (1 row) and "CISCO System, Inc."
   (3) are Cisco entities (registry org_cisco exists); "ETH, Hönggerberg" (8; "ETH" after F1); "Engana Pty Ltd" (7);
   "Harvard-Smithsonian Center for Astrophysics" (1, present address); "Innovations for High-Performance Microelectronics
   Gesellschaft mit beschränkter Haftung" (1; the registry holds the IHP Leibniz institute and IHP Solutions GmbH
   separately, so the org round must pick one, not alias blindly); "Istituto Superiore Mario Boella" (2); "Zuse Institut
   Berlin" (1). All eight are printed as recorded.

## Fixes

- F1 hennessy2007 block 1 (field, note; 8 rows). Replace

      - {marker: "1", basis: printed, org: "ETH", campus: "Hönggerberg", unit: "Institute of Quantum Electronics", locality: "Zurich", country: "CH"}

  with

      - {marker: "1", basis: printed, org: "ETH", unit: "Institute of Quantum Electronics", locality: "Zurich", country: "CH"}

  and in the note replace

      block 1 prints ETH with the campus name Hönggerberg (recorded as campus, D301) followed by a building and room code (not recorded)

  with

      block 1 prints ETH followed by a campus site name and a building and room code (not recorded; ETH is one institution, not a D301 campus: lit_h27 sun2021, lit_h65 site-name notes)

- F2 hennessy2007 note: the name split across lines is S. Fält, author 7 (Gulde is author 6). Replace

      9 printed names (author 6 name split across lines)

  with

      9 printed names (author 7 name split across lines)

- F3 bai2017 note: the list forms of authors 2 and 4 differ from the page and the note does not say so (precedent notes
  record name-order swaps, e.g. "author 1 printed Yu Xue, author list Xue Yu (name-order swap, matched by name)"). Replace

      the laboratory and the school are printed before Peking University (unit chain); membership designations

  with

      the laboratory and the school are printed before Peking University (unit chain); author 2 printed Lu Liu, author list Liu Lü (name-order swap, matched by name); author 4 printed Zhiping Zhou, author list Zhiping James Zhou (additional given name in the list); membership designations

- N1 (optional) wohlfeil2016 note: "IHP" is not printed on the page. Replace

      statement 3 prints the full company name of IHP with its legal form

  with

      statement 3 prints the full company name with its legal form

F1-F3, with or without N1: 0 errors, 1 warning (baxter2006 slot 2), 96 rows, compare.csv unchanged; header_rows.csv and
unmapped_orgs.csv change only in the 8 hennessy2007 block-1 rows ("ETH, Hönggerberg" -> "ETH", still unmapped); the site
name then appears in no batch file. Notes alone (F1 note part, F2, F3) leave all three CSV files byte-identical. After
the edit rerun `check lit_h133 --corpus lit` so the stamp and the derived files match.

## Observations (no YAML change)

- O1 bai2017 slot 2 ("Lu Liu" vs "Liu Lü") is matched by the checker as a swapped-order name; with an accent in the list
  form and an ambiguous family name, it belongs on the D426 review list (zhang2022b class), not the D412 correction list.
- O2 The 8 `slots_from_header` papers have no metadata author list; the merge treats such slots as flagged (D352).
- O3 Checker gaps seen again (already listed in D727): `single` accepted for a block next to a marked present-address
  block (MA_single); a locality accepted when printed only inside the org name (PA_jer).
- O4 The `show` contact masking leaves the domain tail of one contact line unmasked in wohlfeil2016 where the
  contact wraps across lines. Display only: nothing reaches the batch files (scan clean). Owner list for the masker.

## Probe table

| probe | change | result |
|---|---|---|
| BASE | none | 0 errors, 1 warning; derived files byte-identical |
| FIX / FIX_N1 | F1 + F2 + F3 / and N1 | 0 errors, 1 warning, 96 rows; 8 hennessy2007 rows "ETH" |
| NOTEONLY | F1 note part, F2, F3 | 0 errors; the three CSV files byte-identical |
| E_nocampus / E_joined | org "ETH" / "ETH Hönggerberg", no campus | 0 errors / 0 errors, both unmapped |
| MA_single | mair2001 block basis single | 0 errors (checker gap); ruling 2 keeps layout |
| MA_aff / MA_nopa | present address as affiliation / block dropped | 2 / 2 errors |
| HE_us / HE_nouccampus / HE_uclocempty | UCSB country US / no campus / locality empty | 2 errors / 0 errors, unmapped / 0 errors |
| BA_noslot / BX_loc | no explicit slot 2 / locality Sydney | 2 / 2 errors |
| NE_pa / NE_merge | P4 present address / author 5 on statement 3 | 3 / 4 errors |
| PA_jer | pascar2015 locality Jerusalem | 0 errors (checker gap); ruling 6 keeps empty |
| DW_noclause / GA_noclause | clause flag removed | 4 / 4 errors |

## Verdict

GO after F1-F3. Every name, slot, marker, unit, place, country and role matches the page, and the extractor's calls hold
except the ETH campus: F1 removes a campus site name that the committed precedents keep out of fields, notes and rows.
F2 and F3 are note corrections.
