---
title: Fresh-context audit of the lit author-affiliation batch lit_h111 (27 papers)
date: 2026-12-09
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h111/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D416, D426, D442, D521, D699, D756); D249, D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h110 audit
verdict: GO as written; 243 slots audited, 240 recorded + 3 no_header (bose2024 #6 not printed, fulop2018 #4 not printed, fulop2018 #3 unreadable: correct handling); 16 header-only authors (slot 0); 0 wrong slots; 0 wrong fields; 0 gaps to record; 2 optional note edits (N1, N2); 0 privacy findings
---

# Lit header batch audit: lit_h111 (2026-12-09)

## Scope

Batch lit_h111: 27 papers. IEEE prose footnote statements for 13 (mu2019, yamada2006a, torounidis2006, stankovic2011,
zhao2019a, pintus2011, zhang2018c, jin2015, heck2009, lee2016a, bian2023, fang2008b, kiyat2005); numbered blocks for 10
(hafezi2012, bose2024, fulop2018, martins2022, corcoran2020, bao2019, littlejohns2020, wei2025, zhang2021i,
dong2012a); single unmarked blocks for 4 (jiang2020a, zhou2012, passaro2012, lukashchuk2022). 9 papers
`slots_from_header` (exactly the papers.csv rows with `n_authors_meta` 0). 243 slots in compare.csv, 257 printed
authors (240 recorded, 1 unreadable, 16 slot 0), 274 rows. Restricted corpus: this record names only authors, orgs,
units, cities and countries; no paper text is quoted, and no contact, street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h111 --corpus lit --codes <id> --pdf`
  (all 27), plus `--pages 2-8` for lukashchuk2022 (contact footnotes at the end of the paper); output in the session
  scratchpad `h111_audit/show/` only.
- Per slot: printed name vs the `show` author list (or the header order for the 9 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subjects, "was with" / "is now with", coverage of every author).
- Committed batches grepped for each form question: Joint Quantum Institute + NIST / University of Maryland without
  campus (lit_h02, h14, h27, h85, h88, h105: 6 earlier blocks, same form); Université Côte d'Azur + CNRS + CRHEA,
  Valbonne (lit_h48 tabatabavakili2019; lit_h52 CRHEA-CNRS); Xi'an institute printed with repeated words (lit_h78:
  same first-segment form, same paper family); Alcatel-Lucent + unit Bell Labs / Bell Laboratories (20+ earlier
  blocks); "Ghent University-IMEC" (31 earlier blocks, D426 dash-joined form); University of Massachusetts + campus
  (Boston 3, Lowell 1 in lit_h58; lit_h95 keeps "University of Massachusetts Lowell" whole, both map to the Lowell
  org); City University of Hong Kong with the THz state key laboratory in the unit chain (11 earlier blocks); MIT +
  unit Lincoln Laboratory (13 earlier blocks); SUPA in the unit chain (Heriot Watt precedent); the same-sentence
  "was with A and is now with B" clause (lit_h07, lit_h09, lit_h109: present address not recorded, status ok);
  glued letter markers (D416 G1: unreadable / partial, re-record list).
- Checker code read for the glued-cue split (`scripts/ofc_headers.py` line 1057: lower-case letter only, D366).
- All 274 rows of `header_rows.csv` read by paper: roles primary 262, additional 9, present address 3 (heck2009 P2,
  P4, P7); basis printed 149, prose 102, single 23; grade A 274; locators `p.1 header` 172, `p.1 footnote` 102; org
  match name 220, alias 26, ror 5, unmapped 23 (8 strings). `compare.csv`: 240 `recorded`, 3 `no_header`.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail-domain fragments printed in
  this batch's footnotes, e-mail, phone, fax, tel, street, road, avenue, boulevard, drive, mall, highway, suite, room,
  hall, building, bldg, box, P.O., cedex, zip, via, rue, ward, each street / park / neighbourhood / ward token printed
  in this batch's blocks searched by its printed spelling and not repeated here, every 3+-digit token outside the
  source ids, hyphenated postal digits, the UK / Canada / Ireland postal formats). Hits: only "Intel", "Telegraph",
  "Patel" (tel), the comment line, decision ids and the range "31-45". No street, building, postal code, P.O. box or
  e-mail text anywhere, notes included: littlejohns2020 names "a neighbourhood and a ward number" by type only (no
  number), martins2022 names "a technology park" by type only.
- Probes on scratch copies (`h111_audit/tools/probe.py` + one edit file per variant in `h111_audit/edits/`; scratch
  `LIT_BASE` holding a copy of lit_h111, `RunLog` redirected to `h111_audit/logs/`). BASE: 0 errors, 3 warnings (the
  three explicit slots), derived files byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml`
  (sha256 762b6496...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41, before the extractor's check
  (2026-12-09 21:44), unchanged during the audit. md5 of every repo batch file identical before and after the audit;
  no repo log written by the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h111 | 27 / 27 | 243 | 240 | 3 (bose2024 #6, fulop2018 #3, fulop2018 #4) | 0 | 0 (2 optional notes, N1 N2) | 0 |

- Papers ok 26, partial 1 (fulop2018), unreadable 0. `slots_from_header` 9; `author_list_differs` 3 (bose2024,
  fulop2018, bian2023); explicit slots 3 (fulop2018 Leaird 7, fang2008b Fang 1, zhang2021i Rivero-Baleine 14) plus 16
  `slot: 0` (fulop2018 Torres-Company, bian2023 authors 31-45); dropped-marker entries 0; prose papers 13; clause
  blocks 0; unreadable authors 1; 8 unmapped org strings (23 rows).
- Per paper (slots / rows): jiang2020a 8 / 8; mu2019 6 / 6; yamada2006a 6 / 6; torounidis2006 3 / 3; stankovic2011
  6 / 6; zhou2012 4 / 4; hafezi2012 2 / 4; zhao2019a 7 / 7; pintus2011 3 / 3; passaro2012 6 / 6; zhang2018c 5 / 5;
  bose2024 8 / 7; fulop2018 10 / 11; jin2015 4 / 4; heck2009 11 / 14; martins2022 15 / 37; corcoran2020 11 / 11;
  lee2016a 8 / 8; bao2019 13 / 15; bian2023 30 / 30; fang2008b 7 / 7; littlejohns2020 33 / 33; wei2025 9 / 9;
  kiyat2005 3 / 3; lukashchuk2022 5 / 5; zhang2021i 17 / 19; dong2012a 3 / 3. Slot-0 authors derive no rows (they go
  to the aggregate's extra-authors list).
- Privacy findings: 0. Notes: 27 correct; 2 optional wording edits (N1, N2).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (243 + 16 slot 0) | all | 0 | 0 | 0 |
| markers (256 readable printed authors) | 256 | 1 unreadable (correct) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (274 rows) | 274 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 274 | 0 (lee2016a present address: checker gap, see Q6) | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (27) | 27 | 0 | 0 (N1, N2 optional) | 0 |

## Answers to the coordinator's questions

1. Slots from the printed header (yamada2006a, torounidis2006, stankovic2011, zhou2012, hafezi2012, pintus2011,
   passaro2012, heck2009, littlejohns2020): `show` prints "[no author list: slots_from_header]" for all 9 and for no
   other paper; YAML author order equals the printed order in each (littlejohns2020 33 names, heck2009 11). Correct.
2. bose2024: the header (text and PDF layers) prints 7 authors; author list slot 6 Nitesh Chauhan is not printed
   anywhere in the header; `no_header` for slot 6 and `author_list_differs` are right. Mark W. Harrington / list Mark
   Harrington auto-matched.
3. fulop2018: Victor Torres-Company is printed last (marker 1) and is not in the 10-slot list; slot 4 Óskar B.
   Helgason is not printed. `slot: 0` passes D302 (Helgason is not name-compatible). Correct.
4. bian2023: 45 printed names counted in the author line and in the four statements (GlobalFoundries 35, Lumentum
   Operations LLC 5, Ranovus Inc 4, Ranovus GmbH 1; every author covered once); the list stops at 30 (the first 30
   printed names, in order). Authors 31-45 `slot: 0` with `author_list_differs`. The parenthesized equal-contribution
   sentence carries no printed marker (no entry needed). Correct.
5. Name-variant slots: all three explicit slots are required (FA1, FU6, ZH1 without `slot:` fail with "matches 0
   metadata slots"). Dan. / Daniel Leaird: nickname with the same initial (D287; lit_h73 xue2015 precedent, slot 7);
   Alexander W. / Alex Fang: alternate form, initials agree (D287); Clara Rivero-Baleine / Clara Rivero: name-part
   variant (second family name dropped from the list, D287). Correct; the warnings are the expected D287 notices.
6. lee2016a Pavarelli: keep `ok`. The statement prints "was with" Tyndall (Cork, Ireland), and the same sentence
   continues "and is now with" Huawei Technologies Düsseldorf GmbH, European Research Center, München, Germany. P2
   Tyndall is the affiliation of the work (D354) and verifies. The present address cannot be recorded: as a clause
   block LE2 fails 2 errors ("and (also) with" pattern has no "now" form), as its own statement block LE3 fails 2
   errors (subject not resolved). `partial` is defined by an unreadable author (D249; the checker rejects `partial`
   without one, FU2), and making Pavarelli unreadable would only drop the verified Tyndall row. Same handling as the
   committed lit_h07, lit_h09 and lit_h109 "and is now with" clauses (status ok, present address in the note);
   barwicz2016 (lit_h17) is `partial` for a different author (hyphenated subject), not for its present-address gap.
   Re-record list (checker gap: same-sentence "and is now with" clause).
7. fulop2018 `partial`: the present-address mark of Lorences-Riesgo reads as a capital "T" glued to "Now at" in both
   layers (PDF superscript "1,T"). The checker's glued-cue split covers a lower-case letter only (line 1057). FU1 / FU3
   (block T as present address, author readable) fail 2 errors (cue not seen); FU4 (block T as a regular affiliation)
   passes 0 errors but would record a printed present address as an affiliation (wrong role, rejected); FU5 (T as a
   dropped marker, author readable) passes 0 errors but drops a present-address marker, which the contract forbids
   (a marker that points to a present address is an affiliation marker). `unreadable: true` with status `partial` is
   the D416 G1 precedent (lit_h74 shastri2021, lit_h101 shang2027). Correct; re-record list.
8. martins2022 block 1: the place run is a technology-park name, a postal code and Valbonne. Locality Valbonne matches
   the committed CRHEA blocks (lit_h48, lit_h52). MA1 (locality Sophia Antipolis) also passes 0 errors (the checker
   finds the locality anywhere in the block); review-only. Block 3 (Institut de Physique de Nice, Valbonne) and the
   three-organization forms follow lit_h48. "Université Cote d'Azur" without the circumflex in block 1 is as printed.
   Correct.
9. littlejohns2020 block 2: a neighbourhood and a municipality ward number precede Kathmandu, which carries the postal
   code; locality Kathmandu (D366: a district before the city goes to the note). LI1 (locality = the neighbourhood)
   passes 0 errors; review-only. The note names the parts by type only. Correct.
10. bao2019 block 1: the block prints the lab, department, university, a postal code and UK, no city; locality "" (D249
    / D288). BA1 (Brighton) fails 2 errors (not printed). Correct.
11. corcoran2020 block 5: the institute name is printed with repeated words and "of CAS"; recorded as the first
    contiguous segment, parent not copied, exactly the lit_h78 form (same author group, same misprint). CO1 (whole
    printed run as org) passes 0 errors; review-only. The row maps to the Xi'an institute by name. Correct.
12. Campus blocks (D301): zhao2019a, bose2024 and fang2008b / kiyat2005 / pintus2011 University of California + Santa
    Barbara (no-comma prints in zhao2019a and bose2024: lit_h59 / D699 form; en-dash print in heck2009 P2);
    zhang2018c Davis; jin2015 University of Massachusetts + Dartmouth (unmapped until the registry has the campus,
    correct per D301); zhang2021i University of Massachusetts + Lowell (no comma; maps to the Lowell org by name).
    JI1 (no campus) passes 0 errors: the known review-only gap. hafezi2012 joint block without campus: the 6-block
    committed form. Correct.
13. dong2012a "Murry Hill": printed so in both layers; DO1 ("Murray Hill") fails 2 errors. As printed is the rule
    (lit_h17 "Ducan", lit_h110 "Hwasung-City"). Bell Labs as unit under Alcatel-Lucent matches the committed blocks.
    Correct.
14. pintus2011: statement 1 adds an on-leave clause naming a Pisa school: a non-affiliation footnote (D249), not
    recorded, named in the note. Correct.

## Per-paper findings

- jiang2020a (8; single): Stanford University, Department of Applied Physics and Ginzton Laboratory, Stanford, US.
  Asterisk and dagger lines are contact lines. ok.
- mu2019 (6; prose): "The authors are with" University of Twente, unit "Optical Sciences group MESA+ Institute for
  Nanotechnology" (no comma printed between group and institute), Enschede, NL. ok.
- yamada2006a (6; prose, header slots): NTT, Microsystem Integration Laboratories, Atsugi, JP. ok.
- torounidis2006 (3; prose, header slots): Chalmers University of Technology, Photonics Laboratory, Department of
  Microtechnology and Nanoscience, Göteborg (hyphenated across the line), SE. ok.
- stankovic2011 (6; prose, header slots): P1 Ghent University-IMEC, Photonics Research Group, INTEC Department, Ghent,
  BE (3 authors); P2 Intel Corporation, Santa Clara, US (3 authors). Subjects verified. ok.
- zhou2012 (4; single, header slots): Institute of Microelectronics, Singapore, SG; A*STAR parent not copied. ok.
- hafezi2012 (2; printed, header slots): 1 Joint Quantum Institute + NIST + University of Maryland, College Park, US;
  2 Institute for Quantum Optics and Quantum Information of the Austrian Academy of Sciences, Innsbruck, AT
  (unmapped). ok.
- zhao2019a (7; prose): University of California + Santa Barbara, Department of Electrical and Computer Engineering.
  Simone Tommaso Šuran Brunelli / list Simone Šuran Brunelli and Larry A. / L.A. Coldren auto-matched. ok.
- pintus2011 (3; prose, header slots): P1 University of California + Santa Barbara (no unit; Q14); P2 same + Department
  of Electrical and Computer Engineering. ok.
- passaro2012 (6; single, header slots): Politecnico di Bari, Photonics Research Group, Dipartimento di
  Elettrotecnica ed Elettronica, Bari, IT. ok.
- zhang2018c (5; prose): University of California + Davis, Department of Electronic and Computer Engineering (as
  printed), Davis, US. ok.
- bose2024 (8 slots, 7 printed; printed): 1 University of California + Santa Barbara, ECE, Santa Barbara, US; 2 Octave
  Photonics, Louisville, US. Newman 2, all others 1; Blumenthal's asterisk is the corresponding-author mark. ok.
- fulop2018 (10 slots; printed, partial): 1 Chalmers (Photonics Laboratory chain), Göteborg, SE; 2 Purdue University,
  School of Electrical and Computer Engineering; 3 Purdue University, Birck Nanotechnology Center; both West Lafayette,
  US. Xuan, Qi, Weiner 2,3. Author 3 unreadable (Q7); slot 0 / no_header per Q3. Correct handling.
- jin2015 (4; prose): P1 University of Massachusetts + Dartmouth, RF/Photonic Laboratory, Dartmouth, US (unmapped);
  P2 Jinan Jingzheng Electronics Company, Ltd., Jinan, CN (Zhang, third printed). ok.
- heck2009 (11; prose, header slots): P1 / P5 / P6 COBRA Research Institute, Eindhoven University of Technology,
  Eindhoven, NL; P2 University of California + Santa Barbara (present address of Heck); P3 / P8 Politecnico di Torino,
  Dipartimento di Elettronica, Turin, IT; P4 Teleoptix, Cornate d'Adda (Milan second place, in the note), IT (present
  address of La Porta, unmapped); P7 Cedova B.V., Eindhoven, NL (present address of Augustin, unmapped). Every
  "was with" and "He is now with" statement recorded; carriers verified both ways. ok.
- martins2022 (15; printed): 1 Université Cote d'Azur + CNRS + CRHEA, Valbonne, FR; 2 NAPA-Technologies, Archamps, FR
  (unmapped); 3 Université Côte d'Azur + Centre National de La Recherche Scientifique + Institut de Physique de Nice,
  Valbonne, FR; 4 University of Glasgow, School of Engineering, Glasgow, GB ("UK"); 5 Sant'Anna School of Advanced
  Studies, TeCIP institute, Pisa, IT. Colmagro 1,2; Sorel 4,5; dagger = corresponding author. List Renato Martins /
  Mohamed Aziz Ben Youssef / M. Giudici auto-matched. ok.
- corcoran2020 (11; printed): 1 Monash University, Clayton, AU; 2 Swinburne, Optical Sciences Centre, Hawthorn, AU;
  3 RMIT University, School of Engineering, Melbourne, AU; 4 City University of Hong Kong, Department of Physics and
  Material Science, Hong Kong, HK; 5 Xi'an institute, Xi'an, CN (Q11); 6 INRS-Énergie, Matériaux et
  Télécommunications, Varennes, CA. ok.
- lee2016a (8; prose): P1 Tyndall National Institute, Cork, IE (Lee, Carroll, Scarcella, O'Brien); P2 Tyndall (Pavarelli,
  was with; Q6); P3 CEA-Leti-Minatec, Grenoble, FR; P4 STMicroelectronics, Pavia, IT. ok.
- bao2019 (13; printed): 1 University of Sussex, Epic Lab / Dept. of Physics and Astronomy, locality "", GB; 2 City
  University of Hong Kong, Hong Kong, HK; 3 Xi'an institute, Chinese Academy of Science (as printed), Xi'an, CN;
  4 University of Strathclyde, SUPA, Department of Physics, Glasgow, GB; 5 INRS-EMT, Varennes, CA; 6 UESTC, Institute
  of Fundamental and Frontier Sciences, Chengdu, CN; 7 ITMO University, St. Petersburg, RU; 8 Swinburne, Centre for
  Microphotonics, Hawthorn, AU. Morandotti 5,6,7. ok.
- bian2023 (30 slots, 45 printed; prose): P1 GlobalFoundries, Malta, US; P2 Lumentum Operations LLC, San Jose, US;
  P3 Ranovus Inc, Kanata, CA; P4 Ranovus GmbH, Nuremberg, DE (Q4). ok.
- fang2008b (7; prose): P1 University of California + Santa Barbara, ECE (5 authors); P2 Intel Corporation, Photonics
  Technology Laboratory, Santa Clara, US (Koch, Jones). ok.
- littlejohns2020 (33; printed, header slots): 1 University of Southampton, Optoelectronics Research Centre; 2 Phutung
  Research Institute, Biophotonics Lab, Kathmandu, NP (unmapped; Q9); 3 University of Manchester (department and Photon
  Science Institute as one unit); 4 University of Bristol; 5 Tyndall National Institute, Photonics Packaging Group,
  Cork, IE; 6 University of Glasgow, School of Engineering; 7 University of Southampton, Electronics and Computer
  Science. Markers verified for all 33 (Sorel 6, Chong 7). ok.
- wei2025 (9; printed): 1 University of Twente, Nonlinear Nanophotonics Group, MESA+ Institute of Nanotechnology,
  Enschede, NL; 2 City University of Hong Kong with the department and the THz state key laboratory as unit, Hong Kong,
  HK. David Marpaung / list David A. I. Marpaung auto-matched. ok.
- kiyat2005 (3; prose): P1 Bilkent University, Turk Telekom Bilkent Laboratories, Department of Physics, Ankara, TR;
  P2 University of California + Santa Barbara, Electrical and Computer Engineering Department. Aydinli / list Aydınlı
  auto-matched. ok.
- lukashchuk2022 (5; single): EPFL as printed with the LPQM unit, Lausanne, CH. The symbol marks point to contact
  lines on the last page (page 8 checked). ok.
- zhang2021i (17; printed): 1 MIT, Department of Materials Science & Engineering, Cambridge; 2 University of
  Massachusetts + Lowell, ECE, Lowell; 3 MIT, Lincoln Laboratory, Lexington; 4 University of Central Florida, The
  College of Optics & Photonics, Department of Materials Science and Engineering, Orlando; 5 MIT, Materials Research
  Laboratory, Cambridge; 6 Lockheed Martin Corporation, Missiles and Fire Control, Orlando; all US. Gu and Hu 1,5;
  Rivero-Baleine 6. ok (N1 optional).
- dong2012a (3; printed): 1 Alcatel-Lucent, Bell Labs, Holmdel, US; 2 same, Murry Hill (as printed), US (Q13).
  Young-kai / list Young-Kai Chen auto-matched. ok.

## Fixes

No required fix. Optional note edits (both applied together on a scratch copy, N12: 0 errors, 3 warnings;
`header_rows.csv`, `compare.csv` and `unmapped_orgs.csv` byte-identical):

- N1 zhang2021i note (line 475): the clause "block 6 is printed after block 5" carries no information (blocks are
  printed 1-6 in order). Replace
  `block 4 prints a college and a department before the University of Central Florida (unit chain); block 6 is printed after block 5; author 14`
  with
  `block 4 prints a college and a department before the University of Central Florida (unit chain); author 14`
- N2 fulop2018 note (line 166): repeated author-6 clause. Replace
  `author 6 printed as Dan. E. Leaird (author list Daniel E. Leaird); author 6 nickname form (slot 7, D287);`
  with
  `author 6 printed as Dan. E. Leaird (author list Daniel E. Leaird, nickname form: slot 7, D287);`

## Observations (no YAML change)

- O1 Glued capital-letter present-address mark (fulop2018 "T" + "Now at"): the D366 split at line 1057 covers lower-case
  letters only, and with the cue unseen the checker accepts the block as a regular affiliation (FU4). Owner list:
  extend the split to a single capital letter before a cue word, then re-record fulop2018 #3 (block T, IT-Instituto de
  Telecomunicações, Aveiro, PT, present address).
- O2 Same-sentence "was with A and is now with B" (lee2016a; earlier lit_h07, lit_h09, lit_h109): the clause pattern has
  no "now" form. Owner list; re-record lee2016a #4 (Huawei Technologies Düsseldorf GmbH, European Research Center,
  München, DE, present address).
- O3 Known review-only alternatives reconfirmed: campus omission (JI1), locality anywhere in the block (MA1, LI1), whole
  misprinted institute run (CO1).

## Lists for the coordinator

- Re-record list: fulop2018 #3 (Abel Lorences-Riesgo, marker T present address, after O1); lee2016a #4 (Nicola
  Pavarelli, present address, after O2).
- D426 review list: none new (the three explicit slots are D287 cases).
- Org round (8 unmapped strings, 23 rows): CRHEA (Valbonne, FR; 9 rows; lit_h48 request), NAPA-Technologies (Archamps,
  FR), Cedova B.V. (Eindhoven, NL), Teleoptix (Cornate d'Adda, IT), Institute for Quantum Optics and Quantum
  Information of the Austrian Academy of Sciences (Innsbruck, AT), University of Maryland on the joint JQI block (College
  Park, US; committed form), University of Massachusetts + Dartmouth (US; campus org needed), Phutung Research Institute
  (Kathmandu, NP).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 3 warnings; derived files byte-identical | batch as written |
| FU1 / FU3 | fulop2018 block T as present address, author readable (status partial / ok) | 3 / 2 errors | cue glued to capital T not seen |
| FU4 | as FU3 with block T as regular affiliation | 0 errors | wrong role; rejected (O1) |
| FU2 / FU5 | T as dropped marker, author readable (status partial / ok) | 1 / 0 errors | drops a present-address marker; rejected |
| FU6 / FA1 / ZH1 | explicit slot removed (Leaird / Fang / Rivero-Baleine) | 1 / 2 / 2 errors | explicit slots required |
| LE2 / LE3 | lee2016a Huawei present address as clause block / own block | 2 / 2 errors | not recordable (O2) |
| MA1 | martins2022 block 1 locality Sophia Antipolis | 0 errors | review-only; Valbonne kept (lit_h48) |
| LI1 | littlejohns2020 block 2 locality = the neighbourhood | 0 errors | review-only; D366 |
| BA1 | bao2019 block 1 locality Brighton | 2 errors | not printed; empty correct |
| DO1 | dong2012a locality Murray Hill | 2 errors | as printed required |
| JI1 | jin2015 without campus | 0 errors | review-only; D301 form kept |
| CO1 | corcoran2020 block 5 whole repeated run as org | 0 errors | review-only; lit_h78 form kept |
| N12 | N1 + N2 note edits | 0 errors, 3 warnings; derived files byte-identical | optional edits safe |

## Verdict

GO as written; N1 and N2 optional. Calls confirmed: 9 header-slot papers; bose2024 slot 6 not printed; fulop2018
Torres-Company slot 0, Helgason not printed, author 3 unreadable with status `partial` (glued capital T, D416 G1
handling); bian2023 45 printed / 30 listed with authors 31-45 slot 0; explicit slots for Dan. E. Leaird, Alexander W.
Fang and Clara Rivero-Baleine (all required, D287); lee2016a kept `ok` (Pavarelli readable with the verified "was with"
Tyndall block; `partial` needs an unreadable author; lit_h07 / h09 / h109 precedent); martins2022 Valbonne;
littlejohns2020 Kathmandu; bao2019 block 1 locality empty; corcoran2020 first-segment Xi'an institute (lit_h78);
University of California and University of Massachusetts campus blocks (D301); "Murry Hill" as printed; all fields
and notes free of street, building, postal, box and contact text.
