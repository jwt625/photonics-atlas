---
title: Fresh-context audit of the lit author-affiliation batch lit_h107 (24 papers)
date: 2026-12-07
mode: read-only on the batch (wrote only this record and scratchpad show dumps / page renders / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h107/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D380, D406, D412, D426, D442, D466); D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h102 / lit_h103 audits
verdict: GO after F1-F2 (data) and F3-F7 (notes); 132 slots audited, 129 recorded + 3 no_header (chen2014e #1 / #6, narasimha2007 #3, correct handling); 0 wrong slots; 0 wrong fields; 2 gaps to record (xue2014 second Purdue unit, 4 rows; lim2007 block 2 unit); 5 imprecise notes; 0 privacy findings
---

# Lit header batch audit: lit_h107 (2026-12-07)

## Scope

Batch lit_h107: 24 papers. IEEE prose footnote statements for 13 (halir2008, wu2017a, xue2014, chen2014e,
koonath2006, kopp2014, lee2015, rohit2012, lee2007, liu2019g, grani2015, dupuis2015a, suzuki2019a); single unmarked
blocks for 6 (zain2008, wang2009a, xu2007b, dong2007, you2008, narasimha2007); numbered blocks for 3 (mia2020,
ma2016a, song2008a); grouped layouts for 2 (frantz2006, lim2007). 132 slots in compare.csv, 12 papers
`slots_from_header` (exactly the papers.csv rows with `n_authors_meta` 0), 138 rows. Restricted corpus: this record
names only authors, orgs, units, cities and countries; no paper text is quoted, and no contact, street, building,
postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h107 --corpus lit --codes <id> --pdf`
  (all 24); output in the session scratchpad `h107_audit/show/` only. Page 1 of zain2008, you2008, lim2007 and
  narasimha2007 rendered with pdftoppm (110 dpi, scratchpad `h107_audit/render/`) and looked at (asterisks, grouped
  layout, interleaved ISSCC author lines).
- Contact-line markers (masked in `show`): only the first characters of each contact line on page 1 of `text.md`
  printed: ma2016a 5 (contact line) and the asterisk line; mia2020 the asterisk line. The ma2016a dagger footnote
  (equal contribution) is printed at the end of the paper (single line-start check), not on page 1.
- Per slot: printed name vs the `show` author list (or the header order for the 12 header-slot papers) and
  `compare.csv`; every recorded name searched in printed order in the normalized page-1 text (all 132 found,
  including prose-only and unreadable authors whose names the checker does not search in the author line); markers in
  both layers; block fields (org, unit chain, more_orgs, campus, city, country); role; locator; notes; prose
  statements (subject names, also-with / was-with / pronoun now-with statements, coverage).
- Committed batches grepped for each form question: Alcatel-Lucent + unit Bell Laboratories (12 earlier blocks);
  Coriant Advanced Technology Group as one org (lit_h31 / lit_h88); Institute of Microelectronics without the A*STAR
  parent (36 earlier blocks); the Chinese University of Hong Kong with locality Hong Kong / HK; Harbin Institute of
  Technology with the Shenzhen Graduate School in the unit chain; a same-org `more_orgs` entry for an affiliation
  joined without "with" (lit_h08 ma2018, the only earlier case); every committed row whose source prints
  "<org>, <city>, <unit>": recorded with unit when the gap is short (lit_h26 manganelli2017, Pisa), not recorded only
  for the 12-letter "Santa Barbara" campus gap (lit_h12 fang2006, lit_h73 park2007a, lit_h77 fang2008a, lit_h94
  fang2007, lit_h103 yang2019a), where the checker fails.
- All 138 rows of `header_rows.csv` read by paper: roles primary 129, additional 8, present address 1 (dupuis2015a
  P3); basis prose 79, printed 26, single 25, grouped 8; grade A 138; locators `p.1 footnote` 79, `p.1 header` 59;
  org match name 105, alias 23 (IBM T. J. Watson Research Center 15, the Chinese University of Hong Kong 4, Naval
  Research Laboratory 3, U.S. Army Research Laboratory 1), ror 9 (Institute of Microelectronics 6, National Research
  Council of Canada 3), unmapped 1 (SFA, Inc.); University of California + campus Davis (6 rows) and Los Angeles
  (3 rows) map to the campus orgs by name. `compare.csv`: 129 `recorded`, 3 `no_header`.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, tel, street,
  road, avenue, blvd, highway, suite, room, hall, building, box, P.O., cedex, zip, each street / building / site /
  mail-code token printed in this batch's blocks searched by its printed spelling and not repeated here, every
  3+-digit token, the Singapore / UK / Canada postal formats). Hits: the file comment, type words in notes ("street
  address", "building name", "room", "mail code", "postal code"), D-numbers, the date and "011" in the comment. No
  street, building, postal code, P.O. box or e-mail text anywhere, notes included. The lee2007 note names the
  district Yusong (D366: a district printed before the city goes to the note).
- Probes on scratch copies (`h107_audit/tools/probe.py` + one edit file per variant in `h107_audit/edits/`; scratch
  `LIT_BASE` holding a copy of lit_h107, `RunLog` redirected to `h107_audit/logs/`). BASE: 0 errors, 0 warnings,
  derived files byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml` (sha256 ff855226...).
  Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41, before the extractor's check (2026-12-07 23:39),
  unchanged during the audit. md5 of every repo batch file identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h107 | 24 / 24 | 132 | 129 | 3 (chen2014e #1 / #6, narasimha2007 #3) | 5 slots (xue2014 #2 / #4 / #6 / #7 second unit, F1; lim2007 #4 unit, F2) | 5 notes (F3-F7) | 0 |

- Papers ok 22, partial 2 (chen2014e, narasimha2007), unreadable 0. `slots_from_header` 12; `author_list_differs`
  0; explicit slots 0; dropped-marker entries 1 (ma2016a #9 5, contact footnote); prose papers 13; grouped papers 2;
  unreadable authors 3; 1 unmapped org string (1 row).
- Per paper (slots / rows): zain2008 4 / 4; halir2008 7 / 7; wang2009a 8 / 8; wu2017a 5 / 5; xu2007b 2 / 2;
  xue2014 7 / 7 (11 after F1); chen2014e 6 / 4; frantz2006 4 / 4; dong2007 3 / 3; mia2020 6 / 7; ma2016a 9 / 12;
  you2008 4 / 4; lim2007 4 / 4; koonath2006 3 / 3; kopp2014 10 / 10; lee2015 7 / 7; rohit2012 4 / 4; lee2007 5 / 5;
  liu2019g 3 / 6; narasimha2007 5 / 4; grani2015 4 / 4; dupuis2015a 9 / 10; suzuki2019a 7 / 7; song2008a 6 / 7.
- Privacy findings: 0. Notes: 19 correct, 5 imprecise (F3-F7); 2 notes change with the data fixes (F1, F2).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (132) | 132 | 0 | 0 | 0 |
| markers (129 readable authors) | 129 | 3 unreadable (correct) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (138 rows) | 133 | 5 (F1 4 missing rows, F2 1 empty unit) | 0 | 0 |
| roles (primary / additional / present address) | 138 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (24) | 17 | 0 | 5 (F3-F7) + 2 rewritten with F1 / F2 | 0 |

## Per-paper findings

- zain2008 (4; single, slots from header): University of Glasgow, unit Optoelectronics Research Groups, Department
  of Electronics and Electrical Engineering, Glasgow, GB ("United Kingdom"); building, street and postal code not
  recorded. The asterisk is printed only at the start of the corresponding-author line; no author carries it in
  either text layer or on the page render, so "asterisk marks the corresponding author" is imprecise: F4. ok.
- halir2008 (7; prose, slots from header): P1 Universidad de Málaga with the department (spelled "Comuniciones" as
  printed) and ETSI Telecomunicación as unit chain, Málaga, ES; P2 National Research Council of Canada, unit
  Institute for Microstructural Sciences, Ottawa, CA. Subjects verified (abbreviated forms). ok.
- wang2009a (8; single, slots from header): Zhejiang University, Department of Information Science & Electronics
  Engineering, Hangzhou, CN. Asterisk on the last author (symbol, no entry). ok.
- wu2017a (5; prose): P1 the Chinese University of Hong Kong (article as printed; committed form), Department of
  Electronic Engineering, Hong Kong, HK (the only place printed); P2 Harbin Institute of Technology with the
  department and the Shenzhen Graduate School as unit chain, Shenzhen, CN (lit_h07 form). WU1 (Xu on P1) 5 errors. ok.
- xu2007b (2; single, slots from header): Cornell University, School of Electrical and Computer Engineering, Ithaca,
  country "" (state only). The line before Ithaca is a room number and a building name, not a street: F3. ok.
- xue2014 (7; prose, slots from header): P1 Purdue University, School of Electrical and Computer Engineering, West
  Lafayette, US (three authors); P2 "are also with" Purdue University, Birck Nanotechnology Center, West Lafayette, US
  (four authors). The P2 statement goes on with "and the School of Electrical and Computer Engineering, Purdue
  University, West Lafayette, ..., USA" without a second "with": not a D366 clause (XU1 clause block: 2 errors,
  "'and (also) with' + first field not printed"), but recordable as a structured `more_orgs` entry of P2 with its own
  unit and place (XU2: 0 errors, 4 extra rows), the lit_h08 ma2018 form for an affiliation joined without "with"
  (DevLog-011: plain clauses recorded as more_orgs). The extractor left the second unit out ("same organization"),
  dropping one printed affiliation for authors 2, 4, 6, 7: F1. XU3 (Xuan on P1) 4 errors. Otherwise ok.
- chen2014e (6; prose, slots from header, partial): statement 1 subject "H. Chen and T. (A. M. J.) Koonen":
  PROSE_CUT_RE treats ")" as a sentence boundary, so `_subject` returns only "Koonen". CH1 (both readable, status
  ok) 4 errors; CH2 (Chen readable alone) 2 errors: no alternative recording verifies, unreadable with P1 is the only
  passing form (D366 (8)). The note's values (COBRA Institute, Eindhoven University of Technology, Eindhoven, The
  Netherlands) match the page and carry no postal code, but "printed, not recorded" contradicts the recorded P1 block
  (it holds those values; only the rows are withheld): F7. P2 Alcatel-Lucent + unit Bell Laboratories, Holmdel, US
  (committed majority form; org hyphenated across the line). P3 University of California + campus Davis (printed
  without a comma), Department of Electrical and Computer Engineering, Davis, US (D301). CH3-type campus omission is a
  known review-only gap (KO1 below). S. J. Ben Yoo / statement S. J. B. Yoo verified. Correct handling.
- frantz2006 (4; grouped): G1 SFA, Inc., Crofton, country "" (state only; unmapped); G2 Naval Research Laboratory,
  Washington, country "" (DC only). Mail code, street addresses and suite not recorded; note names none. FR1 (Frantz
  on G2) error "G1 used by no author". Initial forms J. A. / L. B. / J. S. / I. D. agree with the list. ok.
- dong2007 (3; single, slots from header): Cornell University, School of Electrical and Computer Engineering, Ithaca,
  country "". ok.
- mia2020 (6; printed): Texas Tech University, Department of Electrical and Computer Engineering, Lubbock, US; Texas
  Tech University, Department of Physics and Astronomy, Lubbock, US; Purdue University, School of Electrical and
  Computer Engineering, West Lafayette, US. Kim 1,2 plus asterisk (symbol; its footnote line is masked). ok.
- ma2016a (9; printed): University of Toronto, Department of Electrical and Computer Engineering, Toronto, CA;
  California Institute of Technology, Departments of Physics & Applied Physics, Pasadena, US; University of Toronto,
  Department of Physics, Toronto, CA; Massachusetts Institute of Technology, Research Laboratory of Electronics,
  Cambridge, US. Marker 5 on Poon (last author) = contact line (line-start "5" + contact; MA1 without the entry 2
  errors); dagger = equal contribution (footnote at the end of the paper), asterisk = corresponding author. ok.
- you2008 (4; single): Electronics & Telecommunications research Institute (lower-case "research" as printed),
  Daejeon, KR ("Korea"). No author carries the asterisk in either text layer or on the page render; the note says
  "in the text layer": F5. Miran / list Mi-Ran Park auto-matched (same name, hyphenation). ok.
- lim2007 (4; grouped, slots from header): G1 Institute of High Performance Computing, unit Electromagnetics and
  Electronics System (printed after the org), Singapore, SG (three authors); G2 Nanyang Technological University,
  Singapore, SG (Ang). Render confirms the two groups and blocks. The G2 unit (School of Electrical and Electronic
  Engineering, printed after "Nanyang Technological University, Singapore,") was dropped as "not one segment with
  the org", but the checker accepts it (LM1: 0 errors; the city gap is within the checker's 10-letter slack) and the
  one committed case of a short city between org and unit records the unit (lit_h26 manganelli2017, Pisa). The
  committed drops all concern the 12-letter Santa Barbara campus gap, where the checker fails. Record it: F2 (note
  rewritten; the note's "division" is also not a printed word). LM2 (Ang on G1) 3 errors. Otherwise ok.
- koonath2006 (3; prose, slots from header): "The authors are with" University of California + campus Los Angeles,
  Department of Electrical Engineering, Los Angeles, US (D301; maps to the UCLA registry org). KO1 (no campus) 0
  errors: known review-only gap. ok.
- kopp2014 (10; prose, slots from header): P1 Chiral Photonics, Pine Brook, US (statement article "the" not copied);
  P2 IMEC, Leuven (hyphenated across the line, verified), BE. ok.
- lee2015 (7; prose): P1 IBM T. J. Watson Research Center, Yorktown Heights, US (six authors); P2 U.S. Army Research
  Laboratory, Adelphi, US; the site name after the org not stored (named by type only, lit_h61 park2007b handling).
  Petar Pepeljugoski / Petar K., Russell Budd / Russell A. auto-matched. ok.
- rohit2012 (4; prose): "The authors are with" Eindhoven University of Technology, unit COBRA Research Institute,
  Eindhoven, NL. ok.
- lee2007 (5; prose): "The authors are with" Electronics and Telecommunications Research Institute, unit IT
  Convergence and Components Laboratory, locality Taejon (the city as printed, D366), KR ("Korea"); district Yusong in
  the note. LE1 (locality Yusong) 0 errors, review-only; the extractor's call is the rule. Hokyun / list Ho-Kyun Ahn
  auto-matched (transliteration, initials agree). ok.
- liu2019g (3; prose): P1 Zhejiang University with the centre and two key laboratories as unit chain, Hangzhou, CN;
  P2 clause ("and also with") Zhejiang University, Ningbo Research Institute, Ningbo, CN; all authors carry both. LG1
  (clause omitted) 2 errors (D361 coverage catches this clause). List slot 3 "Daoxin Dai A" (D412 artefact)
  auto-matched to the printed Daoxin Dai. ok.
- narasimha2007 (5; single, partial): ISSCC two-column page; render confirms the author lines (Narasimha, Analui,
  Liang / Sleboda, Gunn) and the single block Luxtera, Carlsbad, CA (state, no country: country "" correct; NA2 with
  "US" 2 errors). The second-column body line printed between "Yi Liang," and "Thomas J. Sleboda" in both text layers
  is read character by character as Liang's marker run (scratch evaluation of the checker's normalized segment: a
  whole body line, not one stray letter and digit); NA1 (Liang readable, status ok) 2 errors. Unreadable is the only
  passing form; the note's wording is imprecise: F6. Correct handling.
- grani2015 (4; prose, slots from header): "The authors are with" University of California + campus Davis, Department
  of Electrical and Computer Engineering, Davis, US. ok.
- dupuis2015a (9; prose): P1 IBM T. J. Watson Research Center, Yorktown Heights, US (eight authors); P2 the same org
  for Rylyakov's separate "was with" statement (affiliation of the work, primary; two statements naming one org are
  two blocks); P3 "He is now with" Coriant Advanced Technology Group, New York, US, `present_address` (one org name,
  lit_h31 / lit_h88 form). DU1 (P3 as affiliation) 2 errors; DU2 (P3 removed) 2 errors (D361 pronoun statement);
  DU3 (Rylyakov on P1) 22 errors. Douglas M. Gill / list D. M. Gill auto-matched. ok.
