---
title: Fresh-context audit of the lit author-affiliation batch lit_h119 (25 papers)
date: 2026-12-11
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders and probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h119/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011 D285, D287, D301, D352, D354, D360, D361, D366, D369, D1087, D1195; format from the lit_h114 audit
verdict: GO after F1 (soole1996 author 1 verifies in the PDF layer: +1 row) and F2 (dragone1991 note wording); N1 optional (jinguji1996a note wording); 141 slots audited, 132 recorded, 9 no_header (8 correct, 1 to record by F1); 146 rows; 0 wrong rows; 0 privacy findings
---

# Lit header batch audit: lit_h119 (2026-12-11)

## Scope

Batch lit_h119: 25 papers (22 ok, 3 partial: shani1991, soldano1994, soole1996; 12 `slots_from_header`: heismann1992,
shani1991, lentine2015, soldano1994, jinguji1996a, nishi1993, soref1998, mukherjee2000, dragone1991, soole1996,
hryniewicz2000, takada2002). 141 slots in compare.csv, 141 YAML author entries (shin2018 Ho-Kyu Kang slot 0), 52
blocks, 146 rows in header_rows.csv. Restricted corpus: this record names only authors, orgs, units, cities and
countries; no contact, street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h119 --corpus lit --codes <id>`
  with and without `--pdf` (50 dumps, scratchpad `h119_audit/show/`). Page 1 of the nine scan papers (shani1991,
  soldano1994, soole1996, dragone1991, jinguji1996a, mukherjee2000, wiesmann2000, takada2002, heismann1992)
  rendered with pdftoppm at 150 dpi (scratchpad `h119_audit/render/`); footnote areas of shani1991, soldano1994,
  soole1996, dragone1991, takada2002, heismann1992 and jinguji1996a read on the render.
- Per slot: printed name vs the author line and the `show` author list (or the header order for the 12 header-slot
  papers); markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role; locator;
  note. Contact markers of khan2020 (a), pan2019 (2, 3) confirmed on the contact lines by their first characters only.
- Checker logic read where a call depends on it: `_prose_checks` (anchor, `continued` fallback, subject split),
  `_subject`, `compatible`, and the layer rule (a paper passes when the PDF layer has no error, line 1574).
- Committed batches grepped for each form question: Harbin Institute of Technology with Shenzhen as locality (4
  earlier blocks, no campus); Wuhan National Laboratory for Optoelectronics blocks (6 earlier printed blocks with
  Huazhong as org and WNLO as unit, identical to pan2019); the NIST present-address block with a structured
  University of Maryland more_orgs (lit_h09, same form as elkus2019); Laboratory for Physical Sciences as a unit of
  the University of Maryland, College Park (lit_h86); Shanghai Jiao Tong University unit chains (10 earlier); IBM
  Zurich forms (registry aliases "IBM Research Europe, Zurich" one-string printed variant, "IBM Research GmbH" +
  unit Zurich Research Laboratory mapped brand-level); single-author "The author is with" statements (lit_h104
  moller2001 and 9 other batches); OCR-garbled block kept with unreadable authors (lit_h50 adar1994); Hanscom /
  Wright-Patterson AFB as locality.
- Address / contact scan of headers.yaml and every derived file (3+-digit tokens, contact sign, URL, street / road /
  avenue / strasse / box / P.O. / zip / tel / fax / room / suite / building / campus / mail / phone / mail stop, and
  the printed street words of the 25 headers). Hits: years and decision ids in notes and source ids; the type words
  "street address", "box number", "mail stop", "phone", "campus" (lit_h114 / lit_h02 wording). No street, building,
  postal code, P.O. box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h119_audit/tools/probe.py`, string replacements on a copy, scratch `LIT_BASE`, `RunLog`
  to `h119_audit/logs/`). BASE: 0 errors, 1 warning (wiesmann2000 explicit slot); header_rows.csv, compare.csv,
  unmapped_orgs.csv and check_stamp.txt byte-identical to the batch; check_stamp matches headers.yaml (sha256
  c237fa73...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41. md5 of every batch file identical
  before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h119 | 25 / 25 | 141 (+1 slot 0) | 132 recorded + 8 correct no_header | 8 no_header (shani1991 #2-#5, soldano1994 #3, soole1996 #9 #10, shin2018 #10 Hyoungku Kang) | 1 (soole1996 #1, F1) | 2 notes (F2, N1) | 0 |

- Papers ok 22, partial 3 (shani1991, soldano1994, soole1996), unreadable 0. After F1 soole1996 stays partial
  (authors 9 and 10).
- Rows: primary 132, additional 8, present address 6; basis printed 60, prose 46, single 40; grade A 146; locator
  `p.1 header` 98, `p.1 footnote` 48; org match name 97, alias 18, unmapped 31 (10 strings).
- compare.csv: 132 `recorded`, 9 `no_header`, `order_differs` false on all.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (141 + 1 slot 0) | 142 | 0 | 0 | 0 |
| markers (incl. dropped, unreadable flags) | 141 | 1 (soole1996 #1 unreadable flag not required, F1) | 0 | 0 |
| header position / order | 25 papers | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (52 blocks) | 52 | 0 | 0 | 0 |
| roles (146 rows) | 146 | 0 | 0 | 0 |
| locators (52 blocks) | 52 | 0 | 0 | 0 |
| notes (25) | 21 | 0 | 3 (soole1996 with F1, dragone1991 F2, jinguji1996a N1) | 0 |

## Findings per paper

- xu2022b (5): capitals; markers 1, 1, 1, 2, 1-*; Harbin Institute of Technology, Department of Electronic and
  Information Engineering / Department of Science, Shenzhen, CN (Shenzhen as locality without campus, 4 earlier
  blocks). ok.
- shainline2017 (4): single unmarked block NIST, Boulder, US; asterisk on Shainline (corresponding). "Sonia M.
  Buckley" auto-matched to "Sonia Mary Buckley". ok.
- chen2020d (12): markers verified on the PDF layer (Wang 2-*, Dai 1-3); blocks 1-4 as printed (block 3 laboratory
  and research institute one unit chain of Ningbo University; block 4 department and Cyrus Tang center one unit of
  Zhejiang University). WEI LIANG and YAN LI auto-matched to "Wei Ge Liang" and "Yan Jun Li" (dropped middle given
  name, D247). ok.
- heismann1992 (2; header slots): render "The authors are with AT&T Bell Laboratories, Holmdel, NJ"; no country
  printed (OCR reads the state as NI); P1, country empty. ok.
- hammond2022a (6): Oskooi 2, 3; block 3 cue "now at" (present address; probe HA1 as affiliation: 2 errors); X, the
  Moonshot Factory, Mountain View; Simpetus, LLC, San Francisco; MIT Department of Mathematics, Cambridge; Georgia
  Tech School of ECE, Atlanta. ok.
- zhang2017h (6): all authors 1, 2; HE XIN (family name first, list Xin He) explicit slot 3; probe ZH1 (no slot): 0
  errors, the slot is redundant but agrees with the automatic match (O4). ok.
- khan2020 (6): single unmarked block NIST, Boulder, US; the 1 on every author dropped (D285); a = contact line
  (dropped, confirmed). ok.
- shin2018 (10 + slot 0): single unmarked block Samsung Electronics, unit Advanced Technology Development Team,
  Semiconductor R&D Center, Hwaseong-si, KR. YONGWHAK SHIN auto-matched to "Y. H. Shin" (D369 joined given name),
  JUNGHO CHA to "Jung-Ho Cha". HO-KYU KANG vs list "Hyoungku Kang": different given name (Ho-Kyu vs Hyoungku), slot
  0 + `author_list_differs` is the D287 / D369 form (probe SHN2 without slot: 1 error; SHN1 slot 10: 0 errors, the
  explicit-slot check does not enforce D287, as lit_h114 O3). Slot 10 no_header is correct. ok.
- shani1991 (5; header slots; partial): render: "Y. Shani was with AT&T Bell Laboratories, Murray Hill, NJ. He is
  now with General Microwave Israel, Jerusalem, Israel. C. H. Henry, R. C. Kistler, R. F. Kazarinov, and K. J.
  Orlowsky are with AT&T Bell Laboratories, Murray Hill, NJ." Both text layers move the log-number line and the
  present-address sentence between "are" and "with". P1 (was with, country empty) and P2 (present address, IL,
  locality empty: both layers read the city as "JeNSakm"; probe SH4 Jerusalem: 2 errors) as recorded. Recording the
  authors 2-5 statement is not possible: probes SH1 (P3 with `continued: "with AT&T Bell Laboratories"`), SH2
  (`continued: "AT&T Bell Laboratories"`), SH3 (no `continued`) all fail on "'<names> is / are with' + first field
  not printed" in both layers (the verb anchor needs "are with" contiguous; the `continued` fallback also needs the
  verb anchor). Authors 2-5 unreadable with no rows is the only passing form; the note gives the printed values.
  ok (re-record list, O2).
- pan2019 (4): one marked block; Huazhong University of Science and Technology with unit Wuhan National Laboratory
  for Optoelectronics (6 earlier identical blocks); Zeng 1 + 3 dropped, Xia 1 + 2 dropped (contact lines,
  confirmed). ok.
- elkus2019 (7): Elkus 1-*; Rao 2, 3; Velev 1, 4 ("Vesselin G. Velev" auto). Block 3 "Currently with" NIST, unit
  "the Microsystems and Nanotechnology Division, Physical Measurement Laboratory" (leading article as printed),
  Gaithersburg, US, plus the University of Maryland with its own place College Park, US as a structured more_orgs
  (no campus field in more_orgs; lit_h09 identical form). Block 4 "Currently with" Elenion Technologies, New York,
  US (probe EL1 as affiliation: 2 errors). ok.
- lentine2015 (14; header slots): single unmarked block Sandia National Labs, Albuquerque, no country printed
  (country empty). ok.
- soldano1994 (6; header slots; partial): render confirms "M. K. Smit" in the statement 1 subject; both text layers
  read "M. K. S i t". Probe SO1 (Smit readable): 2 errors (not named in the subject), so `unreadable: true` with P1
  is required; carrying P1 keeps the statement consistent (SO2 without P1 also passes; the recorded form follows the
  contract). P1 Delft University of Technology, unit chain Faculty of Electrical Engineering, Laboratory of
  Telecommunication and Remote Sensing Technology, Delft, NL; P2 Royal PTT Nederland N.V., unit PTT Research,
  Leidschendam (hyphenated across a line), NL; P3 Delft University of Technology, Faculty of Applied Physics,
  Research Group for Optics, no city, NL. ok.
- xia2001 (7): two statements: P1 Princeton University with the department and POEM center as one unit chain,
  Princeton, US; P2 ASIP Inc., Somerset, US. List forms "J.K. Thomson", "Pavel Studenkov", "W. Lin" auto-matched.
  ok.
- jinguji1996a (1; header slots): "The author is with the NTT Opto-Electronics Laboratories, Ibaraki-ken, Japan";
  `single` with `p.1 footnote` (probe JI1 as prose P1: 2 errors, "The author" is not read as naming the author;
  moller2001 precedent). Prefecture only, locality empty, JP. The note says the country follows "an interleaved
  publisher-item line": true of both text layers, the render prints it directly after the prefecture (N1). ok.
- nishi1993 (3; header slots): "The authors are with Fujitsu Laboratories Ltd., Kawasaki, Japan": P1 for all. ok.
- soref1998 (2; header slots): P1 Air Force Research Laboratory, unit Sensors Directorate, Hanscom AFB, US (AFB
  place as locality, lit_h36 / lit_h117 precedent); P2 MIT, unit The Research Laboratory of Electronics, Cambridge,
  US; P3 pronoun statement "He is also with" the Department of Electrical Engineering, University of Maryland,
  College Park as campus (D301), US. Little P2, P3. ok.
- wiesmann2000 (5): four statements; P1 / P4 Swiss Federal Institute of Technology (ETH) with Electronics
  Laboratory / Laboratory for Electromagnetic Fields and Microwave Electronics, Zurich, CH; P2 Paul Scherrer
  Institute, Laboratory for Micro- and Nanotechnology, Villigen-PSI, CH; P3 "IBM Research, Zurich Research
  Laboratory", Rüschlikon, CH (Germann, Bona). The one-org form keeps the Zurich site in the string (registry alias
  precedent "IBM Research Europe, Zurich" as one printed variant); the alternative org "IBM Research" + unit "Zurich
  Research Laboratory" also passes (probe WI1) but maps brand-level to org_ibm, so the recorded form is the better
  one (O6). D. Erni explicit slot 4 (list OCR "D. Emi"; plain misspelling, initials agree, D287; probe WE1 without
  slot: 2 errors). "C. David" auto-matched to "Christian Dávid". ok.
- mukherjee2000 (1; header slots): "The author is with the Department of Computer Science, University of
  California, Davis"; `single`, `p.1 footnote`, campus Davis (D301), locality Davis, US (probe MU1 as prose: 2
  errors). ok.
