---
title: Fresh-context audit of the lit author-affiliation batch lit_h127 (22 papers)
date: 2026-12-15
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders, probe copies and probe logs; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected; aggregate and the people build not run; no network; no git writes)
scope: data/_staging/people/lit_headers/lit_h127/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011; precedents lit_h08 (liu2022a), lit_h09, lit_h54 (ji2022), lit_h125 (uskov2004); format from the lit_h123 audit
verdict: GO; F1-F4 are note-only corrections (no row changes); 178 slots audited, 172 recorded, 6 no_header (all yang2025c, correct handling); 188 rows; 0 wrong rows; 0 privacy findings
---

# Lit header batch audit: lit_h127 (2026-12-15)

## Scope and method

- 22 papers (21 ok, 1 partial: yang2025c; 10 `slots_from_header`; 0 `author_list_differs`), 178 author entries, 178
  slots, 55 blocks, 188 rows. Names only authors, orgs, units, cities and countries here; no contact, street,
  building or postal text is copied.
- Every paper printed with `ofc_headers.py show ... --pdf` (page 2 as well for xie2018b and chen2011d), and the author
  line of every paper compared with a page render. Footnote statements were read on the render for the prose papers.
- Probes on scratch copies (`h127_audit/tools/probe.py`). BASE: 0 errors, 1 warning (hu2021f explicit slot); the four
  derived files are byte-identical to the batch, and check_stamp matches headers.yaml (sha256 d5f27d47...). md5 of
  every batch file is identical before and after the probes.
- Committed batches searched for precedents: plain "with" clauses, country hyphenated across lines, on-leave notes,
  lost word spaces, campus forms, Ningbo / Jiaxing units of Zhejiang University.
- Address / contact scan of headers.yaml and the derived CSV files (3+-digit tokens, contact signs, URLs, street /
  building / box words, the street and district names printed in these headers): only years, decision numbers and the
  type words "street" / "postal code" in notes.

## Counts