- suzuki2019a (7; prose): "The authors are with" National Institute of Advanced Industrial Science and Technology,
  Tsukuba, JP; author line split around ORCID icons, all names verified in order. ok.
- song2008a (6; printed, slots from header): 1 Institute of Microelectronics, Singapore, SG (the A*STAR parent with
  its expanded name not copied, contract parent rule; SO1 with A*STAR in `more_orgs` 0 errors, review-only); 2 Jilin
  University with the state key laboratory and the college as unit chain, Changchun, CN ("People's Republic of
  China"). Song 1,2 (space before the run). ok.

## Fixes

Each replaced string occurs once in `headers.yaml` (line numbers of the stamped file). All seven applied together on a
scratch copy (FIX probe): 0 errors, 0 warnings; `header_rows.csv` 138 -> 142 rows (4 new xue2014 rows, org_k 2,
Purdue University, School of Electrical and Computer Engineering) and the lim2007 #4 row gains its unit;
`compare.csv` and `unmapped_orgs.csv` byte-identical.

- F1 xue2014 P2 (line 77) and note (line 74): record the second affiliation of the "are also with" statement as a
  structured `more_orgs` entry (lit_h08 ma2018 form). Replace
  `unit: "Birck Nanotechnology Center", locality: "West Lafayette", country: "US", locator: "p.1 footnote"}`
  with
  `unit: "Birck Nanotechnology Center", more_orgs: [{org: "Purdue University", unit: "School of Electrical and Computer Engineering", locality: "West Lafayette", country: "US"}], locality: "West Lafayette", country: "US", locator: "p.1 footnote"}`
  and in the note replace
  `(second unit not recorded, same organization)`
  with
  `(recorded as a structured more_orgs entry of block P2 with its own unit and place, as lit_h08 ma2018)`
- F2 lim2007 G2 (line 177) and note (line 174): record the school as unit. Replace
  `{marker: "G2", basis: grouped, org: "Nanyang Technological University", locality: "Singapore", country: "SG"}`
  with
  `{marker: "G2", basis: grouped, org: "Nanyang Technological University", unit: "School of Electrical and Electronic Engineering", locality: "Singapore", country: "SG"}`
  and in the note replace
  `block 1 prints the division after the institute (unit), then a street address and a building name; block 2 prints Singapore between the university and the school, so the school is not one segment with the org (unit not recorded)`
  with
  `block 1 prints a sub-unit after the institute (unit), then a street address, a unit number and a building name; block 2 prints the city Singapore between the university and the school (school recorded as unit: the short gap passes the segment check, as lit_h26 manganelli2017)`
- F3 xu2007b note (line 64). Replace
  `a room and street line before Ithaca not recorded`
  with
  `a room number and building name before Ithaca not recorded`
- F4 zain2008 note (line 7). Replace
  `single unmarked block; asterisk marks the corresponding author; a building name`
  with
  `single unmarked block; an asterisk opens the corresponding-author line (no author carries it in either text layer or on the page); a building name`
- F5 you2008 note (line 162). Replace
  `(no author carries it in the text layer)`
  with
  `(no author carries it in either text layer or on the page)`
- F6 narasimha2007 note (line 265). Replace
  `a body line printed between author 3 and author 4 puts a stray letter and digit after the name of author 3, so his marker run cannot be read (checker reads them as markers)`
  with
  `a second-column body line printed between author 3 and author 4 follows the name of author 3 directly, and the checker reads its letters and digits as his marker run, so it cannot be verified (the page render shows no marker)`
- F7 chen2014e note (line 90). Replace
  `no rows (printed, not recorded: COBRA Institute`
  with
  `no rows (block P1 holds the printed values: COBRA Institute`

## Observations (no YAML change)

- O1 chen2014e: a parenthesized initials group inside a statement subject ("T. (A. M. J.) Koonen") ends the subject
  at ")" (PROSE_CUT_RE), so both subject names of statement 1 are lost. Checker gap for the owner list; re-record
  chen2014e #1 / #6 with P1 once ")" inside a subject name is not a boundary.
- O2 narasimha2007: interleaved two-column ISSCC header; the author line is clean on the page render only. Re-record
  #3 if the checker learns to stop a marker run at a line break followed by a lower-case word.
- O3 xue2014: a second affiliation joined by "and the" (no "with") is not caught by D361 coverage and is not a clause
  form; F1 uses the ma2018 `more_orgs` route. Owner list: a same-org `more_orgs` entry yields a second row with the
  same org id (as ma2018).
- O4 The checker's unit-org segment test allows up to 10 letters between unit and org, so a short city ("Pisa",
  "Singapore") passes while "Santa Barbara" fails; the contract text says "one contiguous printed segment". F2
  follows the passing form and the manganelli2017 precedent; the coordinator may instead rule that a printed city
  between org and unit always drops the unit (then F2 becomes note-only).