- dragone1991 (3; header slots): page 1 opens with the end of the previous letter (references); the author line and
  footnotes of this letter follow; "AT&T Bell Laboratories" occurs only in this letter's two statements, so no
  statement of the previous letter can be matched. Render: "C. Dragone and C. A. Edwards are with AT&T Bell
  Laboratories, Crawford Hill Laboratories, Holmdel, NJ." printed whole; both text layers place statement 2 and the
  log-number line between "Laboratories," and "Crawford Hill Laboratories, Holmdel". P1 with `continued: "Crawford
  Hill Laboratories"` is verified on the right statement and continuation: probe DR3 (no continuation) fails on
  Holmdel, DR4 (locality Murray Hill, the Kistler statement's city) fails on P1. Recording the unit fails (DR1, DR2:
  10 errors): with the unit set, the block is not anchored at "are with" + unit, the `continued` fallback anchors P1
  at its verb and P2 then lands on the Dragone statement (subject names Dragone / Edwards, Murray Hill not in the
  window). Unit not recorded is the only passing form; the note says so. The note's "statement 1 is split by
  statement 2 and the log-number line" describes the text layers, not the print (F2). P2 Kistler, Murray Hill;
  both countries empty (none printed). ok.
- soole1996 (10; header slots; partial): render: "... and NSF. J. B. D. Soole, ... and M. A. Koza are with
  Bellcore, ..., Red Bank, NJ, USA. C. Youtsey and I. Adesida are with CCSM, Beckmann Institute, and Department of
  Electrical and Computer Engineering, University of Illinois, Urbana, IL, USA." Author 1: the text.md layer runs
  "NSF" into the first subject name (no period), but the PDF layer separates the funding sentence from the statement
  by a blank line (a subject cut, D366), and the checker accepts a paper whose PDF layer passes. Probe SL4 (Soole
  readable, P1): 0 errors, subject "J B D Soole" on the PDF layer, +1 row (Bellcore, Red Bank, US). The flag is not
  required and loses a printed, verifiable affiliation: F1. Authors 9 and 10: P2 kept with the OCR spelling
  "Electncal" (both layers) and the two authors unreadable, lit_h50 adar1994 form; probe SL1 (9, 10 readable): 0
  errors, but the rows would carry the OCR-garbled unit, so the extractor's choice stands (O3). Probe SL3 (render
  spelling "Electrical"): 4 errors; SL2 (unit truncated to "CCSM, Beckmann Institute"): 3 errors. P2 University of
  Illinois with campus Urbana (D301). ok after F1.