| batch | papers | slots | recorded | no_header | wrong rows | note fixes |
|---|---|---|---|---|---|---|
| lit_h127 | 22 / 22 | 178 | 172 | 6 (yang2025c #1-4, #8, #11) | 0 | 4 |

- Rows: primary 179, additional 7, present address 2; basis prose 86, single 59, printed 37, per_author 6; grade A 188;
  locator `p.1 footnote` 88, `p.1 header` 88, `p.2 header` 12; match name 127, alias 20, unmapped 41 (7 lines in
  unmapped_orgs.csv, 5 org strings).

### Field counts

| field | ok | wrong |
|---|---|---|
| name / slot / order (178) | 178 | 0 |
| markers and unreadable flags (178) | 178 | 0 |
| blocks: org, unit, more_orgs, campus, locality, country, role, locator (55) | 55 | 0 |
| notes (22) | 18 | 4 (F1-F4) |

## Findings per paper

- zali2022 (3): one statement for all authors; Eindhoven University of Technology with the department and group
  chain, Eindhoven, NL. ok.
- xie2018b (8): page 1 is a cover without markers or blocks; the marked line is on page 2, so `p.2 header` is right
  (XI_p1: 20 errors). Markers 1,1,1,1,1,2,2,1. Both blocks CN. ok.
- zheng2025 (4): one block, marker (1), two organizations joined by "and". The country is printed, split by a hyphen
  at the line end; the checker does not join it (ZE_NL: 2 errors). Empty country follows the lit_h09 precedent and the
  note says so. ok.
- gatkine2019 (3 counted): markers 1, 1, 2; University of Maryland + campus College Park (45 committed blocks), US;
  asterisk points to the correspondence line. ok.
- matsumoto2023 (8): one statement for all authors, Tsukuba, JP; "Ken-Ichi" as printed. ok.
- xue2022a (2): one block, marker 1, printed at the page foot. On the page the marker follows the name of author 1;
  only the extraction moves it to the next line (F2, note only). ok.
- farrington2013 (8 counted): five statements. Farrington and Sun "was with" UC San Diego plus "He is now with"
  Facebook, San Mateo, US and Cisco, London, GB: two present addresses, both correct. Porter and Vahdat CSE, the other
  four ECE. "on leave at Google" correctly not recorded (D249; lit_h08 and lit_h10 precedents; FA_google: 2 errors).
  ok.
- li2013j (6 counted): one unmarked block, Huawei with the Networks Research Department, Shenzhen, CN; district not
  copied. ok.
- ballani2020 (11 counted, 5 + 6; same names and order in the ACM reference): "Microsoft Research" with no place, so
  locality and country are empty (BA_GB: 2 errors). ok.
- forencich2020 (7): UC San Diego (no unit printed); Telia Company AB, Copenhagen, DK; IBM T.J. Watson Research Center,
  Yorktown Heights, US. The internship sentence is in the funding footnote and is not an affiliation statement. Street
  not copied. ok.
- zhang2023k (12): statement 2 (authors 8, 9, 12) prints three places of Zhejiang University; the second is joined by a
  plain "with". As a clause block it fails (ZH_clause: 2 errors); the structured `more_orgs` form is the committed one
  (lit_h08 liu2022a, lit_h125 uskov2004). Consequence confirmed: the Ningbo rows of these three authors have role
  primary (org_k 2), the Jiaxing rows additional (O1). IIT Roorkee, IN; Renato Archer-CTI, Campinas, BR. ok.
- maher2012 (4 counted): Maher UCL plus the clause Dublin City University, Dublin, IE; the other three UCL, GB.
  District not copied. ok.
- jouppi2023 (14 counted, also in the ACM reference): Google, Mountain View; only a state abbreviation follows, so the
  country is empty (JO_US: 2 errors). ok.
- chen2011d (4 counted, initials only on both pages): markers 1, 2, 1, 1 on page 2 (CH_p1: 12 errors); UC + campus Santa
  Barbara, the majority committed form (without campus the three rows are unmapped, CH_nocampus); Aurrion, Inc. ok.
- yang2025c (12; partial): in both text layers the first line of statement 1, with the six subject names, has no word
  spaces; the page itself shows the spaces. The checker cannot verify these names (YA_read: 12 errors), and the six
  authors stay unreadable as in the lit_h54, lit_h23 and lit_h125 precedents. Shanguo Huang is on the next line and is
  recorded. Statements 2 and 3 (authors 5, 6, 10 and 7, 9) correct. Note wording: F1. ok.
- shi2019b (10): Microsoft Research, Cambridge, GB; street not copied. The asterisk points to a bare contact line (F4,
  note only). ok.
- yang2024d (12): markers 1,1,1,1,1,2,3,3,1,1,1,1; three Beijing blocks, CN; author 2 is printed without a space on the
  page too. ok.
- ohashi2009 (22 counted, 4 + 4 + 4 + 5 + 3 + 2 per printed line): all spellings match the render. MIRAI-Selete in
  statement 1 is followed directly by the NEC clause, so it has no place of its own (OH_JP: 4 errors); statement 2
  prints Tsukuba. 15 authors P3, 4 NTT, 1 AIST, 2 MIRAI-Selete + NEC. ok.
- shen2025a (6 counted): one block under each author, ETH Zürich, Zürich, CH; `per_author` is right (SH_single: 10
  errors). The asterisk is an equal-contribution mark, stated in a page footnote (F3, note only). ok.
- hu2021f (4): printed "Calvin Chun-Kit Chan" vs list "Chun-Kit Chan": explicit slot 3 is needed (HU_noslot: 2 errors)
  and allowed (D287 name-part variant). Chinese University of Hong Kong, HK; clause Aston University, Birmingham, GB;
  UCL for authors 2 and 4. ok.
- cai2026a (10 counted): one unmarked block, Southern University of Science and Technology, Shenzhen, CN; asterisk =
  equal contribution as printed. ok.
- matsumoto2023a (8): one unmarked block, AIST, Tsukuba, JP; "Ken-ichi" as printed here; street not copied. ok.

## Fixes (note text only; together 0 errors and identical CSV files in probe FIX)

- F1 yang2025c note: replace

      is printed without word spaces in both the text and the PDF layer, so these

  with

      loses its word spaces in both the text and the PDF layer (the page itself is readable), so these

- F2 xue2022a note: replace

      the marker of author 1 is printed at the start of the next line

  with

      the marker of author 1 is at the start of the next line in the text extraction (on the page it follows the name)

- F3 shen2025a note: replace

      the asterisk after authors 1 and 2 is a footnote symbol that no block uses

  with

      the asterisk after authors 1 and 2 marks equal contribution

- F4 shi2019b note: replace

      single unmarked block under the author line; asterisk marks the corresponding author; author 6 printed

  with

      single unmarked block under the author line; asterisk points to a contact line; author 6 printed

After the edit, rerun `check lit_h127 --corpus lit` so check_stamp.txt matches the new headers.yaml.

## Observations (no YAML change)

- O1 The clause check accepts "and (also) with" but not a plain ", with" inside a statement, so such affiliations get
  role primary instead of additional (third committed or staged case).
- O2 The checker does not join a country hyphenated across a line break (zheng2025; earlier lit_h09).
- O3 For the org round: Microsoft Research (21 rows), MIRAI-Selete (17), Telia Company AB, Indian Institute of
  Technology Roorkee, Centro de Tecnologia da Informação Renato Archer-CTI (1 each). The registry has Microsoft
  (org_microsoft) but no mapping for Microsoft Research.

## Probe table

| probe | change | result |
|---|---|---|
| BASE | none | 0 errors, 1 warning; derived files byte-identical |
| FIX | F1-F4 | 0 errors, 1 warning; the three CSV files byte-identical |
| ZE_NL | zheng2025 country NL | 2 errors |
| ZH_clause | zhang2023k Ningbo as a clause block | 2 errors |
| ZH_drop | zhang2023k without the Ningbo entry | 0 errors (the checker does not notice the omission; the batch records it) |
| YA_read | yang2025c six authors readable | 12 errors |
| HU_noslot | hu2021f without slot 3 | 2 errors |
| FA_google | farrington2013 Google as a present address | 2 errors |
| JO_US / BA_GB | country filled in | 2 errors each |
| OH_JP | ohashi2009 P1 Tsukuba, JP | 4 errors |
| XI_p1 / CH_p1 | default page-1 locator | 20 / 12 errors |
| CH_nocampus | chen2011d joined org string | 0 errors, three rows become unmapped |
| GA_nocampus | gatkine2019 joined org string | 0 errors; campus is the committed form |
| SH_single | shen2025a one single block | 10 errors |
| MA_the | matsumoto2023 org with the article | 0 errors; either form passes |

## Verdict

GO. No row, slot, marker, block, role or locator is wrong. Every call in the brief holds, and the ten header-slot
counts (3, 8, 6, 11, 4, 14, 4, 22, 6, 10) and spellings match the page renders. F1-F4 correct note wording only. No
street, building, postal code, P.O. box or e-mail text appears in the batch, notes included.
