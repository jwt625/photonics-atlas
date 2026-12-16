---
title: Fresh-context audit of the lit author-affiliation batch lit_h128 (17 papers)
date: 2026-12-15
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders, probe copies and probe logs; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h128/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011; the metadata record of tan2023a in cache/literature/merged.jsonl; committed batches as precedents; format from the lit_h127 audit
verdict: GO; F1-F3 are note-only corrections (no row changes); 137 slots audited, 136 recorded, 1 no_header (sysak2011 #8, correct handling); 3 printed authors outside the metadata list (tan2023a, slot 0, correct handling); 159 rows; 0 wrong rows; 0 privacy findings
---

# Lit header batch audit: lit_h128 (2026-12-15)

## Scope and method

- 17 papers (16 ok, 1 partial: sysak2011; 7 `slots_from_header`; 1 `author_list_differs`: tan2023a), 140 author
  entries, 137 slots, 51 blocks, 159 rows. Paper order equals papers.csv. Only authors, orgs, units, cities and
  countries are named here; no contact, street, building or postal text is copied.
- Every paper printed with `ofc_headers.py show ... --pdf` (tan2023a also page 40). The author line and the footnote
  statements of the 15 IEEE papers and page 40 of tan2023a were read on page renders; tan2023a page 1 and wang2011b
  were read in the text and PDF layers, which agree.
- Probes on scratch copies (`h128_audit/probe.py`). BASE: 0 errors, 0 warnings; the three derived CSV files are
  byte-identical to the batch; check_stamp matches headers.yaml (sha256 163b5ca4...). md5 of every batch file is
  identical before and after the probes.
- Address / contact scan of headers.yaml and the derived CSV files (3+-digit tokens, contact signs, URLs, street /
  building / box words): only years in paper ids, decision numbers, the date, and the type words "street address" /
  "postal code" in notes.

## Counts

| batch | papers | slots | recorded | no_header | slot 0 authors | wrong rows | note fixes |
|---|---|---|---|---|---|---|---|
| lit_h128 | 17 / 17 | 137 | 136 | 1 (sysak2011 #8) | 3 (tan2023a) | 0 | 3 |

- Rows: primary 147, additional 10, present address 2; basis prose 124, printed 33, single 2; grade A 159; locator
  `p.1 footnote` 124, `p.40 affiliations` 33, `p.1 header` 2; match name 142, alias 7, unmapped 10 (4 org strings).

### Field counts

| field | ok | wrong |
|---|---|---|
| name / slot / order (140 entries) | 140 | 0 |
| markers and unreadable flags (140) | 140 | 0 |
| blocks: org, unit, more_orgs, campus, locality, country, role, locator (51) | 51 | 0 |
| notes (17) | 15 | 2 (tan2023a: F1, F3; sysak2011: F2) |

## Findings per paper

- juodawlkis2011 (13): statement 1 names ten authors, MIT with unit Lincoln Laboratory, Lexington, US (the majority
  committed form for this printed order); University of Colorado + campus Boulder; University of Central Florida,
  Orlando. ok. See O2 for the org mapping.
- norman2019 (10): six statements; UCSB Materials (3 authors), Institute for Energy Efficiency (3), ECE (1); KIST,
  Seoul, KR; Intel, Santa Clara; Sandia, Albuquerque. The render prints statement 6 on normal lines, as the note says
  only the extraction splits it. ok.
- tol2017 (7): one statement for all authors, Institute of Photonic Integration, Eindhoven University of Technology,
  Eindhoven, NL. ok.
- kurczveil2011 (6): one statement, UC + campus Santa Barbara, no unit printed. ok.
- tan2023a (30 list / 33 printed): all 33 names and marker runs match on both printed author lines; blocks 1-15 match
  page 40 (block 3 HK, all others CN). The 18 equal-contribution names counted. Rows 33 for the 30 list authors.
  Note wording: F1, F3. ok.
- nelson2003 (5 counted): one statement, Ginzton Laboratory, Stanford University, Stanford, US. ok.
- heck2014a (2 counted): see ruling 3. ok.
- komljenovic2015b (2): see ruling 6. ok.
- akulova2002 (15 counted): one statement, Agility Communications, Inc., Santa Barbara, US; the printed article is not
  copied. All 15 spellings match the render. ok.
- sysak2011 (8; partial): Intel Photonics Technology Labs (2), Hewlett Packard Laboratories (3), UCSB Electrical
  Engineering Department (2); author 8 see ruling 1. The list form of author 6 is an artefact: F2. ok.
- vivien2006a (5 counted): Institut d'Electronique Fondamentale with Universite Paris Sud and CNRS in `more_orgs`,
  Orsay, FR; same form as the earlier blocks of this institute (D285). ok.
- kuo2006a (8 counted): see rulings 3 and 5. Statement 3 (author 6) plus the Hewlett-Packard Laboratories clause,
  Quantum Science Research, Palo Alto. ok.
- yagi2017 (8): Sumitomo Electric Industries, Ltd., Transmission Devices Laboratory (7) and Sumitomo Electric Device
  Innovations, Inc. (author 4), both Yokohama, JP. ok.
- keeler2003 (7 counted): department and Ginzton Laboratory as the unit chain of Stanford University (6); Vrije
  Universiteit Brussel, Brussels, BE (author 4). ok.
- fu2022 (3): laboratory and department as the unit chain of University of Illinois at Urbana-Champaign, Urbana. ok.
- sakai2005 (6): see ruling 4. ok.
- wang2011b (2 counted): one unmarked block, National University of Singapore, ECE, Singapore, SG; asterisk =
  corresponding author as printed. ok.

## Rulings on the extractor's calls

1. sysak2011 author 8 (John E. Bowers): confirmed unreadable, paper partial. The page prints "is a Professor of ... at
   the ..."; a prose block fails with or without a unit (SY_prose, SY_prose_nounit: 2 errors each), and carrying the
   UCSB block of statement 3 fails because he is not its subject (SY_onP3: 2 errors). A `layout` block passes (SY_layout:
   0 errors, one grade B row) but must not be used: `layout` is for an unmarked block whose authors are read from the
   page layout (D286f), and this is a sentence that names the author. Nearest precedent: lit_h105 zimmerman2004 (a
   statement that is not an "is with" statement is not recorded, author unreadable; that one prints no organization). `markers: []` is right, no block is recorded for him. The note
   keeps the values for re-recording; checker gap O1.
2. tan2023a, three authors at slot 0: confirmed, nothing in the YAML rows to change.
   - Earlier practice: 13 committed papers with a truncated list that were recorded (chowdhury2022, yeh2024, bian2025,
     alexander2024, bundalo2022, arrazola2021, yang2022a, moody2021, kudelin2024, buf2013, feilchenfeld2015, bian2023,
     fathololoumi2020) all set `author_list_differs: true` and `slot: 0` for the names missing from the list, each
     with a note. tan2023a does the same. Removing the flag or the slots, dropping the authors, or using slot 31 all
     fail (TA_noflag 1, TA_noslot 3, TA_drop3 1, TA_slots31 1 errors).
   - Cause: this is a harvest limit, not a different author list. The metadata record itself (merged.jsonl, uid
     10.1007/s12200-022-00055-y) has `n_authors` 33 and `last_author` Mengyuan Qin but stores 30 names, because
     `src/photonics_atlas/litpool.py` line 102 writes `names[:30]` (same limit in `scripts/lit_harvest_crossref.py`
     line 170 and `scripts/lit_harvest_arxiv.py` line 135).
   - What must be corrected, and where: not this batch. The entry belongs in the D412 author-list correction file
     (still not built), to be applied in `people.lit_author_lists` and `ofc_headers.lit_papers`: append 31 Luo Zhang,
     32 Qinfen Hao, 33 Mengyuan Qin. After that, remove the three `slot: 0` and the `author_list_differs` flag and
     recheck; that adds 3 rows (block 14 once, block 15 twice). Until then these three get no people rows (D243).
     Do not hand-edit merged.jsonl (a harvest cache).
   - The 15 blocks from p.40: confirmed. The page-1 footnotes print no places, and the default locator fails (TA_p1:
     28 errors).
3. Present addresses: both confirmed. heck2014a author 1 "was with" UC Santa Barbara (primary), "He is now with" Aarhus
   University, Aarhus, DK (present address). kuo2006a author 2 "was with" Stanford (primary), "is now with" Samsung
   Electronics, KR. Changing the role fails (HE_aff, KU_aff: 2 errors each), dropping the statement fails (HE_drop). The
   Samsung block prints a province and no city, so the empty locality is right (D288); the checker would accept the
   province as a city (KU_loc: 0 errors), so this rests on the extractor.
4. sakai2005: confirmed. The programme name is printed directly before Japan Science and Technology Corporation in both
   statements, and the committed blocks record CREST / PRESTO as the unit of the agency. The programme as an org of its
   own also passes (SA_crestorg: 0 errors) but adds 5 rows for a funding programme. "Corporation" is the printed form
   ("Agency" fails, SA_agency: 8 errors). For author 4 the comma-joined organization stays a structured `more_orgs`
   entry (D367): his row has role primary (org_k 2) where the other five have additional, the known effect of a join
   without "with" (lit_h127 O1). Dropping it passes unnoticed (SA_drop); the batch records it.
5. kuo2006a "James S. Harris Jr.": confirmed. The page prints a comma before Jr.; the checker rejects a comma in a name
   (KU_comma: 1 error), and the form without it is the committed one (for example lit_h70). Dropping Jr. passes
   (KU_nojr) but is not as printed.
6. komljenovic2015b: confirmed. "University of California at Santa Barbara" goes to org + campus (D301, D756 and the
   committed blocks with "at Santa Barbara"). The joined string or no campus passes but leaves both rows unmapped
   (KO_joined, KO_nocampus).
7. Unmapped orgs, all four strings as printed; org round, no YAML change:
   - Chongqing United Micro-Electronics Center (CUMEC), 2 rows: alias of org_chongqing_united_microelectronics_center
     (same acronym and city; the printed hyphen blocks the match).
   - Japan Science and Technology Corporation, 6 rows: alias candidate of org_japan_science_and_technology_agency (the
     funding sentence on the same page prints Japan Science and Technology Agency with CREST-JST).
   - HKUST Fok Ying Tung Research Institute, 1 row: not in the registry; new org, parent
     org_the_hong_kong_university_of_science_and_technology to be confirmed by curation. Do not alias it to HKUST or to
     HKUST (Guangzhou), which the paper prints as separate blocks 3 and 5.
   - ROHM Corporation, Ltd., 1 row: not in the registry (Rohm Haas is a different company); new org, JP.

## Fixes (note text only; together 0 errors, 0 warnings and identical CSV files in probe FIX)

- F1 tan2023a note (the page prints envelope symbols; only the text extraction has asterisks): replace

      asterisks on page 40 mark the corresponding authors

  with

      envelope symbols on page 40 (asterisks in the text extraction) mark the corresponding authors

- F2 sysak2011 note (list slot 6 is "Marco Fiorentino B"; committed notes flag the same artefact, for example in lit_h102 and lit_h123): replace

      unreadable, no rows; membership designations in the author line; states

  with

      unreadable, no rows; author 6 author list form Marco Fiorentino B is a list artefact (D412); membership designations in the author line; states

- F3 tan2023a note (says that the list is truncated, not different): replace

      33 printed authors; the author list stops at 30 (Mingche Lai): Luo Zhang, Qinfen Hao and Mengyuan Qin are not in the list (slot 0)

  with

      33 printed authors; the author list holds only the first 30 (truncated; the same metadata record counts 33 authors and names Mengyuan Qin last): authors 31-33 (Luo Zhang, Qinfen Hao, Mengyuan Qin) are not in the list (slot 0)

After the edit, rerun `check lit_h128 --corpus lit` so check_stamp.txt matches the new headers.yaml.

## Observations (no YAML change)

- O1 Checker gap: a statement of the form "<name> is a Professor of <field> at <org>" has no prose form. Re-record
  sysak2011 author 8 if one is added.
- O2 The registry has org_mit_lincoln_laboratory, but blocks printed "Lincoln Laboratory, Massachusetts Institute of
  Technology" map to org_mit through the org field (10 rows here, 21 blocks of this form in the lit and OFC batches, this one included). The joined org
  string is unmapped today (JU_LL). Org-round question for all of them, not for this batch alone.
- O3 The 30-name limit: 407 records in merged.jsonl have more than 30 authors; 23 of them are cached papers, 15 of which
  have header batches (ryf2002 is unreadable). `n_authors` and `last_author` in the record identify them, so the D412
  file can be filled from the printed headers already recorded at slot 0.
- O4 The 7 `slots_from_header` papers have no metadata author list; the people build skips them.

## Probe table

| probe | change | result |
|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived CSV files byte-identical |
| FIX | F1-F3 | 0 errors, 0 warnings; the three CSV files byte-identical |
| SY_prose / SY_prose_nounit | sysak2011 #8 as a prose block | 2 errors each |
| SY_layout | sysak2011 #8 as an unmarked layout block | 0 errors, 160 rows (grade B); not allowed by D286f |
| SY_onP3 | sysak2011 #8 on statement 3 | 2 errors |
| TA_noflag / TA_noslot | tan2023a without the flag / without slot 0 | 1 / 3 errors |
| TA_drop3 / TA_slots31 | tan2023a without the three authors / Luo Zhang slot 31 | 1 / 1 error |
| TA_p1 | tan2023a default locator | 28 errors |
| TA_HKCN | tan2023a block 3 country CN | 0 errors; HK is the contract form (D249) |
| HE_aff / KU_aff | present address as a regular affiliation | 2 errors each |
| HE_drop | heck2014a without the Aarhus block | 2 errors |
| KU_loc | kuo2006a province as locality | 0 errors; empty is the contract form (D288) |
| KU_comma / KU_nojr | "Harris, Jr." / "Harris" | 1 error / 0 errors |
| KU_noclause | kuo2006a Hewlett-Packard block without `clause` | 4 errors |
| SA_crestorg | sakai2005 programme as the org | 0 errors, 164 rows |
| SA_nounit / SA_agency | sakai2005 without the programme / with "Agency" | 4 / 8 errors |
| SA_drop | sakai2005 #4 without the JST entry | 0 errors, 158 rows |
| KO_joined / KO_nocampus | komljenovic2015b joined org / no campus | 0 errors, rows become unmapped |
| JU_LL | juodawlkis2011 joined org string | 0 errors, ten rows become unmapped |

## Verdict

GO. No row, slot, marker, block, role or locator is wrong, and every call of the extractor holds. The seven header-slot
counts (5, 2, 15, 5, 8, 7, 2) match the printed author lines. F1-F3 correct note wording only. No street, building, postal code, P.O. box
or e-mail text appears in the batch, notes included.