- O5 Known review-only alternatives reconfirmed: campus omission (KO1), parent in `more_orgs` (SO1), locality = the
  district (LE1).

## Lists for the coordinator

- Re-record list: chen2014e #1 / #6 (after O1), narasimha2007 #3 (after O2).
- D426 review list: none (you2008 Miran / Mi-Ran, lee2007 Hokyun / Ho-Kyun: same names, hyphenation only).
- Org round (1 unmapped string, 1 row): SFA, Inc., Crofton, no country (US by state only).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived files byte-identical | batch as written |
| XU1 / XU2 / XU3 | xue2014 second unit as clause block / as `more_orgs` of P2 / Xuan on P1 | 2 / 0 / 4 errors | no "with" clause; more_orgs records it (F1) |
| CH1 / CH2 | chen2014e Chen and Koonen readable / Chen alone readable | 4 / 2 errors | subject ends at ")"; unreadable required |
| NA1 / NA2 | narasimha2007 Liang readable / country US | 2 / 2 errors | unreadable required; no country printed |
| LM1 / LM2 | lim2007 G2 with the school as unit / Ang on G1 | 0 / 3 errors | unit recordable (F2); grouping verified |
| FR1 | frantz2006 Frantz on G2 | 1 error | grouping verified |
| DU1 / DU2 / DU3 | dupuis2015a P3 as affiliation / P3 removed / Rylyakov on P1 | 2 / 2 / 22 errors | was-with + now-with present address verified |
| MA1 | ma2016a Poon without dropped 5 | 2 errors | contact footnote entry required |
| LG1 | liu2019g clause omitted | 2 errors | clause verified |
| WU1 | wu2017a Xu on P1 | 5 errors | statements verified |
| KO1 / SO1 / LE1 | no campus / A*STAR in `more_orgs` / locality Yusong | 0 errors each | review-only alternatives; extractor forms follow the rules |
| FIX | F1-F7 applied (scratch copy) | 0 errors, 0 warnings; rows 138 -> 142; compare / unmapped byte-identical | fixes safe |

## Verdict

GO after F1-F7. F1 (xue2014, 4 rows) and F2 (lim2007 unit) are data gaps the checker accepts; F3-F7 are note text.
Calls confirmed: chen2014e partial (no alternative verifies); narasimha2007 partial; dupuis2015a was-with IBM (P2) +
now-with Coriant Advanced Technology Group present address (P3); frantz2006 and lim2007 grouped layouts; University of
California + campus Davis / Los Angeles; lee2007 locality Taejon; song2008a A*STAR parent not copied; ma2016a marker 5
as a dropped contact footnote; all fields free of street, building, postal, box and contact text.
