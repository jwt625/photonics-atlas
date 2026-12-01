---
title: Fresh-context audit of the lit author-affiliation batch lit_h83 (25 papers)
date: 2026-11-30
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h83/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts; DevLog-011 D352, D354, D366, D367, D369, D412, D426, D442, D565, D659, D779 and earlier lit rulings; D249, D285, D287, D288, D301 from DevLog-008; format from the lit_h79 audit
verdict: GO with F1 (dory2019: Radulaski readable with marker 2 in dropped_markers, D779 / D659 handling; +1 row); 129 slots audited, 125 recorded + 4 no_header; 0 wrong rows; 1 under-recorded slot (dory2019 #10); shacham2008 partial confirmed
---

# Lit header batch audit: lit_h83 (2026-11-30)

## Scope

Batch lit_h83: 25 papers (Optics Express / Optica numbered or single blocks for 13, IEEE page-1 footnote statements
for 7 (uematsu2012, walker1990, kiyat2004, lipson2005, barbarin2004, shacham2008, sugita2000), arXiv preprints for 2
(kues2019, dory2019), conference single block for 1 (sohma2006), magazine byline for 1 (gringeri2010), Optica capitals
for 1 (stern2015)); 129 slots (compare.csv), 12 papers `slots_from_header`; 134 rows. Restricted corpus: this record
names only authors, orgs, units, cities and countries; no paper text is quoted and no contact, street, building,
postal, box or mail-code text is copied (such spans are named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h83 --corpus lit --codes <id> --pdf`
  (all 25); output kept in the session scratchpad `h83_audit/show/` only. The repo `logs/` count rose during the dumps
  only through other streams' files (`patch_component_staging`, `merge_component_staging`, `lit_merge_lit_363`);
  `show` writes no log.
- Per slot: printed name vs the `show` author list (or the header order for the 12 header-slot papers) and
  `compare.csv` (author_index, meta / header names); markers in both layers; block fields (org, unit chain,
  more_orgs, campus, city, country); role; locator; notes.
- Download stamps: eight PDFs carry an institutional download stamp naming Stanford University (barbarin2004,
  lipson2005, kiyat2004, shacham2008, uematsu2012, sugita2000, sohma2006, walker1990). None of them records Stanford;
  the only Stanford rows are dory2019 (block 1, printed) and miller2013a (single block, printed). Not an affiliation
  anywhere: confirmed.
- Committed lit batches grepped for each form question: single-author "The author" footnote (lit_h46 xu2025b, lit_h64:
  single + `p.1 footnote`), COBRA / Eindhoven forms (unit COBRA ... + org Eindhoven University / Technische
  Universiteit Eindhoven, lit_h17 / h28 / h31 / h61 / h64 / h65), NTT Photonics Laboratories prose forms without the
  article (3 committed identical to sugita2000; 19 of 1208 committed prose blocks keep a leading article), "Ghent
  University - imec" (30 committed, D426), "Institute of Semiconductors, CAS" (first; 14 committed with the full
  academy name), dropped-marker reasons for unsupported cues (D565 / D659 / D779 forms), "Also at" anywhere in
  committed batches (none) and in `references/*/text.md` (dory2019, goltsman2001 only; goltsman2001 is in no header
  batch), bullet-led statements in `references/*/text.md` (shacham2008 only).
- All 134 rows of `header_rows.csv` read by paper: roles primary 129, additional 4 (kues2019 more_orgs), present
  address 1 (dory2019 Lagoudakis); basis printed 77, single 35, prose 22; grade A 134; locators `p.1 header` 111,
  `p.1 footnote` 23. `compare.csv`: 125 `recorded`, 4 `no_header` (dory2019 #10, shacham2008 #1-#3);
  `order_differs` false on all 129 rows.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, 3+-digit numbers, street, road,
  avenue, boulevard, suite, building, room, hall, box, P.O., cedex, mail, mail code, phone, fax, postal, county, US /
  CA / AU state and province names, JP prefectures, and every street, building, district, neighbourhood, county,
  mail-code and postal token printed in this batch's blocks, searched by its printed spelling and not repeated here).
  Hits: the file comments (DevLog number, date), one year in the walker1990 note, type words in notes ("street
  address(es)", "building names", "postal code(s)", "state(s)", "province(s)", "prefecture", "county",
  "neighbourhood", "district"); "Florida" / "California" / "New York" only inside org names or as the city New York.
  No contact, URL, postal code, street, building, box, mail code or e-mail text anywhere, notes included; the word
  e-mail appears in no note.
- Probes on scratch copies (`h83_audit/probes/probe.py` + `variants.py`, scratch `LIT_BASE`, `RunLog` redirected to
  `h83_audit/logs/`; 39 runs: 35 variants, the base dry run, the base write run, LI1 rerun and the F1 write run).
  Batch as written: 0 errors, 0 warnings; scratch write-run derived files byte-identical to the stamped
  `header_rows.csv`, `compare.csv`, `unmapped_orgs.csv`, `check_stamp.txt`. md5 of every repo batch file identical
  before and after the audit; `check_stamp.txt` matches `headers.yaml` (sha256 c780564c...).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | imprecise | wrong |
|---|---|---|---|---|---|---|
| lit_h83 | 25 / 25 | 129 | 125 | 3 (shacham2008) | 1 (dory2019 #10, F1) | 0 |

- Papers ok 23, partial 2 (dory2019, shacham2008; 1 after F1), unreadable 0; `slots_from_header` 12 (khan2011,
  ohana2014, walker1990, kiyat2004, vermeulen2012a, miller2013a, barbarin2004, sohma2006, yu2013, xu2006, akca2012,
  sugita2000: exactly the papers.csv rows with `n_authors_meta` 0); `author_list_differs` 0; explicit slots 0; order
  warnings 0; present addresses 1 row; dropped markers 0 (1 after F1); prose papers 7; unreadable authors 4 (3 after
  F1); 8 unmapped org strings (23 rows).
- Per paper (slots / rows): uematsu2012 5 / 5; khan2011 3 / 4; kues2019 7 / 11; ohana2014 2 / 2; halir2012a 9 / 9;
  stern2015 7 / 7; walker1990 2 / 2; dory2019 13 / 12 (13 / 13 after F1); fang2011a 6 / 8; kim2015a 4 / 4; kiyat2004
  3 / 3; lipson2005 1 / 1; carroll2014 4 / 4; park2013 5 / 5; vermeulen2012a 7 / 8; nikolova2015 7 / 7; gringeri2010
  5 / 5; miller2013a 1 / 1; barbarin2004 6 / 6; sohma2006 6 / 6; shacham2008 3 / 0; yu2013 7 / 7; xu2006 4 / 4;
  akca2012 6 / 6; sugita2000 6 / 6.
- Privacy findings: 0. Notes: 24 correct, 1 changed by F1 (dory2019).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (129) | 129 | 0 | 0 | 0 |
| markers (125 readable authors + 4 unreadable) | 125 | 3 (shacham2008 unreadable) | 1 (dory2019 #10 unreadable where precedent keeps it readable, F1) | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (134 rows) | 134 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 134 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (25) | 24 | 0 | 1 (dory2019, F1) | 0 |

## Per-paper findings

- uematsu2012 (5; prose, one statement for all authors): Hokkaido University with the graduate school as unit,
  Sapporo, JP. UE1 (Koshiba without P1) 3 errors. ok.
- khan2011 (3; printed, slots from header): UCF EECS and UCF CREOL, Orlando, US (state, postal codes not recorded).
  Asterisk = contact line. KH1 (Fathpour without 2) 0 errors: known last-author second-marker gap (D565); the record
  carries 1, 2 as printed. ok.
- kues2019 (7; printed, arXiv): blocks 1, 4, 7 print further orgs after a semicolon, recorded as structured
  `more_orgs` (D367): Glasgow School of Engineering + Aarhus Department of Engineering (Aarhus, DK), GB; Harvard SEAS,
  Cambridge, US; ORNL group + division chain, Oak Ridge, US; NTT Corporation with the two laboratories joined by "and"
  as unit, prefecture only: locality "" + National Institute of Informatics, Tokyo, JP; Purdue ECE + Purdue Quantum
  Center (one unit), West Lafayette, US; Swinburne Centre for Micro Photonics, Hawthorn, AU; INRS-EMT, Varennes, CA +
  UESTC Institute of Fundamental and Frontier Sciences, Chengdu, CN + ITMO University, St Petersburg (as printed), RU.
  David J. Moss vs list David Moss matched by name. KU1 (block 4 locality = the prefecture) 0 errors and KU2 (Aarhus
  dropped) 0 errors: known review-only gaps; KU3 (Moss on 5) 3 errors; KU4 (ITMO country CN) 0 errors (O2). ok.
- ohana2014 (2; single, slots from header): Hebrew University of Jerusalem (leading article as printed) with the
  department + Benin School chain, Jerusalem, IL. OH1 (school dropped) 2 errors: the chain is required. ok.
- halir2012a (9; printed): Universidad de Málaga with department + ETSI chain, Málaga, ES; NRC Institute for
  Microstructural Sciences, Ottawa, CA (province not recorded). List full names match the initials. HA1 2 errors. ok.
- stern2015 (7; printed, capitals): Cornell ECE, Ithaca, US; Columbia EE, New York, US. Block 3 (Kavli Institute at
  Cornell) is printed but no author carries 3 in either layer; ST1 (Lipson 1, 3 with block 3) 2 errors: not recording
  it is right, and the note names it with org and city only. ST2 2 errors. ok.
- walker1990 (2; prose, scanned 1990, slots from header): one statement for both authors, British Telecom Research
  Laboratories, Ipswich, GB from the printed abbreviation; the county and a postal code follow (not recorded); the
  second author's name is extracted after the footnote in both layers. WA1 (no flag) 1 error, WA2 (Graham without P1)
  3 errors. ok.
- dory2019 (13; printed, arXiv, partial): block 1 Stanford Ginzton Laboratory, Stanford, US; block 2 printed after the
  cue "Also at:" (UC Davis ECE, Davis, US); block 3 "Now at:" University of Strathclyde Physics, Glasgow, GB as
  present address (DO5 as affiliation: 2 errors). Lagoudakis 1, 3 verified (DO4 3 errors). Asterisks = equal
  contribution, daggers = corresponding authors (symbols, no entry). DO1 (block 2 recorded, Radulaski 1, 2): 2 errors,
  block not found after its marker: the gap is real; DO6 (`skip_prefix` on a printed block) 3 errors (prose only).
  DO3 (Radulaski readable with only 1) 2 errors. DO2 (Radulaski readable, marker 2 in `dropped_markers`, status ok):
  0 errors. The committed handling of an unsupported cue on an affiliation marker is exactly DO2: "Current address"
  blocks with their marker under `dropped_markers` stay `ok` (D565 li2018, D659 zamek2011, D779 shtyrkova2019 /
  li2018b; 25 committed entries). Unreadable loses Radulaski's printed, verifiable Stanford row; F1. Jingyuan L. /
  Jingyuan Linda Zhang and Vučković / list artefact "Jelena Vuckovic A" (D412 list) matched by name. Values for the
  re-record list in the note (no address tokens). Rows otherwise ok.
- fang2011a (6; printed): Institute of Semiconductors, CAS with the laboratory as unit (the academy is part of the
  institute's printed name, contract parent exception), Beijing, CN; Institute of Microelectronics with the A*STAR
  parent and its expansion not copied (FA2 A*STAR in more_orgs 0 errors: parent rule review-only), Singapore, SG;
  Jilin University with state key laboratory + college chain (lower-case "opto-electronics" as printed), Changchun,
  CN. Guoqiang / Guo-Qiang Lo matched. FA1 3 errors. ok.
- kim2015a (4; single): Inha University Physics, Incheon, KR. Dong Wook Kim (printed) vs list Dongwook Kim matched by
  name; KI1 (list spelling) also 0 errors: printed form is right. ok.
- kiyat2004 (3; prose, two statements, slots from header): Bilkent University printed before the department, Ankara,
  TR; UCSB ECE as org + campus (D301), Santa Barbara, US. KY1 5 errors. ok.
- lipson2005 (1; single + `p.1 footnote`): "The author" statement; LI1 (prose P1) 2 errors: the prose check reads only
  the plural subject, so the lit_h46 xu2025b / lit_h64 form is required. Cornell ECE, Ithaca, US. LI2 (no locator)
  0 errors (neutral; footnote is right). ok.
- carroll2014 (4; printed): University of Pavia Physics and DEIB, Pavia, IT (street addresses not recorded). Lucio C.
  / Lucio Claudio Andreani matched. CA1 3 errors. ok.
- park2013 (5; single): ETRI (ampersand as printed), Daejeon, KR; neighbourhood and district before the city not
  recorded. Sanggi / Sang-Gi Kim matched by name. ok.
- vermeulen2012a (7; printed, slots from header): "Ghent University - imec" with PRG + department, Ghent, BE (D426
  dash-joined, as printed; VE2 split form 0 errors, neutral but against D426); Acacia Communications, Inc., Maynard, US
  (street, suite, state, postal code not recorded). VE1 3 errors. ok.
- nikolova2015 (7; single): Columbia Electrical Engineering Department, New York, US. List middle initials (Calhoun,
  Hendry) and K. Bergman matched. ok.
- gringeri2010 (5; single, magazine): byline "<names>, Verizon Laboratories" printed after the introduction in the
  extraction; no place printed: locality "" and country "" (GR1 US 2 errors). Steven / S. Gringeri, Bert / B. Basch
  matched. Biographies not used. ok.
- miller2013a (1; single, slots from header): Stanford Ginzton Laboratory, Stanford, US. ok.
- barbarin2004 (6; prose, slots from header): "COBRA TU Eindhoven" as unit COBRA + org TU Eindhoven, Eindhoven, NL.
  BA1 (whole string as org) 0 errors: neutral to the checker; the split matches the 10 committed COBRA blocks (COBRA
  unit, Eindhoven university org) and maps TU Eindhoven by alias in the org round. Accepted. ok.
- sohma2006 (6; single, conference, slots from header): NTT Photonics Laboratories printed before NTT Corporation
  (unit), Atsugi, JP (street, prefecture, postal code not recorded); same form as the committed NTT single block. ok.
- shacham2008 (3; prose, partial): three bullet-led statements (IEEE Transactions on Computers layout). SH1 (all
  readable, status ok): 5 errors (text layer: all three subjects; PDF layer: statements 2 and 3; the first statement
  passes in the PDF layer only because a blank line precedes it). The subject of each statement runs back over the
  running header (journal, volume, issue, month) or the previous contact line because a line-start bullet "." is
  not a sentence boundary in `PROSE_CUT_RE`. All three `unreadable` with the three statements recorded and
  field-verified (SH3 2 statements on one author: 1 error) is the only passing record. Aprius Inc., Sunnyvale;
  Columbia EE, New York; Columbia Computer Science, New York; country "" (states only; SH2 US 2 errors). Values in the
  note, no address tokens (the third statement's building, street and mail code are not recorded). Confirmed.
- yu2013 (7; printed, slots from header): UC Davis EE as org + campus, Davis, US; AiDi Corporation, Tsukuba, JP
  (street, prefecture, postal code not recorded). YU1 3 errors. ok.
- xu2006 (4; single, slots from header): Cornell ECE, Ithaca, state only: country "" (XU1 US 2 errors). ok.
- akca2012 (6; printed, slots from header): University of Twente with "Integrated Optical MicroSystems Group, MESA +
  Institute for Nanotechnology" (space before + as printed), Enschede, NL; Acacia Communications, Inc., Maynard, US.
  Wörhoff as printed. AK1 3 errors. ok.
- sugita2000 (6; prose, slots from header): NTT Photonics Laboratories (article consumed by the verb phrase, committed
  form), prefecture only: locality "" (SU1 prefecture 0 errors, known gap; "" is the D288 value), JP. ok.

## Extractor calls (verified)

1. dory2019 partial, block 2 "Also at:" cue rejected (DO1, DO6): the gap is real. Radulaski `unreadable` is a valid
   record but loses a verified primary row; the D779 / D659 cue-gap handling (marker in `dropped_markers`, author
   readable, paper ok) passes (DO2) and is the committed precedent: F1.
2. shacham2008 partial, bullet statements: confirmed (SH1 5 errors); values in the note, no address text.
3. lipson2005 single with `p.1 footnote` (lit_h46 xu2025b / lit_h64 precedent): confirmed (LI1 2 errors).
4. stern2015 block 3 Kavli carried by no author, not recorded: confirmed in both layers (ST1).
5. gringeri2010 Verizon block with empty place: confirmed (GR1).
6. kues2019 structured `more_orgs` on blocks 1, 4, 7 with their own places: confirmed; block 4 locality "".
7. barbarin2004 unit COBRA + org TU Eindhoven: accepted (consistent with committed COBRA rows; BA1 neutral).
8. vermeulen2012a "Ghent University - imec" as printed: confirmed (D426).
9. dory2019 Lagoudakis present address Strathclyde (Now at): confirmed (DO4, DO5).
10. Download stamps not recorded anywhere; no street, building, postal code, P.O. box, mail code or e-mail text
    anywhere in the batch, notes included. Confirmed.

## Fixes (exact YAML edits)

All in `data/_staging/people/lit_headers/lit_h83/headers.yaml`.

F1 (dory2019: author 10 readable with marker 2 dropped, as the committed "Current address" cue-gap handling, D565 /
D659 / D779; paper partial -> ok; +1 row). Line 101, replace

```
  status: partial
```

(the line right after `- source_id: lit:dory2019`) with

```
  status: ok
```

Line 102 (note), replace

```
block 2 not recorded and author 10 (Marina Radulaski, markers 1 and 2) unreadable;
```

with

```
block 2 not recorded, its marker 2 in dropped_markers of author 10 (Marina Radulaski), who stays readable with marker 1 (D779 / D659 Current address handling);
```

Line 116, replace

```
    - {name: "Marina Radulaski", markers: ["1"], unreadable: true}
```

with

```
    - {name: "Marina Radulaski", markers: ["1"], dropped_markers: [{marker: "2", reason: "additional affiliation printed with the cue Also at (not supported by the checker)"}]}
```

Probe of the batch with F1 applied (FIX1_W, write run on a scratch copy): 0 errors, 0 warnings; papers ok 24,
partial 1; rows 134 -> 135; the only derived-file changes are one new `header_rows.csv` line (dory2019 #10 Stanford
University, E. L. Ginzton Laboratory, Stanford, US, primary, printed, grade A, `p.1 header`) and `compare.csv` #10
`no_header` -> `recorded` (org_stanford_university); `unmapped_orgs.csv` unchanged. After applying, re-run
`uv run python scripts/ofc_headers.py check lit_h83 --corpus lit`.

No other fix: no slot, block field, role, locator or other note is wrong.

## The two new checker gaps

- "Also at:" cue (dory2019): corpus prevalence 2 papers (dory2019; goltsman2001, not yet in a header batch). Not
  worth a stand-alone change; bundle it with the open D442 cue fix ("Current address", "Current / Present
  affiliation"): accept "Also at" (and "Also with") between marker and first field for `role: affiliation` blocks
  only, never as a present-address cue. Until then the D779 / D659 `dropped_markers` handling (F1) applies; dory2019
  #10 block 2 goes on the re-record list.
- Bullet-led footnote statements (shacham2008): prevalence 1 paper in the cache, but the format is the standard IEEE
  Computer Society footnote layout (Transactions on Computers and sister journals), so it will recur as the corpus
  grows. The fix is one alternative in `PROSE_CUT_RE` (a period or bullet at a line start, `\n\s*[.•]\s`, as a
  subject boundary) plus a test with the shacham2008 shape (running header before statement 1, contact line before
  statements 2 and 3). It only adds a cut point, so it can shorten a subject but never lengthen one. Worth doing in
  the next checker pass; until then shacham2008 stays partial (re-record #1-#3 from the note).

## Observations (no YAML change)

- O1 Known checker gaps reconfirmed: last-author second marker not checked (KH1); a prefecture accepted as locality
  (KU1, SU1); a dropped `more_orgs` member passes (KU2); parents in `more_orgs` pass (FA2); dash-joined orgs split
  pass (VE2); a whole "unit + org" string as org passes (BA1).
- O2 New: a `more_orgs` member's country is checked against the whole block, not its own place: KU4 (ITMO with "CN",
  printed Russia; China is printed for UESTC in the same block) passes. Candidate checker item: check each structured
  `more_orgs` country inside its own segment.

## Lists for the coordinator

- Re-record list: dory2019 #10 block 2 (UC Davis ECE, after the "Also at" cue fix bundled with D442); shacham2008
  #1-#3 (after the bullet-boundary fix).
- D412 list: dory2019 #13 "Jelena Vuckovic A" (existing form).
- D426 review list: none (0 explicit slots).
- Org round (8 unmapped strings, 23 rows): Bilkent University (Department of Physics); British Telecom Research
  Laboratories; Inha University (Department of Physics); "Institute of Semiconductors, CAS" (alias of the committed
  full academy form); National Institute of Informatics; Oak Ridge National Laboratory; TU Eindhoven (COBRA; alias of
  Eindhoven University of Technology); Verizon Laboratories.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE / BASE_W | none | 0 errors, 0 warnings, 134 rows, 8 unmapped; derived files identical | batch as written |
| DO1 / DO6 | dory2019 block 2 recorded / with skip_prefix "Also at:" | 2 / 3 errors | "Also at" gap real |
| DO2 / DO3 | Radulaski readable, 2 dropped / readable with 1 only | 0 / 2 errors | F1 form passes; marker run checked |
| DO4 / DO5 | Lagoudakis without 3 / block 3 as affiliation | 3 / 2 errors | present address verified |
| SH1 / SH2 / SH3 | shacham2008 all readable / P1 US / Carloni on P2 | 5 / 2 / 1 errors | bullet gap real; empty country verified |
| ST1 / ST2 | stern2015 block 3 on Lipson / Lipson on 2 | 2 / 2 errors | Kavli unused; markers verified |
| LI1 / LI2 | lipson2005 as prose / no locator | 2 / 0 errors | single form required; locator neutral |
| GR1 / XU1 | gringeri2010 US / xu2006 US | 2 / 2 errors | empty country verified |
| KU1 / KU2 / KU3 / KU4 | Kanagawa locality / Aarhus dropped / Moss on 5 / ITMO CN | 0 / 0 / 3 / 0 errors | known gaps; markers verified; O2 |
| BA1 / VE2 / FA2 / KI1 | COBRA TU Eindhoven whole / Ghent + imec split / A*STAR more_orgs / Dongwook spelling | 0 / 0 / 0 / 0 errors | neutral, review-only |
| VE1 / FA1 / HA1 / YU1 / AK1 / CA1 | one marker moved or removed | 3 / 3 / 2 / 3 / 3 / 3 errors | markers verified |
| KY1 / UE1 / WA2 | Dagli on P1 / Koshiba without P1 / Graham without P1 | 5 / 3 / 3 errors | prose subjects verified |
| WA1 / OH1 / SU1 / KH1 | walker1990 no flag / ohana2014 school dropped / Ibaraki / Fathpour without 2 | 1 / 2 / 0 / 0 errors | flag and chain required; known gaps |
| FIX1_W | F1 | 0 errors, 0 warnings, 135 rows | only the dory2019 #10 row and compare line change |