- hryniewicz2000 (5; header slots): "The authors are with the Laboratory for Physical Sciences and the Department of
  Electrical and Computer Engineering, University of Maryland, College Park": P1 org University of Maryland, campus
  College Park, unit as printed (lit_h86 records the Laboratory for Physical Sciences as a unit of the same
  university), US. ok.
- shen2019a (5): single unmarked block, Shanghai Jiao Tong University with the institute, state key laboratory and
  department as one unit chain (lit_h-batch precedent, 10 blocks), Shanghai, CN; asterisk on Zhou. ok.
- konoike2019 (8): block 1 AIST, Tsukuba, JP; block 2 "Currently with the Quantum ICT Research Institute, Tamagawa
  University, Japan": present address (probe KO1 as affiliation: 2 errors), unit with its leading article, no city
  (locality empty), JP; Tanizawa 1, 2. ok.
- takada2002 (4; header slots): render confirms "NTT Elecctronics Corporation" as printed (misprint, kept); P1 NTT
  Corporation with unit NTT Photonics Laboratories; both statements print a prefecture only (locality empty), JP.
  ok.

## Fixes

- F1 soole1996 author 1: J. B. D. Soole verifies on the PDF layer (blank line after the funding sentence). In
  headers.yaml replace

      - {name: "J. B. D. Soole", markers: ["P1"], unreadable: true}

  with

      - {name: "J. B. D. Soole", markers: ["P1"]}

  and in the soole1996 note replace

      the funding sentence before statement 1 ends without a period in both text layers, so the checker reads its last word as part of the first subject name (checker gap): author 1 unreadable, carries P1, no rows;

  with

      the funding sentence before statement 1 ends without a period in both text layers; the PDF layer separates it from statement 1 by a blank line, so author 1 verifies there;

  Probe FIX: 0 errors; soole1996 #1 `no_header` -> `recorded` (Bellcore, Red Bank, US, prose, p.1 footnote); rows
  146 -> 147; unmapped_orgs.csv Bellcore 7 -> 8 rows; status stays partial (authors 9 and 10).
