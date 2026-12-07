---
title: Fresh-context audit of the lit author-affiliation batch lit_h104 (24 papers)
date: 2026-12-06
mode: read-only on the batch (wrote only this record and scratchpad show dumps / page renders / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h104/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D380, D410, D416, D426, D442, D546); D249, D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h96 / lit_h97 audits
verdict: GO after F1-F3 (F4 optional); 165 slots audited (+15 slot-0 authors, +7 authors of two header-slot unreadable papers), 158 recorded + 7 no_header (all correct handling under the current checker); 1 wrong field form (soltani2016 campus, F2); 0 wrong markers or slots; 0 missed rows otherwise; 2 wrong note facts (F1, F3); 1 imprecise note (F4)
---

# Lit header batch audit: lit_h104 (2026-12-06)

## Scope

Batch lit_h104: 24 papers. Numbered / lettered blocks for 13 (vanackere2020, sun2017c, soltani2017, soltani2016,
morsyosman2018, benedikovic2019a, mak2018a, barwicz2014a, sun2025b, yao2019, hosseinnia2015, jahani2018, wang2020d);
symbol-marked blocks plus one unmarked layout block for 1 (feilchenfeld2015); IEEE prose footnote statements for 4
(leuthold1998, murphy2001, hauffe2001, goh1997); single blocks for 3 (zou2015a; moller2001 and erdogan1997 as
single-author "The author" footnotes); unreadable 3 (oskooi2009, heismann1994, kasaya1993). 165 slots in compare.csv,
7 papers `slots_from_header` (exactly the papers.csv rows with `n_authors_meta` 0), 229 rows. Restricted corpus: this
record names only authors, orgs, units, cities and countries; no paper text is quoted, and no contact, street,
building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h104 --corpus lit --codes <id> --pdf`
  (all 24); output in the session scratchpad `h104_audit/show/` only. Page 1 of kasaya1993 and heismann1994 rendered
  with pdftoppm (scratchpad `h104_audit/render/`) to confirm the extractor's page-render readings (NTT, AT&T, author 3
  given name).
- Per slot: printed name vs the `show` author list (or the header order for the 7 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subject names, coverage of every statement that names an author).
- Committed batches grepped for each form question: "Swiss Federal Institute of Technology" + Lausanne (lit_h72
  pfeiffer2018a: 3 prose blocks without campus; every printed "Swiss Federal Institute of Technology Lausanne (EPFL)"
  block carries the place inside the org); University of Massachusetts campuses (lit_h34 zhang2016 and lit_h74:
  org + `campus: "Boston"`; lit_h58: campus Lowell; lit_h72 / lit_h89 "University of California at Santa Barbara" ->
  org + campus); Asahi Glass + AGC Electronics (lit_h17 barwicz2016, plain `more_orgs`); University Grenoble Alpes +
  CEA / LETI (12 committed structured blocks, same form); WNLO + school unit chain of HUST (majority form); Hebei
  University unit chains; MIT + unit Lincoln Laboratory (5 committed blocks); Lucent / Bell Labs; single-author
  "The author" footnote as `single` + `p.1 footnote` (24 committed blocks, lit_h46 / lit_h64 included); D416 G1
  glued-letter precedents (gatkine2022 lit_h29, shastri2021 lit_h74, bolotin2008 / rahim2021 lit_h94, vazimali2022
  lit_h95, shang2027 lit_h101); "ATkT" OCR precedent (lit_h50 block kept as printed, author unreadable); article
  handling in prose orgs (1552 of 1579 committed prose orgs without a leading "the"); "Formerly" (no committed
  occurrence in any lit or OFC header YAML).
- All 229 rows of `header_rows.csv` read by paper: roles primary 183, additional 44, present address 2 (leuthold1998
  P3, hosseinnia2015 2); basis printed 190, prose 17, single 5, layout 17; grade A 212, B 17 (feilchenfeld2015 layout
  block); org match name 145, alias 70, name:no_parenthetical 6, unmapped 8 (6 strings). `compare.csv`: 158
  `recorded`, 7 `no_header` (leuthold1998 #5, mak2018a #3, kasaya1993 #1-#5).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, tel, street,
  road, blvd, rue, box, P.O., cedex, campus, building, each street / ward / site / park / building / postal token
  printed in this batch's blocks searched by its printed spelling and not repeated here, every 3+-digit token). Hits:
  the file comment, type words in notes ("street address(es)", "postal box", "postal codes", "contact lines", "a ward",
  "a building name"), prefecture names in the kasaya1993 note (committed practice, 11 batches), years, D-numbers.
  vanackere2020 block 4 stores only the D410 placeholder `skip_between: "<postal box>"`; the printed box code appears
  in no batch file. No street, building number, postal code, P.O. box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h104_audit/probes/probe.py` + one edit file per variant, scratch `LIT_BASE`, `RunLog`
  redirected to `h104_audit/logs/`). BASE: 0 errors, 0 warnings. BASE_W (write run): derived files byte-identical to
  the stamped ones; `check_stamp.txt` matches `headers.yaml` (sha256 085abf3e...). Checker `scripts/ofc_headers.py`
  last modified 2026-12-02 01:41, before the extractor's check (2026-12-06 20:50), unchanged during the audit. md5 of
  every repo batch file identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h104 | 24 / 24 | 165 (+15 slot 0, +7 unslotted) | 157 | 7 no_header (leuthold1998 #5, mak2018a #3, kasaya1993 #1-#5) + oskooi2009 / heismann1994 (no slots) | 0 | 1 note (F4) | 1 field (soltani2016 #2 campus, F2); 2 notes (F1, F3) |

- Papers ok 19, partial 2 (leuthold1998, mak2018a), unreadable 3 (oskooi2009, heismann1994, kasaya1993).
  `slots_from_header` 7; `author_list_differs` 2 (kasaya1993, feilchenfeld2015); explicit slots: 15 `slot: 0`
  (feilchenfeld2015 #31-#45; FE5 shows each is required); dropped-marker entries 21 (sun2025b 2 equal contribution;
  mak2018a 2 "Formerly with"; feilchenfeld2015 17 move note); prose papers 4; unreadable authors 2 (leuthold1998 #5,
  mak2018a #3); 6 unmapped org strings (8 rows; 5 strings / 7 rows after F2).
- Per paper (slots / rows): vanackere2020 7 / 18; sun2017c 6 / 7; leuthold1998 5 / 5; soltani2017 6 / 6; soltani2016
  4 / 4; murphy2001 3 / 3; oskooi2009 0 / 0; heismann1994 0 / 0; hauffe2001 6 / 6; kasaya1993 5 / 0; moller2001 1 / 1;
  morsyosman2018 7 / 9; benedikovic2019a 13 / 38; mak2018a 6 / 6; barwicz2014a 11 / 12; zou2015a 3 / 3; sun2025b
  20 / 37; yao2019 6 / 7; hosseinnia2015 4 / 5; jahani2018 14 / 20; feilchenfeld2015 30 / 30 (+15 slot 0, no rows);
  erdogan1997 1 / 1; wang2020d 4 / 8; goh1997 3 / 3.
- Privacy findings: 0. Notes: 20 correct, 1 imprecise (F4), 2 with a wrong fact (F1, F3; F2 also rewrites one note).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (165 + 15 slot 0) | 180 | 0 | 0 | 0 |
| markers (158 readable slotted authors + 15 slot 0) | 173 | 2 unreadable (leuthold1998 #5, mak2018a #3) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (229 rows) | 228 | 0 | 0 | 1 (soltani2016 block 2, F2) |
| roles (primary / additional / present address) | 229 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (24) | 20 | 0 | 1 (F4) | 3 (F1, F2 text, F3) |

## Per-paper findings

- vanackere2020 (7; numbers in parentheses, both layers agree): Ghent University-IMEC (dash-joined, D416 (5)) +
  unit Photonics Research Group, Department of Information Technology, Ghent, BE (1); Ghent University, Center for
  Nano- and Biophotonics, Ghent, BE (2); Université Libre de Bruxelles, Laboratoire d'Information Quantique,
  Bruxelles, BE (3); Université Libre de Bruxelles (ULB), OPERA-Photonique, Bruxelles, BE (4). Block 4 prints a postal
  box between unit and org: D410 placeholder verified (VA1: without it 2 errors, unit and org not contiguous); no box
  code in any file. "Bruxelles" is the printed city (D366). Clemmen 1-4, others as printed. Günther / Gunther
  auto-matched. ok.
- sun2017c (6; capitals): University of Rochester, Institute of Optics (1) / Department of Electrical and Computer
  Engineering (2), Rochester, US. Asterisk = equal contribution (symbol mark, no entry needed). X.-C. Zhang matched.
  ok.
- leuthold1998 (5; prose, header slots): P1 the four-name statement, Swiss Federal Institute of Technology (ETH),
  Institute of Quantum Electronics, Zürich, CH; P2 Besse "was with" same block; P3 Besse "He is now with" Institute
  of Microengineering, Swiss Federal Institute of Technology, Lausanne, CH (present address). The statement names
  "M. Melchior" for the header's Hans Melchior: LE1 (Melchior readable) fails D354 in both layers, so author 5
  unreadable with P1 kept is the only passing record (D369 initials rule). P3 without `campus`: LE2 (campus
  "Lausanne") passes and the row stays unmapped either way; kept for consistency with lit_h72 pfeiffer2018a (3
  blocks, audited GO), see O2. ok.
- soltani2017 (6): Raytheon BBN Technologies, Cambridge, US (1); Harvard University, John A. Paulson School of
  Engineering and Applied Science, Cambridge, US (2). Asterisk and dagger point to contact lines. Colm Ryan / Colm A.
  Ryan, Loncar / Lončar matched. ok.
- soltani2016 (4; capitals): Raytheon BBN (1); block 2 prints "University of Massachusetts at Boston", Department of
  Engineering, Boston, US; MIT, Department of Electrical Engineering and Computer Science, Cambridge, US (3). Block 2
  is the D301 campus case: committed form is org University of Massachusetts + `campus: "Boston"` (lit_h34, lit_h74;
  "University of California at Santa Barbara" -> org + campus in lit_h72 / lit_h89). SO1 passes 0 errors and maps the
  row to `org_university_of_massachusetts_boston` (name match) instead of unmapped. Wrong form: F2.
- murphy2001 (3; prose): P1 Massachusetts Institute of Technology (MIT) + unit Lincoln Laboratory, Lexington, US; P2
  MIT, department of Electrical Engineering and Computer Science (lower-case d as printed), Cambridge, US. MU1 (Murphy
  on P2) 5 errors. Names match the list (Thomas E. / Thomas Edward, J. Todd / Jeffrey Todd). The note's "prints MIT
  Lincoln Laboratory" misstates the printed form (full name with the acronym in parentheses, then Lincoln
  Laboratory): F4 (optional).
- oskooi2009 (6; header slots; unreadable): text layer glues the author letters; the PDF layer prints them as
  superscripts, but all five blocks glue the letter to their first word in both layers (D416 G1). Unreadable with the
  printed values in the note is the committed handling (gatkine2022, shastri2021, shang2027). The note cites
  "gatkine2022 / jinguji1996 precedent": jinguji1996 (lit_h93) is an ok prose paper with no glued markers. F1. Note
  values checked against the page (5 blocks, 6 authors, markers, no country printed): correct.
- heismann1994 (1; header slots; unreadable): render confirms AT&T Bell Laboratories, Holmdel (state only); both
  text layers read "ATkT". HE1 (single block with the true org) fails in both layers; a block with the OCR string
  would publish a wrong org for a single author. ok.
- hauffe2001 (6; prose, header slots): P1 Technical University of Berlin, Berlin, DE; P2 Virtual Photonics
  Incorporated, Berlin, country "" (country hyphenated across a line in both layers; HA1 with "DE" 2 errors,
  lindenmann2014 / palmer2026 gap); P3 Infineon Technologies, Fiber Optics Department, Berlin, DE; P4 Siemens AG,
  Berlin, DE. Leading "the" dropped as in committed prose orgs. ok.
- kasaya1993 (5; unreadable): render confirms NTT Opto-electronics Laboratories, prefecture only, Japan, and
  "Mitsuru Naganuma" for list "Masaaki Naganuma" (different given names: `author_list_differs` correct). Text layers
  read "N 7 T" and break the statement with a log-number line. 5 no_header slots. ok.
- moller2001 (1; header slots): Lucent Technologies + unit Bell Labs, Holmdel, US, `single`, `p.1 footnote`. MO1
  (prose P1) 2 errors: singular "The author" subject is not read. ok.
- morsyosman2018 (7; capitals): McGill University, Photonics System Group, Electrical and Computer Engineering
  Department, Montreal, CA (1); Alexandria University, Electrical Engineering Department, Alexandria, EG (2);
  Ericsson Canada, Montreal, CA (3). Middle-initial differences auto-matched. ok.
- benedikovic2019a (13; capitals): C2N + more_orgs CNRS, Université Paris-Sud, Université Paris-Saclay, Palaiseau, FR
  (1); STMicroelectronics SAS, Technology R&D, Crolles, FR (2); National Research Council Canada, Ottawa, CA (3);
  University Grenoble Alpes + structured CEA / LETI, Grenoble, FR (4; committed form, site name not recorded). BE1
  (Guerber without 2) 2 errors. ok.
- mak2018a (6; capitals; partial): Toronto (1), Caltech Kavli Nanoscience Institute, Pasadena (2), Advanced
  Micro-Foundry Pte Ltd., Singapore, SG (4). Block 3 opens with "Formerly with" before Institute of Microelectronics.
  Probes: MK1 (block 3 recorded, Huang Ying readable) 2 errors (first field not after the marker: the cue words are
  not accepted); MK2 (Luo without the dropped 3) 2 errors; MK3 (Huang Ying readable with 3 dropped) 1 error (no
  markers, no unmarked block). The extractor's record is the only passing one. The D249 label in the dropped-marker
  reason is a judgment: see Q1. Building name in block 2 not recorded. ok under the current checker.
- barwicz2014a (11): IBM T.J. Watson Research Center, Yorktown Heights, US (1); IBM Research – Tokyo (dash-joined),
  Kawasaki, JP (2); IBM Bromont, Bromont, CA (3); Asahi Glass Co. + structured more_orgs AGC Electronics with unit
  Technol. Gen. Div., Yokohama, JP (4). BA1 (plain `more_orgs`, lit_h17 barwicz2016 form) also passes; the structured
  form keeps the printed division and both forms map to `org_agc`. Engelmann / Vlasov middle initials auto-matched. ok.
- zou2015a (3): single block, HUST + unit "Wuhan National Laboratory for Optoelectronics and School of Optical and
  Electronic Information", Wuhan, CN (committed majority form). ok.
- sun2025b (20): Fudan University, School of Information Science and Technology (1) / Key Laboratory for Information
  Science of Electromagnetic Waves (MoE) (2), Shanghai, CN; Zhangjiang Laboratory, Shanghai, CN (3); marker 4 = equal
  contribution (dropped for authors 1, 2; SU1 without it 2 errors). Every split marker run read in both layers. ok.
- yao2019 (6; capitals): Hebei University with the three-element unit chain, Baoding, CN (1; committed Hebei
  chain form); NuVision Photonics, Inc., Las Vegas, US (2); General Photonics Corporation, Chino, US (3); Suzhou
  Optoring Technology Ltd, Suzhou, CN (4). Xin Zhao / Xin Le Zhao: YA1 (`slot: 0`) rejected by D302. ok.
- hosseinnia2015 (4; header slots): Georgia Institute of Technology, School of Electrical and Computer Engineering,
  Atlanta, US (1); block 2 "Currently with" MIT, Research Laboratory of Electronics, Cambridge, US, present address
  (HO1 as affiliation 2 errors). ok.
- jahani2018 (14): Alberta (1), Purdue with the school + Birck Nanotechnology Center unit (2), Texas Tech (3), UBC
  (4), Shanghai Institute of Microsystem and Information Technology, Chinese Academy of Sciences (5, academy part of
  the printed name). Equal-contribution note without a marker. ok.
- feilchenfeld2015 (45 printed, 30 slots + 15 `slot: 0`): # IBM Systems & Technology Group, Microelectronics
  Division, Essex Junction, US; unmarked IBM T. J. Watson Research Center, Yorktown Heights, US (layout, grade B,
  D286f; carried by the 24 unmarked authors); * IBM Research GmbH, Rüeschlikon, CH. Every marker run checked against
  both layers (17 authors with #1, 1 with # only, 3 with *). Marker 1 line: FE1 (GLOBALFOUNDRIES as present address)
  and FE2 (as affiliation) both fail (word "to" between marker and org); FE3 / FE4 (first / late author without the
  dropped 1) fail in the PDF layer; FE5 (Doany without `slot: 0`) fails. The note says 47 printed authors and
  "authors 31-47": the header prints 45 names (YAML 45 authors, 15 with `slot: 0`, slots 31-45). F3.
- erdogan1997 (1): University of Rochester, Institute of Optics (printed with "The"), Rochester, US, `single`,
  `p.1 footnote`. T. Erdogan matched. ok.
- wang2020d (4; capitals): Ghent University - imec, Photonic Research Group, Department of Information Technology,
  Ghent, BE (1); Ghent University, Center of Nano and Biophotonics, no city, BE (2). ok.
- goh1997 (3; prose, header slots): NTT Opto-electronics Laboratories, prefecture only (locality ""), JP. ok.

## Fixes

Each `old` string occurs exactly once in `headers.yaml`. FIX probe (F1-F4 together, write run on a scratch copy):
0 errors, 0 warnings; derived-file diff = exactly the soltani2016 #2 row (org name "University of Massachusetts,
Boston", `org_university_of_massachusetts_boston`, match `name`), its compare.csv org id, and the removal of
"University of Massachusetts at Boston" from unmapped_orgs.csv. Rows stay 229.

- F1 oskooi2009 note (line 91): wrong precedent. Replace
  `gatkine2022 / jinguji1996 precedent`
  with
  `gatkine2022 / shang2027 precedent`
- F2 soltani2016 block 2 (line 69) and note (line 66): D301 campus form, as lit_h34 / lit_h74. Replace
  `org: "University of Massachusetts at Boston", unit:`
  with
  `org: "University of Massachusetts", campus: "Boston", unit:`
  and replace
  `block 2 prints University of Massachusetts at Boston (kept as printed)`
  with
  `block 2 prints University of Massachusetts at Boston (org University of Massachusetts, campus Boston, D301; lit_h34 / lit_h74 form)`
- F3 feilchenfeld2015 note (line 306): author count. Replace
  `the author list holds only the first 30 of the 47 printed authors (authors 31-47 slot 0)`
  with
  `the author list holds only the first 30 of the 45 printed authors (authors 31-45 slot 0)`
- F4 (optional) murphy2001 note (line 79): printed form. Replace
  `statement 1 prints MIT Lincoln Laboratory (MIT org, Lincoln Laboratory unit, as earlier batches)`
  with
  `statement 1 prints Lincoln Laboratory directly after Massachusetts Institute of Technology (MIT) (MIT org, Lincoln Laboratory unit, as earlier batches)`

## Questions for the coordinator

- Q1 mak2018a block 3 "Formerly with" (first occurrence in any header batch): the extractor files it under D249
  (no-longer-affiliated note, not a block). The lit contract reads the prose "X was with <block>" as the affiliation
  of the work (D354), and the AMF authors 4-5 and Huang Ying were at IME when the work was done. Recommendation: treat
  "Formerly with" after a printed marker as the marked-block analogue of "was with" (role affiliation) once the
  checker accepts the cue between marker and first field (like "Also at", D442); until then the extractor's record is
  the only passing one (MK1-MK3) and stays. Re-record value: Institute of Microelectronics, Singapore, SG (A*STAR
  parent not copied) for authors 3-5.

## Observations (no YAML change)

- O1 Re-record list after checker changes: mak2018a block 3 / author 3 (Q1); feilchenfeld2015 marker 1
  (GLOBALFOUNDRIES, Essex Junction, US) if a "to <org>" move line is ever accepted as a present-address cue (FE1);
  hauffe2001 P2 country DE (hyphenated country, lindenmann2014 / palmer2026 gap); oskooi2009 all blocks (D416 G1);
  leuthold1998 #5 only with a D412-type statement-name correction (the statement's "M." initial is printed).
- O2 "Swiss Federal Institute of Technology" + Lausanne without `campus` (leuthold1998 P3 here, lit_h72 pfeiffer2018a
  P1 / P2 / P4): D301 would give `campus: "Lausanne"` (LE2 passes 0 errors); the rows are unmapped in both forms (the
  bare-string alias to `org_epfl` is scoped to ofc2026 because the string alone is ambiguous with ETH Zurich). Kept
  for consistency; for the org round decide one form for all four blocks (campus form recommended: it names EPFL
  unambiguously).
- O3 heismann1994 and oskooi2009 are `slots_from_header` with `authors: []`, so their 7 authors appear in no
  compare / extra-author list (same as committed shang2027, shastri2021). Review-only.
- O4 Checker behavior noted while probing: for symbol-marked papers (feilchenfeld2015) the text layer alone fails
  (asterisk block start) and the paper passes through the PDF layer; marker checks therefore rest on the PDF layer
  there, which agrees with the text layer on every #1 run (read by hand).

## Lists for the coordinator

- Re-record list: mak2018a #3-#5 block 3 (Q1); hauffe2001 P2 country; oskooi2009; feilchenfeld2015 marker 1 (only if
  the cue rule changes).
- D412 / D426 review list: none new (kasaya1993 #3 given-name difference is a true `author_list_differs`; the paper
  is unreadable).
- Org round (after F2: 5 strings, 7 rows): Infineon Technologies + unit Fiber Optics Department, DE (1); NuVision
  Photonics, Inc., US (1); Suzhou Optoring Technology Ltd, CN (3); Swiss Federal Institute of Technology + unit
  Institute of Microengineering, Lausanne, CH (1; O2); Virtual Photonics Incorporated, no country (1).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE / BASE_W | none | 0 errors, 0 warnings; derived files byte-identical | batch as written |
| LE1 / LE2 | Melchior readable / P3 campus Lausanne | 2 / 0 errors | unreadable required; campus optional (O2) |
| MK1 / MK2 / MK3 | block 3 recorded / Luo without dropped 3 / Huang Ying with dropped 3 | 2 / 2 / 1 errors | extractor's record is the only passing one (Q1) |
| SO1 | soltani2016 org + campus Boston | 0 errors; row maps to org_university_of_massachusetts_boston | F2 |
| HE1 | heismann1994 single block AT&T Bell Laboratories | 2 errors | unreadable required |
| HA1 | hauffe2001 P2 country DE | 2 errors | country not verifiable |
| MO1 | moller2001 as prose P1 | 2 errors | singular subject not read; single form required |
| MU1 | Murphy on P2 | 5 errors | statements verified |
| VA1 | vanackere2020 block 4 without skip_between | 2 errors | D410 placeholder required |
| BA1 | barwicz2014a plain more_orgs | 0 errors | review-only form; structured form kept |
| FE1 / FE2 | marker 1 block as present address / as affiliation | 6 / 6 errors (block 1 fails in both layers) | dropping required |
| FE3 / FE4 / FE5 | Feilchenfeld / Ferrario without dropped 1; Doany without slot 0 | 6 / 6 / 1 errors | markers and slots verified |
| BE1 / SU1 / HO1 / YA1 | Guerber without 2 / Sun without dropped 4 / block 2 as affiliation / Zhao slot 0 | 2 / 2 / 2 / 2 errors | verified |
| FIX | F1-F4 applied (write run) | 0 errors, 0 warnings; only the soltani2016 #2 row, its compare org id and one unmapped string change | fixes safe |

## Verdict

GO after F1-F3 (F4 optional, note text only). F2 is the only field change (soltani2016 block 2 campus form; 1 row
remapped from unmapped to `org_university_of_massachusetts_boston`). No marker, slot, role or locator change. Q1
(mak2018a "Formerly with") to the coordinator; record stays as is until the checker accepts the cue.
