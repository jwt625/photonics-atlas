---
title: Fresh-context audit of the lit author-affiliation batch lit_h84 (29 papers)
date: 2026-12-02
mode: read-only on the batch (wrote only this record and scratchpad show dumps / page renders / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h84/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit bullets of 2026-12-01 included); DevLog-011 D352-D354, D361, D366, D368, D380, D410, D416, D426, D442, D742, D756, D779, D790, D826, D882, D886, D888; D249, D285, D288, D301 from DevLog-008; format from the lit_h81 audit
verdict: GO with F1-F2 (UC Santa Barbara campus form in huang2018b and guo2013, plus the two notes); 164 slots audited, 161 recorded + 3 no_header (marpaung2019, correct unreadable handling); 0 wrong fields; 9 imprecise rows (huang2018b 3, guo2013 6: whole-org UCSB form, guo2013 locality empty)
---

# Lit header batch audit: lit_h84 (2026-12-02)

## Scope

Batch lit_h84: 29 papers (Optica / OSA / SPIE / arXiv numbered or single blocks for 14, IEEE prose footnote
statements for 7 (hansryd2002, worhoff2009, morton2018, isaac2019, kazarinov1987, snyder2013a, guo2013), IEEE
"The author is with" single-author footnotes for 2 (miller2000a, kikuchi2015), Science footnote blocks for 2
(kippenberg2011 p.1, kippenberg2018 p.2), an APL Photonics cover page (zhang2019h), one grouped layout (rong2006),
one unreadable Nature Photonics review (marpaung2019)). 164 slots (`compare.csv`), 9 papers `slots_from_header`
(exactly the 9 papers.csv rows with `n_authors_meta` 0); 209 rows. Restricted corpus: this record names only
authors, orgs, units, cities and countries; no paper text is quoted and no contact, street, building, site, mail,
box or postal text is copied (such spans are named by type only, except the mail code that the batch already
holds in `skip_between`, D742).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h84 --corpus lit --codes <id> --pdf`
  (all 29; zhang2019h and kippenberg2018 also with `--pages 2`); output kept in the session scratchpad
  `h84_audit/show/` only. Page 1 of kippenberg2011 and the header of yariv2007 rendered with pdftoppm and looked at
  (renders deleted afterwards: they carry contact lines).
- Per slot: printed name vs the `show` author list (or the header order for the 9 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, skip_between, city,
  country); role; locator; notes; prose statements (subjects, verbs, was / is now / pronoun statements, also-with
  clauses, coverage).
- Committed lit batches grepped for each form question: A*STAR blocks (all other A*STAR blocks print the parent after
  the institute and drop it; org-first prints are recorded org + unit, lit_h24 jung2026 F3 / org round 6 YOFC);
  `skip_between` entries ("688", "HFT 4", "<postal box>", building names); City University of Hong Kong localities
  (Kowloon / HK 17 rows, Kowloon / CN 1, Hong Kong 6); UC campus forms (University of California + campus Santa
  Barbara 151 rows, all with locality Santa Barbara; whole "University of California Santa Barbara" 2 rows before
  this batch, lit_h05 chen2026a and lit_h76 dai2010, the latter kept whole because its department is printed after
  the org); Ghent University-imec dash forms (em-dash form "Ghent University—imec" 5 rows before, alias to
  org_ghent_university + org_imec); "The author is with" singular statements (lit_h46, h64, h72, h82, h83, h85 all
  `single` + `p.1 footnote`); blocks printed before the author line (lit_h13, h30, h36, h47, h52 unreadable);
  prose orgs with a leading "the" (dropped in prose for Tyndall, 18 rows).
- All 209 rows of `header_rows.csv` read by block: roles primary 164, additional 42, present address 3; basis printed
  147, prose 35, single 22, grouped 5; grade A 209; locators `p.1 header` 139, `p.1 footnote` 44, `p.2 header` 26;
  org match name 143, alias 46, ror 1, unmapped 19. `compare.csv`: 161 `recorded`, 3 `no_header` (marpaung2019);
  `order_differs` false on all 164 rows.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, "mail", 3+-digit numbers,
  street, strasse, road, avenue, blvd, drive, lane, suite, building, room, hall, box, P.O., cedex, phone, fax, park,
  postal, site, district, state, and every street, building, site, box, mail and postal token printed in this
  batch's blocks, searched by its printed spelling and not repeated here). Hits: the file comments; type words in
  notes ("street address(es)", "postal code(s)", "state(s)", "province", "district", "site name", "mail
  designation", "postal box", "mail code"); decision numbers (D352 etc.); "MC2" (Chalmers department name, part of
  the printed unit); "Park" (author Hyundai Park); "State" only inside org / unit names. The yariv2007 Caltech mail
  code appears only in its `skip_between` (verified, not in any derived file). No contact, URL, postal code,
  street, building, site, box or e-mail text anywhere else, notes included.
- Download stamps: kippenberg2011 page 1 carries a publisher download stamp; not recorded anywhere. Confirmed.
- Probes on scratch copies (`h84_audit/probes/probe.py` + `variants.py`, scratch `LIT_BASE`, `RunLog` redirected to
  `h84_audit/logs/`; 46 runs: 42 variants, the base dry run, the base write run and two fix write runs). Batch as
  written: 0 errors, 0 warnings; scratch write-run derived files byte-identical to the stamped `header_rows.csv`,
  `compare.csv`, `unmapped_orgs.csv`, `check_stamp.txt`. md5 of every repo batch file identical before and after the
  audit; `check_stamp.txt` matches `headers.yaml` (sha256 6913927c...). The only lit_h84 check logs in the repo
  `logs/` are the extractor's three (01:07-01:08); the count rose during the audit only through other streams'
  files (`merge_component_staging`, `lit_merge_*`).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | imprecise | wrong |
|---|---|---|---|---|---|---|
| lit_h84 | 29 / 29 | 164 | 155 | 3 (marpaung2019 #1-#3, unreadable) | 6 slots / 9 rows (huang2018b #1-#3; guo2013 #1-#4, #6, #7 org form + locality) | 0 |

- Papers ok 28, partial 0, unreadable 1 (marpaung2019: blocks printed before the author line in both layers);
  `slots_from_header` 9 (delhaye2008, steinmetz2008, hansryd2002, worhoff2009, miller2000a, he2011, yariv2007,
  kikuchi2015, snyder2013a); `author_list_differs` 0; explicit slots 0; order warnings 0; present addresses 3 rows
  (hansryd2002 P2, worhoff2009 P3, guo2013 P3); dropped markers 6 (shao2019 6 and 7, wang2020b 8, 9, 10, zhang2019h
  a; all contact lines); grouped papers 1; prose papers 7; unreadable authors 0; 9 unmapped org strings (19 rows).
- Per paper (slots / rows): chen2022f 10 / 10; guo2016c 4 / 4; delhaye2008 5 / 5; shao2019 11 / 14; huang2018b 3 / 3;
  wang2022e 8 / 35; rong2006 5 / 5; wang2020b 10 / 23; steinmetz2008 12 / 14; hansryd2002 5 / 8; worhoff2009 6 / 7;
  liu2020f 6 / 6; miller2000a 1 / 1; he2011 5 / 5; wang2011a 5 / 5; liang2021a 2 / 2; morton2018 2 / 2;
  isaac2019 5 / 5; yariv2007 2 / 2; kikuchi2015 1 / 1; zhang2019h 21 / 21; kazarinov1987 2 / 2; wang2022d 5 / 5;
  marpaung2019 3 / 0; snyder2013a 3 / 3; sysak2007 8 / 8; kippenberg2011 3 / 5; kippenberg2018 4 / 5; guo2013 7 / 8.
- Privacy findings: 0. Notes: 27 correct, 2 imprecise (huang2018b, guo2013: F1, F2).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (164) | 164 | 0 | 0 | 0 |
| markers (161 readable authors) | 161 | 3 (marpaung2019, paper unreadable) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (209 rows) | 200 | 0 | 9 (huang2018b 3 org form; guo2013 6 org form + empty locality: F1, F2) | 0 |
| roles (primary / additional / present address) | 209 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (29) | 27 | 0 | 2 (F1, F2) | 0 |

## Per-paper findings

- chen2022f (10; printed, letter markers): NUS ECE, Singapore, SG; block b prints A*STAR (with its expansion) first,
  then the Institute of Microelectronics, Singapore: org A*STAR + unit IME (see call 2); HUST School of Optical and
  Electronic Information + Wuhan National Laboratory for Optoelectronics (unit chain), Wuhan, CN; NTU Quantum
  Science and Engineering Centre, Singapore, SG. Danner's "a" and asterisk wrap to the next line in both layers
  (accepted). Name forms (Lennon Yao Ting Lee / Lennon Y. T. Lee, Ai-Qun Liu / A. Q. Liu, Aaron J. Danner / Aaron
  James Danner) matched by name. Asterisks = correspondence line. ok.
- guo2016c (4; printed single block with marker 1, D285, arXiv): Yale EE, New Haven, US. ok.
- delhaye2008 (5; single, arXiv, slots from header): MPQ, Garching, DE (detached umlaut folded). Asterisk =
  electronic-address line ("corresponding author" in the note, as h81 O6). ok.
- shao2019 (11; printed, capitals): Harvard SEAS, Cambridge, US; Caltech Division of Physics, Mathematics and
  Astronomy + AQT, Pasadena, US; UT Austin Physics, Austin, US (whole-org form, as 2 earlier rows; maps by alias);
  CityU EE & State Key Lab of THz and Millimeter Waves, Kowloon, HK ("Kowloon, Hong Kong, China": first place
  Kowloon, D288; HK per D249; 17 earlier rows use the same pair); HyperLight Corporation, Cambridge, US. Markers 6
  and 7 are the two masked contact lines (SH3: dropping 6 gives 2 errors). LONČAR with the detached caron (D282). ok.
- huang2018b (3; single, capitals): the block prints the department, then "University of California Santa Barbara"
  (no comma), then the city Santa Barbara, state, postal code, USA. Recorded as the whole org string; the note calls
  it "as earlier batches". The two earlier whole-org rows do not support it here: dai2010 (lit_h76) was kept whole
  only because its department is printed after the org; isichenko2023a (lit_h81) has this exact layout and was
  confirmed as org University of California + campus Santa Barbara (D301 / D756), as are all 151 other UCSB rows.
  HU1 (campus split) 0 errors; rows still map to org_ucsb: F1. Otherwise ok.
- wang2022e (8; printed, capitals): USTC Hefei National Research Center + School of Physical Sciences, Hefei, CN;
  block 2 Jinan Institute of Quantum Technology + structured more_orgs USTC with the CAS Center as unit, Jinan, CN
  (same form as 3 earlier rows, lit_372 audit); block 3 Hefei National Laboratory + more_orgs USTC, Hefei, CN (two-org
  form of h04 / h10 / h23, DevLog-011 open list after D449). Pan's trailing comma after "1,3" accepted. WE1 (Pan with 2) 2 errors.
  ok.
- rong2006 (5; grouped): G1 four authors above Intel Corporation, a street with a site code, Santa Clara and a state,
  no country: country "" (RO2 US 2 errors); G2 Cohen above Intel Corporation, a site name, Jerusalem, Israel: IL.
  RO1 (Cohen on G1) 3 errors. Paniccia / Cohen list forms with middle initials matched by name. ok.
- wang2020b (10; printed, capitals): SIOM, CAS (org with parent CAS as printed in the institute's name, same string as
  9 earlier rows) with the State Key Laboratory + CAS Center unit chain, Shanghai, CN; ECNU XXL + School of Physics
  and Materials Science, Shanghai, CN; UCAS Center of Materials Science and Optoelectronics Engineering, Beijing, CN;
  ShanghaiTech SPST, Shanghai, CN; University of Victoria ECE, Victoria, CA; Shanxi University, Taiyuan, CN;
  Shandong Normal University, Jinan, CN. Markers 8, 9, 10 = contact lines (WB1: Cheng without 10 gives 2 errors, the
  D886 last-author check). Tao Lu / list Tao Lű matched. ok.
- steinmetz2008 (12; printed, arXiv, slots from header): MPQ Garching DE; Menlo Systems Martinsried DE; ESO Garching
  DE; Swinburne Centre for Astrophysics and Supercomputing: the block prints a mail designation, a postal box and
  "Victoria" with a postcode, then Australia; Victoria is the state, so locality "" (D288) and AU are right (ST1
  locality Victoria 0 errors: review-only). The mail / box span lies after the org, so no `skip_between` is needed;
  KIS Freiburg DE. Udem's asterisk = correspondence line. ok.
- hansryd2002 (5; prose, slots from header): P1 Hansryd "was with" Chalmers, Photonics Laboratory, Department of
  Microelectronics MC2, Göteborg, SE (unit printed after the org: contiguous chain); P2 "He is now with" CENiX Inc.,
  Allentown, US (present address; HA1 as affiliation 2 errors); P3 Andrekson Chalmers + P4 clause "and also with"
  CENiX, Allentown, US; P5 Westlund and Hedekvist Chalmers; P6 Li Chalmers + P7 clause Ericsson Telecom AB,
  Stockholm, SE (HA2 Li without P7 3 errors). ok.
- worhoff2009 (6; prose, slots from header): P1 five authors University of Twente IOMS + MESA+ (unit chain), Enschede,
  NL; P2 Blauwendraat "was with" the same; P3 "He is now with" OTB Solar, Eindhoven, NL (WO1 as affiliation 2
  errors). ok.
- liu2020f (6; printed single block with marker 1): SJTU State Key Laboratory + School of Physics and Astronomy,
  Shanghai, CN. Full-width asterisks = equal contribution, reference marks = correspondence (symbols, no entries).
  Yi'an / Yian matched. ok.
- miller2000a (1; single, footnote, slots from header): "The author is with" Ginzton Laboratory, Stanford University,
  Stanford, then a state, postal code and USA: US. Prose form fails (MI1: subject not named, 2 errors); `single` +
  `p.1 footnote` is the lit_h46 / h64 / h72 / h82 / h83 form. ok.
- he2011 (5; single, slots from header): WUSTL Department of Electrical and Systems Engineering; after the org only a
  state abbreviation, postal code and USA: locality "" (D288; HE1 St. Louis 0 errors is the known city-inside-org
  gap, as BE1 in lit_h81), US. Asterisk = contact line. ok.
- wang2011a (5; single): UCL EEE, London, GB ("UK" printed; postal code not recorded). Alwyn Seeds / Alwyn J. Seeds
  matched. ok.
- liang2021a (2; printed, footnote blocks): Hewlett Packard Labs (unit) + Hewlett Packard Enterprise, San Jose, US;
  University of California + campus Santa Barbara, ECE, Santa Barbara, US. ok.
- morton2018 (2; prose): "The authors are with" Morton Photonics Inc., West Friendship, then a state, postal code
  and USA: US. Paul A. Morton / Paul Adrian Morton matched. ok.
- isaac2019 (5; prose): P1 Isaac and Coldren UCSB Materials Department; P2 Song, Pinna, Klamkin UCSB ECE; the
  statements print "University of California, Santa Barbara, CA ... USA": org + campus, locality Santa Barbara, US.
  ok.
- yariv2007 (2; single, slots from header): Department of Applied Physics, a Caltech mail code, California Institute
  of Technology, Pasadena, a state and postal code, no country (render confirms): country "" (YA2 US 2 errors);
  mail code in `skip_between` (call 1). ok.
- kikuchi2015 (1; single, footnote, slots from header): "The author is with" the Department of Electrical Engineering
  and Information Systems (hyphenated across a line), University of Tokyo, Tokyo, Japan: JP. ok.
- zhang2019h (21; printed, cover page): page 1 is the AIP cover with an unmarked name list; page 2 prints the marked
  author line and four blocks: Ghent University—imec (em dash as printed; maps by alias to Ghent University + imec),
  Ghent, BE; imec, Heverlee, BE; Tyndall National Institute (UCC parent not copied, D442 / D790), Cork, IE;
  X-Celeprint Limited, Cork, IE. Streets and postal codes not recorded. Zhang's "a)" = the masked contact line (ZH4
  2 errors). Locators `p.2 header` required (ZH2 none 50 errors; ZH3 `p.2 affiliations` 42 errors). ZH5 (Trindade on
  3) 3 errors. Gunther / Günther, Geert / Geert I., Agnieszka / Agnieszka M., James O'Callaghan / James R.,
  Emanuele / E. Pelucchi matched by name. ok.
- kazarinov1987 (2; prose, 1987 scan): the text layer prints the first name in the author line and "AND CHARLES H.
  HENRY" after the footnote; "The authors are with" AT&T Bell Laboratories, Murray Hill, a state and postal code, no
  country: country "" (KZ2 US 2 errors); KZ1 (Henry without P1) 3 errors. ok.
- wang2022d (5; printed, capitals): University of California + campus Santa Barbara ECE, Santa Barbara, US; U.S. Army
  Research Laboratory, Adelphi, US (maps by alias to the DEVCOM ARL id). Mark W. Harrington / Mark Harrington matched.
  ok.
- marpaung2019 (3; unreadable): Nature Photonics review; the text layer and the PDF layer both print the three marked
  blocks (a page-1 footnote) before the title and author line. MA1 (full readable record) 6 errors (every block "not
  printed after the author line"). Unreadable is the only passing record, as lit_h13 / h30 / h36 / h47 / h52. The
  note's "Printed (not recorded)" values match the print (Twente LPNO group chain + MESA+, Enschede, NL; Ottawa EECS,
  Ottawa, CA; UPV ITEAM, Valencia, ES); no address in it. ok.
- snyder2013a (3; prose, slots from header): "The authors are with" the Tyndall National Institute, University College
  Cork, a site name, Cork, Ireland: org Tyndall (leading "the" dropped as in the 18 earlier prose Tyndall rows; UCC
  parent not copied), Cork, IE. SN1 (O'Brien without P1) 3 errors. ok.
- sysak2007 (8; printed): Intel Corporation, a street and site code, Santa Clara, state, USA: US; UCSB "Electrical and
  Computer Engineering" (no "Department" printed) as org + campus, Santa Barbara, US; Intel Corporation, a site name,
  Jerusalem, IL. SY1 (Raday on 1) 2 errors. ok.
- kippenberg2011 (3; printed, Science footnote): both text layers print block 1 without word spaces; the page render
  prints "Swiss Federal Institute of Technology Lausanne (EPFL)" with spaces, recorded so (checker folds spaces).
  Block 3 printed (render confirmed) "Max Planck Institut für Quantentoptik"; the misspelling is kept and the correct
  spelling fails (K11 2 errors); unmapped until the org round adds the alias. Menlo Systems, Martinsried, DE; NIST,
  Boulder, US. K12 (Holzwarth without 3) 2 errors. ok.
- kippenberg2018 (4; printed, Science review): page 1 is the review summary with an unmarked author line; page 2
  prints the marked author line and, at its foot, five blocks: EPFL Institute of Physics, Lausanne, CH; Columbia
  APAM and Columbia EE, each printed with only "NY", a postal code and USA (state only: locality "", D288; KP1 NY 0
  errors, review-only), US; Lomonosov MSU Faculty of Physics, Moscow, RU; Russian Quantum Center, Moscow, RU.
  Locators: KP2 (block 1 without locator) 8 errors, KP3 (`p.1 footnote`) 18 errors: `p.2 header` (D366) is required.
  ok.
- guo2013 (7; prose): P1 five authors "are with" the Department of ECE, "University of California Santa Barbara"
  (no comma), then the state, postal code and USA; P2 Althouse "was with" the same; P3 "He is now with" Innovative
  Micro Technology, Goleta, US (present address; GO1 as affiliation 2 errors); P4 Ambrosius TU/e Department of EE,
  Eindhoven, NL. P1 / P2 are recorded as the whole org with locality "". The print differs from isaac2019 and
  sysak2007 in this batch ("University of California, Santa Barbara, CA ...", recorded org + campus with locality
  Santa Barbara) only by the missing comma; all 152 UCSB campus rows carry locality Santa Barbara, including the
  IEEE forms that print the place once. GU1 (campus split + locality Santa Barbara) 0 errors, GU2 (split, locality
  "") 0 errors: F2 (GU1 form). The lit_h81 behroozpour2017 form (locality "") applied to "at Berkeley" with no state
  after it, which is not this layout. Coldren / L.A. Coldren matched. Rows otherwise ok.

## Extractor calls (verified)

1. yariv2007 Caltech mail code in `skip_between`: confirmed. The code is an internal mail-routing code printed
   between the department and the institute, the same kind as the TU Berlin secretariat code "HFT 4" (D742, koos2007)
   and the NIST division number "688" (D826, papp2014), not a building number or street (the D426 G6 / D779 levy2011
   cases that force `partial`). Without it the unit and org are not contiguous (YA1 2 errors); the paper is complete
   and as printed, so `ok` is right (D742 F1: `partial` only when the skipped span holds a printed unit). The value
   stays only in `headers.yaml` (not in any derived file). YA4 (no unit, no skip) also passes but drops the printed
   department. Spacing variant YA3 passes (normalized). D742 owner-list item (verbatim vs a D410-style placeholder)
   now covers three entries.
2. chen2022f A*STAR first, then the Institute of Microelectronics: org A*STAR + unit IME confirmed as the only passing
   record (IM1 IME alone, IM2 IME in `more_orgs`, IM3 IME as org with A*STAR as unit: 2 errors each, the block must
   start with its first printed field). Same "org first, unit second" handling as lit_h24 jung2026 (F3) and the
   org-round-6 YOFC rows. The note's "parent-first precedent" names no decision (O2). Consequence: the 4 rows map to
   `org_astar`, not `org_astar_ime` (O2).
3. Empty localities: he2011 (city only inside the org name; state abbreviation after it), steinmetz2008 block 4 (only
   the state Victoria), kippenberg2018 blocks 2 / 3 (only NY): confirmed (D288; HE1 / ST1 / KP1 pass only through the
   known review-only gaps). guo2013 P1 / P2: not confirmed (F2).
4. kippenberg2011 block 1 recorded with word spaces (render prints them; text layers glue them) and block 3
   misspelling kept: confirmed (K11). shao2019 locality Kowloon with HK: confirmed (17-row precedent; SH1 Hong Kong and
   SH2 CN both pass, review-only). zhang2019h "Ghent University—imec" as printed (em dash): confirmed (D416 (5); ZH1
   ASCII hyphen also passes; the printed em dash is right and maps by alias).
5. marpaung2019 unreadable: confirmed (MA1 6 errors; blocks before the author line in both layers). miller2000a /
   kikuchi2015 `single` + `p.1 footnote`: confirmed (MI1 prose 2 errors; MI2 / KK1 without the locator also pass, so
   the locator is review-only but correct). zhang2019h / kippenberg2018 `p.2 header`: confirmed (ZH2, ZH3, KP2, KP3).
6. Present addresses hansryd2002 P2, worhoff2009 P3, guo2013 P3 (pronoun "now with" statements): confirmed (HA1, WO1,
   GO1). Also-with clauses hansryd2002 P4 / P7: confirmed (HA2).
7. rong2006 grouped G1 / G2 with country "" for G1: confirmed (RO1, RO2).
8. No street, building, site, mail designation, postal code, P.O. box or e-mail text anywhere in the batch, notes
   included, except the yariv2007 mail code in `skip_between` under the D742 ruling; download stamp not recorded.
   Confirmed.

## Fixes (exact YAML edits)

All in `data/_staging/people/lit_headers/lit_h84/headers.yaml`.

F1 (huang2018b, D301 / D756 campus form; same layout as lit_h81 isichenko2023a: department first, then the org
without a comma, then the city). Line 74, replace

```
    - {marker: "", basis: single, org: "University of California Santa Barbara", unit: "Department of Electrical and Computer Engineering", locality: "Santa Barbara", country: "US"}