- F2 dragone1991 note: the split is in the text layers, not in the print. Replace

      statement 1 is split by statement 2 and the log-number line (continued)

  with

      in both text layers statement 1 is split by statement 2 and the log-number line (the render prints it whole; continued)

  (note only; no row change; included in probe FIX).
- N1 (optional) jinguji1996a note: replace

      its country after an interleaved publisher-item line

  with

      its country after an interleaved publisher-item line in both text layers (the render prints it directly after the prefecture)

  (note only; included in probe FIX).

## Observations (no YAML change)

- O1 Author-list correction candidates (D412): shin2018 #10 "Hyoungku Kang" (printed Ho-Kyu Kang), wiesmann2000 #4
  "D. Emi" (OCR of D. Erni).
- O2 Re-record list (checker gaps): shani1991 #2-#5 (statement split between verb and "with" by the log-number line
  and the present-address sentence in both text layers; printed AT&T Bell Laboratories, Murray Hill, no country);
  dragone1991 P1 unit Crawford Hill Laboratories (a unit printed only in the `continued` part cannot be recorded);
  soldano1994 #3 (OCR name in the statement subject, both layers).
- O3 soole1996 #9 / #10: the checker accepts the garbled block with readable authors (SL1, 0 errors); the
  unreadable form follows lit_h50 adar1994 and keeps OCR text out of the rows. Same render-name / OCR-field split as
  lit_h114 O2; a one-line contract rule would settle it.