```

with

```
    - {marker: "", basis: single, org: "University of California", campus: "Santa Barbara", unit: "Department of Electrical and Computer Engineering", locality: "Santa Barbara", country: "US"}
```

and in the note on line 72 replace

```
the block prints University of California Santa Barbara without a comma (kept as printed, as earlier batches)
```

with

```
the block prints University of California Santa Barbara without a comma, the department before it and the city after it (org University of California, campus Santa Barbara, D301, lit_h81 isichenko2023a form)
```

F2 (guo2013 P1 / P2, D301 campus form and locality as in isaac2019 / sysak2007 of this batch and all 152 UCSB campus
rows; the place is followed by the state, so it is the printed city). Lines 409-410, replace

```
    - {marker: "P1", basis: prose, org: "University of California Santa Barbara", unit: "Department of Electrical and Computer Engineering", locality: "", country: "US", locator: "p.1 footnote"}
    - {marker: "P2", basis: prose, org: "University of California Santa Barbara", unit: "Department of Electrical and Computer Engineering", locality: "", country: "US", locator: "p.1 footnote"}
```

with

```
    - {marker: "P1", basis: prose, org: "University of California", campus: "Santa Barbara", unit: "Department of Electrical and Computer Engineering", locality: "Santa Barbara", country: "US", locator: "p.1 footnote"}
    - {marker: "P2", basis: prose, org: "University of California", campus: "Santa Barbara", unit: "Department of Electrical and Computer Engineering", locality: "Santa Barbara", country: "US", locator: "p.1 footnote"}
```

and in the note on line 407 replace

```
statements 1 and 2 print University of California Santa Barbara without a comma and no city outside the organization name (locality empty)
```

with

```
statements 1 and 2 print University of California Santa Barbara without a comma, followed by the state (org University of California, campus Santa Barbara, locality Santa Barbara, D301, as isaac2019 and sysak2007 in this batch)
```

Probes of the batch with the fixes applied (write runs on scratch copies): F1 (FIX1_W) 0 errors, 0 warnings, the only
derived change is the org string of the 3 huang2018b rows ("University of California, Santa Barbara"); F1 + F2
(FIX12_W) 0 / 0, plus the org string and locality Santa Barbara on the 6 guo2013 UCSB rows. Rows 209 unchanged;
all 9 rows still map to `org_ucsb` (name); `compare.csv` and `unmapped_orgs.csv` byte-identical. After applying,
re-run `uv run python scripts/ofc_headers.py check lit_h84 --corpus lit`.

No other fix: no slot, marker, role, locator or other block field or note is wrong.

## Observations (no YAML change)

- O1 Known checker gaps reconfirmed: a city inside the org passes as locality (HE1, GU3); a state recorded as
  locality passes (ST1, KP1); the D301 campus split is review-only (HU1, GU1, GU2 all pass), which is how the whole
  UCSB form passed the extractor's check; footnote locators are review-only (MI2, KK1).
- O2 chen2022f: the note's "parent-first precedent" cites no decision; the closest are lit_h24 jung2026 F3 and org
  round 6 (org first, unit second). The org-first form maps the IME rows to the parent `org_astar` although the
  registry has `org_astar_ime` (alias "Institute of Microelectronics"). Owner / org-round question: map an A*STAR
  org + IME unit to `org_astar_ime` (unit-aware alias), or accept the parent id. Optional note wording N1: replace
  "parent-first precedent" with "org printed first, institute as unit, as lit_h24 jung2026".
- O3 D742 owner-list item (verbatim mail / secretariat / division codes in `skip_between` vs a D410-style
  placeholder) now has three entries: koos2007 "HFT 4", papp2014 "688", yariv2007 Caltech mail code.
- O4 `show` contact masking leaves a domain fragment of a line-wrapped contact address in guo2013 (as h81 O4).
  Scratchpad only.
- O5 The two remaining whole-string UCSB rows before this batch: lit_h05 chen2026a (layout not re-read here) and
  lit_h76 dai2010 (kept whole for contiguity, department after the org). chen2026a is a normalization candidate if
  its department is printed before the org.

## Lists for the coordinator

- Re-record list: none (no partial papers; marpaung2019 stays unreadable until the checker can read blocks printed
  before the author line; values in its note).
- D426 review list: none (no explicit slots).
- Org round (9 unmapped strings, 19 rows; unchanged by F1-F2): CENiX Inc.; Ericsson Telecom AB; European Southern
  Observatory (4 rows); Innovative Micro Technology; Kiepenheuer-Institut für Sonnenphysik (2); Max Planck Institut
  für Quantentoptik (2, misspelled as printed: alias to the MPQ id); OTB Solar; University of Victoria (ECE);
  Washington University in St. Louis (5). Plus O2 (A*STAR + IME unit).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE / BASE_W | none | 0 errors, 0 warnings, 209 rows, 9 unmapped; derived files identical | batch as written |
| YA1 / YA2 / YA3 / YA4 | yariv2007 no skip_between / US / code with space / org only | 2 / 2 / 0 / 0 errors | skip required for the full record; country verified |
| IM1 / IM2 / IM3 | chen2022f IME alone / IME in more_orgs / IME org with A*STAR unit | 2 / 2 / 2 errors | extractor's org + unit is the only passing record |
| HE1 / ST1 / KP1 | he2011 St. Louis / steinmetz2008 Victoria / kippenberg2018 NY | 0 / 0 / 0 errors | review-only gaps; "" is the D288 value |
| HU1 / GU1 / GU2 / GU3 | huang2018b split / guo2013 split + Santa Barbara / split + "" / whole + Santa Barbara | 0 / 0 / 0 / 0 errors | campus form review-only (F1, F2) |
| K11 | kippenberg2011 corrected MPQ spelling | 2 errors | misspelling as printed required |
| SH1 / SH2 / ZH1 | shao2019 Hong Kong / CN / zhang2019h ASCII hyphen | 0 / 0 / 0 errors | review-only; batch values right |
| MA1 | marpaung2019 full readable record | 6 errors | unreadable required |
| MI1 / MI2 / KK1 | miller2000a prose / no locator / kikuchi2015 no locator | 2 / 0 / 0 errors | singular subject not read; locator review-only |
| ZH2 / ZH3 / KP2 / KP3 | page-2 locators removed / `p.2 affiliations` / one removed / `p.1 footnote` | 50 / 42 / 8 / 18 errors | `p.2 header` required |
| SH3 / WB1 / ZH4 | contact markers 6 / 10 / a not dropped | 2 / 2 / 2 errors | dropped markers verified |
| HA1 / WO1 / GO1 | present addresses as affiliation | 2 / 2 / 2 errors | cues verified |
| HA2 / KZ1 / SN1 | Li without P7 / Henry without P1 / O'Brien without P1 | 3 / 3 / 3 errors | prose coverage verified |
| RO1 / RO2 | Cohen on G1 / G1 US | 3 / 2 errors | grouping and empty country verified |
| KZ2 | kazarinov1987 US | 2 errors | empty country verified |
| WE1 / K12 / SY1 / ZH5 | Pan with 2 / Holzwarth without 3 / Raday on 1 / Trindade on 3 | 2 / 2 / 2 / 3 errors | markers verified |
| FIX1_W / FIX12_W | F1 / F1 + F2 | 0 errors, 0 warnings each | only the derived changes listed under Fixes |