- O4 zhang2017h HE XIN explicit slot 3 is redundant (ZH1: auto-match agrees); harmless.
- O5 Present-address footnote country and the explicit-slot D287 check remain unchecked by the checker (lit_h114 O1
  / O3; SHN1 slot 10 for a different given name passes).
- O6 Org round strings (10): "IBM Research, Zurich Research Laboratory" (alias to org_ibm_research_zurich, as
  "IBM Research Europe, Zurich"), Sandia National Labs (country empty), Bellcore, ASIP Inc., General Microwave
  Israel, NTT Elecctronics Corporation (misprint of NTT Electronics), Royal PTT Nederland N.V. (unit PTT Research),
  "Simpetus, LLC", "X, the Moonshot Factory", University of Maryland (elkus2019 structured more_orgs, College Park;
  more_orgs has no campus field).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 1 warning; derived files byte-identical | batch as written |
| FIX | F1 + F2 + N1 | 0 errors | only soole1996 #1 gains a row (146 -> 147) |
| SL4 | soole1996 Soole readable | 0 errors | PDF-layer subject clean (F1) |
| SL1 | soole1996 #9, #10 readable | 0 errors | unreadable is a choice (O3) |
| SL2 | soole1996 P2 unit truncated | 3 errors | whole chain required |
| SL3 | soole1996 P2 "Electrical" | 4 errors | OCR spelling required in the block |
| SH1-SH3 | shani1991 P3 for authors 2-5 (with / without `continued`) | 3 errors each | statement unrecordable |
| SH4 | shani1991 P2 locality Jerusalem | 2 errors | locality empty required |
| SH5 | shani1991 Henry on P1 | 2 errors | statement subject verified |
| SH6 | shani1991 P2 as affiliation | 2 errors | present-address cue verified |
| SO1 | soldano1994 Smit readable | 3 errors | unreadable required |
| SO2 | soldano1994 Smit unreadable without P1 | 0 errors | carrying P1 is the contract form |
| SO3 | soldano1994 locality "Leidschen-dam" | 0 errors | hyphen folded; recorded form kept |
| DR1 / DR2 | dragone1991 P1 with unit Crawford Hill Laboratories | 10 errors | P2 lands on the wrong statement |
| DR3 | dragone1991 P1 without `continued` | 2 errors | Holmdel only in the continuation |
| DR4 | dragone1991 P1 locality Murray Hill | 2 errors | P1 on the right statement |
| JI1 / MU1 | jinguji1996a / mukherjee2000 as prose P1 | 2 errors each | `single` + footnote locator required |
| MU2 | mukherjee2000 without footnote locator | 0 errors | footnote locator is the accurate choice |
| WI1 | wiesmann2000 IBM Research + unit | 0 errors | maps to org_ibm (brand); one-org form kept |
| WE1 | wiesmann2000 Erni without slot | 2 errors | explicit slot required |
| ZH1 | zhang2017h HE XIN without slot | 0 errors | slot redundant (O4) |
| SHN1 | shin2018 Ho-Kyu Kang slot 10 | 0 errors | D287 not enforced (O5) |
| SHN2 | shin2018 Ho-Kyu Kang without slot | 1 error | slot required; 0 is the rule |
| HA1 / KO1 / EL1 | hammond2022a 3 / konoike2019 2 / elkus2019 4 as affiliation | 2 errors each | present-address cues verified |

## Verdict

GO after F1 and F2 (N1 optional). F1 records soole1996 author 1 (J. B. D. Soole, Bellcore, Red Bank, US), which the
checker verifies on the PDF layer; the extractor's "checker gap" does not reproduce. F2 and N1 are note wording.
Every other extractor call in the brief holds: shani1991 authors 2-5 unrecordable (render prints the statement
whole; no recordable form passes) with P1 / P2 and Jerusalem not recordable; soldano1994 Smit unreadable (OCR "S i
t" in both layers); soole1996 authors 9 and 10 (lit_h50 precedent); shin2018 Ho-Kyu Kang slot 0; wiesmann2000 Erni
slot 4; jinguji1996a and mukherjee2000 `single` with footnote locator; dragone1991 P1 verified on the right
statement and continuation, unit unrecordable; takada2002 Elecctronics as printed; wiesmann2000 IBM one-org form;
hryniewicz2000 Laboratory for Physical Sciences as a unit of the University of Maryland, College Park; countries
empty where none is printed (heismann1992, shani1991 P1, lentine2015, dragone1991); present addresses hammond2022a,
elkus2019, konoike2019, shani1991. No street, building, postal code, P.O. box or e-mail text anywhere, notes
included.
