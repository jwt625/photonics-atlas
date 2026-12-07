---
title: Fresh-context audit of the lit author-affiliation batch lit_h103 (25 papers)
date: 2026-12-06
mode: read-only on the batch (wrote only this record and scratchpad show dumps / page renders / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h103/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D416, D426, D442, D466, D686, D699); D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h96 / lit_h97 audits
verdict: GO with note-only fixes F1-F4; 159 slots audited, 156 recorded + 3 no_header (absil2017 #10-#12, correct handling); watts2008 unreadable (4 printed authors, no slots, correct handling); 0 wrong slots; 0 wrong fields; 0 missed rows; 4 imprecise notes; 0 privacy findings
---

# Lit header batch audit: lit_h103 (2026-12-06)

## Scope

Batch lit_h103: 25 papers. Numbered blocks for 13 (yang2019a, im2020, zhao2021, shang2017b, yanikgonul2018,
nedeljkovic2013, absil2017, notaros2022, coratozanarella2023, miroshnichenko2010, savanier2016, chen2022i,
nakamura2016a); IEEE prose footnote statements for 6 (liu2002, eltes2019, yanikgonul2019, schneider2018, dangel2008,
leuthold2001); single unmarked blocks for 5 (xie2016a, douglas2016, kasahara2008, greenberg2005, tran2016); one
unreadable scan (watts2008). 159 slots in compare.csv, 7 papers `slots_from_header` (exactly the papers.csv rows with
`n_authors_meta` 0), 171 rows. Restricted corpus: this record names only authors, orgs, units, cities and countries;
no paper text is quoted, and no contact, street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h103 --corpus lit --codes <id> --pdf`
  (all 25); output in the session scratchpad `h103_audit/show/` only. Page 1 of absil2017 and watts2008 rendered
  with pdftoppm (200 dpi, scratchpad `h103_audit/render/`) and looked at: absil2017 author line and blocks, watts2008
  author line and block.
- Contact-line markers (shang2017b, coratozanarella2023, nakamura2016a; masked in `show`): only the first character of
  each contact line in `text.md` printed (no other text read): shang2017b 3, 4; coratozanarella2023 4, 5;
  nakamura2016a 4 and the asterisk. All match the `dropped_markers` entries and notes.
- Per slot: printed name vs the `show` author list (or the header order for the 7 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subject names, also-with / was-with / pronoun now-with statements, coverage of
  every statement that names an author).
- Committed batches grepped for each form question: University of California + campus San Diego with locality La
  Jolla (16 earlier blocks); Lucent Technologies + unit Bell Labs (2 earlier blocks; + Bell Laboratories 5;
  Alcatel-Lucent / Nokia + Bell Labs 9); dash-joined "Ghent University - imec" family (about 120 earlier blocks, kept
  as printed by D426) and "IBM Research - Zurich" / "IBM Research – Zurich" (7 earlier blocks); the lit_h92 / lit_h17
  campus-between-org-and-department precedent (unit not recorded); The University of Texas + campus Austin in prose
  (3 earlier blocks); statement-verb article "the" not copied (dangel2008, the lit_h100 audit count 1177 of 1196).
- All 171 rows of `header_rows.csv` read by paper: roles primary 156, additional 13, present address 2 (eltes2019
  P4, notaros2022 3); basis printed 109, prose 45, single 17; grade A 171; locators `p.1 header` 126, `p.1 footnote`
  45; org match name 113, alias 44, unmapped 14 (10 strings). `compare.csv`: 156 `recorded`, 3 `no_header`
  (absil2017 #10-#12).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, tel, street,
  strasse, road, -ro, avenue, blvd, rue, suite, room, hall, building, box, P.O., cedex, zip, each street / box token
  printed in this batch's blocks searched by its printed spelling and not repeated here, every 3+-digit token). Hits:
  the file comment, type words in notes ("street address", "mailing details", "postal codes"), D-numbers, the date
  in the comment. The im2020 note names three districts (D366: a district printed before the city goes to the note);
  no street, building number, postal code, P.O. box or e-mail text anywhere, notes included. douglas2016 note says
  "mailing details" and names no box; watts2008 note names org, city and state only.
- Probes on scratch copies (`h103_audit/probes/probe.py` + one edit file per variant; scratch `LIT_BASE` holding a
  copy of lit_h103, `RunLog` redirected to `h103_audit/logs/`). BASE: 0 errors, 1 warning (douglas2016 explicit slot
  4), derived files byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml` (sha256
  62c8d777...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41, before the extractor's check
  (2026-12-06 20:47), unchanged during the audit. md5 of every repo batch file identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h103 | 25 / 25 | 159 (+4 printed in watts2008, no slots) | 156 | 3 (absil2017 #10-#12) + watts2008 (4 authors) | 0 | 0 slots; 4 notes (eltes2019, schneider2018, watts2008, absil2017) | 0 |

- Papers ok 23, partial 1 (absil2017), unreadable 1 (watts2008). `slots_from_header` 7; `author_list_differs` 0;
  explicit slots 1 (douglas2016 #4, required: DG1); dropped-marker entries 7 (shang2017b #1 2 and 3, #2 2, #7 4;
  coratozanarella2023 #1 4, #4 5; nakamura2016a #2 4; equal contribution 2, contact footnote 5);
  prose papers 6; unreadable authors 3 (absil2017 #10-#12); 10 unmapped org strings (14 rows).
- Per paper (slots / rows): liu2002 3 / 3; yang2019a 11 / 11; im2020 6 / 6; zhao2021 6 / 9; shang2017b 7 / 7;
  xie2016a 1 / 1; yanikgonul2018 5 / 6; nedeljkovic2013 11 / 11; eltes2019 13 / 16; absil2017 23 / 22;
  notaros2022 6 / 7; coratozanarella2023 4 / 6; yanikgonul2019 5 / 6; watts2008 0 / 0; douglas2016 6 / 6;
  schneider2018 6 / 6; dangel2008 12 / 12; kasahara2008 5 / 5; miroshnichenko2010 3 / 3; greenberg2005 2 / 2;
  tran2016 3 / 3; savanier2016 3 / 3; chen2022i 11 / 12; nakamura2016a 5 / 6; leuthold2001 2 / 2.
- Privacy findings: 0. Notes: 21 correct, 4 imprecise (F1-F4).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (159) | 159 | 0 | 0 | 0 |
| markers (156 readable authors) | 156 | 3 unreadable (absil2017 #10-#12) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (171 rows) | 171 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 171 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (25) | 21 | 0 | 4 (F1-F4) | 0 |

## Per-paper findings

- liu2002 (3; prose): three single-author statements in printed order: Calient Networks, Goleta, US; University of
  California + campus Santa Cruz, unit Jack Baskin School of Engineering, Santa Cruz, US; University of California +
  campus Santa Barbara, unit Department of Electrical and Computer Engineering, Santa Barbara, US (D301; the campus is
  the only place printed, so campus and locality coincide, as committed campus blocks). LI1 (P2 without campus) 0
  errors: known review-only gap. John E. Bowers / list John Edward Bowers auto-matched. ok.
- yang2019a (11; printed): Caltech, T. J. Watson Laboratory of Applied Physics, Pasadena, US; block 2 University of
  California + campus Santa Barbara, Santa Barbara, US with the department printed after the campus not recorded.
  YA1 (department as unit) 2 errors: not one segment with the org, so the extractor's call is the only passing form
  and matches lit_h17 / lit_h92 ("unit not recordable ... across the campus"). Asterisk (equal contribution) and
  dagger (corresponding) are symbols, no entries needed. Minh Tran / Minh A. Tran, John Bowers / John Edward Bowers,
  Kerry Vahala / Kerry J. Vahala auto-matched. ok.
- im2020 (6; printed): Kwangwoon University, Department of Electronic Engineering, Seoul, KR; i3system, Daejeon, KR;
  Pusan National University, Department of Electronics Engineering, locality Pusan, KR ("South Korea"). Districts in
  the note (D366). Pusan is the first printed form of "Pusan (Busan)" (D288 first printed place); IM1 (Busan) also
  passes, review-only; the extractor's call is the rule. ok.
- zhao2021 (6; printed): Shanghai Jiao Tong University with the state key laboratory / institute / department chain
  printed before it as one unit, Shanghai, CN; SJTU-Pinghu Institute of Intelligent Optoelectronics, Pinghu, CN.
  Markers 1,2 on authors 3, 4, 6 in both layers. ok.
- shang2017b (7; printed): single block with marker 1: University of California + campus Davis, Department of
  Electrical and Computer Engineering, Davis, US. Marker 2 = equal-contribution line (authors 1, 2), 3 and 4 = contact
  lines (authors 1, 7), confirmed by the line-start characters. SH1 (Qin without 2) 2 errors; SH2 (Yoo, last author,
  without 4) 2 errors (last-author marker check works in this layout). S.J. B. YOO / S. J. Ben Yoo auto-matched. ok.
- xie2016a (1; single): Alibaba Group with unit Ali Infrastructure Service (printed before the org), San Mateo, US;
  the street line between org and city not recorded. ok.
- yanikgonul2018 (5; printed): Data Storage Institute, Singapore, SG; Nanyang Technological University, School of
  Electrical and Electronic Engineering, Singapore, SG; Institute of High Performance Computing, Singapore, SG.
  Parent Agency for Science, Technology and Research not copied (contract parent rule; lit_h60 ong2020). YN1 (parent
  in `more_orgs`) passes, review-only. LEONID KRIVITSKY (marker after a space) / Leonid A. Krivitsky auto-matched. ok.
- nedeljkovic2013 (11; printed, slots from header): University of Southampton, Optoelectronics Research Centre and
  Electronics and Computer Science, Southampton, GB ("UK"); county not recorded. H. M. H. Chong (name split across
  the line) 2, all others 1. ok.
- eltes2019 (13; prose): seven statements printed before the title and author line in both text layers (the note
  says only "text layer": F1). P1 IBM Research – Zurich, Rüschlikon, CH (six authors); P2 EMPA, Dübendorf, CH
  (Popoff, a second is-with statement, additional row); P3 IHP, Frankfurt (Oder), DE (Kroh, was-with = affiliation of
  the work, primary); P4 Silicon Radar GmbH, Frankfurt (Oder), DE, `present_address` from the pronoun statement
  (EL1 as affiliation 2 errors; EL2 Kroh without P4 3 errors, D361); P5 IHP, Frankfurt (Oder), DE (five authors);
  P6 Technische Universitaet Berlin, unit FG Si-Photonik (printed directly after the org: one contiguous segment,
  as dangel2008 P1 and the committed org + Bell Labs form), Berlin, DE (Zimmermann, additional); P7 The University of
  Texas + campus Austin, Department of Physics, Austin, US ("United States"; three committed prose blocks use this
  form). EL3 (P6 without unit) passes, EL4 (Popoff without P2) 3 errors. List forms M. Kroh, J. Fompeyrine
  auto-matched. ok.
- absil2017 (23; printed, partial): imec vzw, Semiconductor Technology and Systems Unit, Leuven, BE; Ghent
  University - Imec, Photonics Research Group, Dept. of Information Technology, Ghent, BE (dash-joined kept as printed,
  D426; the text layers print a hyphen, the page an en dash; checker folds punctuation). Page render confirms authors
  10-12 carry no marker and no unmarked block exists, so `unreadable` with no rows is the only correct form (AB1 with
  marker 1: 6 errors). Srinivasan and Chen 1,2 (Chen's comma before Vanherle missing as printed). Note: the "Dept,"
  spelling is in both text layers, not only the text layer: F4. ok as partial.
- notaros2022 (6; printed): MIT, Research Laboratory of Electronics, Cambridge, US; State University of New York
  Polytechnic Institute, Colleges of Nanoscale Science and Engineering (printed before the org), Albany, US; block 3
  "Currently with" Analog Photonics LLC, Boston, US as `present_address` (NO1 as affiliation 2 errors); Watts 1,3.
  MICHAEL R. WATTS / Michael Robert Watts auto-matched. ok.
- coratozanarella2023 (4; printed): Columbia University, Department of Electrical Engineering, New York, US; Shanghai
  Jiao Tong University, John Hopcroft Center for Computer Science, Shanghai, CN; Tufts University, Department of
  Electrical and Computer Engineering, Medford, US (unmapped). Markers 4, 5 = contact lines (confirmed); CZ1 (Lipson,
  last author, without 5) 2 errors. ok.
- yanikgonul2019 (5; prose): P1 Institute of Materials Research and Engineering, Singapore, SG (three authors); P2
  separate is-also-with sentence for Yanikgonul: Nanyang Technological University, School of Electrical and
  Electronic Engineering, Singapore, SG (additional; YG1 without P2 3 errors); P3 Institute of High Performance
  Computing, Singapore, SG. A*STAR parents not copied. ok.
- watts2008 (4 printed authors, no slots; unreadable): the author line is legible, the single block is garbled in
  both text layers ("Sandia National" legible, the org's last word, the city and the state garbled). The page render
  shows Sandia National Labs, Albuquerque, New Mexico, no country, as the note says. WT1 (status ok, single block
  Sandia National Labs, Albuquerque, country "", four authors) 2 errors: the block cannot be verified, so unreadable
  is the only passing form. The note's "org and city not legible as words" overstates the org (its first two words
  are legible): F3. Correct handling.
- douglas2016 (6; single): Sandia National Laboratories, Albuquerque, US; box, state and postal code not recorded,
  note names no box or street. ANDY POMERENE / list Andrew T. S. Pomerene: nickname with the same first initial
  (D287 lists Drew / Andrew), explicit `slot: 4` required (DG1 2 errors) and allowed; distinctive family name. E. A.
  DOUGLAS / E Douglas, CHRISTOPHER T. DEROSE / Christopher Todd Derose auto-matched. ok.
- schneider2018 (6; prose): "The authors are with" IBM Research – Zurich, Rüschlikon, CH; printed before the author
  line in both text layers (note says only "text layer": F2). Paul Seidler / Paul F. Seidler auto-matched. ok.
- dangel2008 (12; prose, slots from header): P1 IBM Research GmbH, unit Zurich Research Laboratory (after the org),
  Rueschlikon (as printed), CH; P2 Varioprint AG, unit Engineering, Heiden, CH; P3 Intexys Photonics, L’Union, FR;
  P4 IBM Integrated Supply Chain Procurement (hyphenated across the line, kept whole as printed; unmapped), Vimercate,
  IT. The statement article "the" not copied (committed majority). The associate-editor sentence names no author.
  DA1 (Gmür on P1) 5 errors. ok.
- kasahara2008 (5; single, slots from header): NTT Corporation with unit NTT Photonics Laboratories (printed before
  the org), Atsugi-shi, JP (D366); prefecture not recorded. ok.
- miroshnichenko2010 (3; printed, slots from header): Australian National University with the two centres and the
  research school as unit chain, Canberra, AU (territory code not recorded); Max-Planck-Institut für Physik komplexer
  Systeme, Dresden, DE (detached umlaut folded, D282). Asterisk = contact footnote further down page 1 (symbol). ok.
- greenberg2005 (2; single, slots from header): Technion - Israel Technology Institute (as printed, unmapped), unit
  EE Dept., Haifa, IL. ok.
- tran2016 (3; single): University of California + campus Santa Barbara, Department of Electrical and Computer
  Engineering, Santa Barbara, US; state not recorded; no postal code printed. ok.
- savanier2016 (3; printed): single block with marker 1 (D285): University of California + campus San Diego,
  Department of Electrical & Computer Engineering, locality La Jolla (the printed city; 16 committed UCSD blocks, most
  with La Jolla), US. SV1 (locality San Diego) passes because the campus string is printed, review-only; the
  extractor's call is the rule. ok.
- chen2022i (11; printed): Ningbo University, Faculty of Electrical Engineering and Computer Science, Ningbo, CN;
  Wenzhou University, College of Electrical and Electronic Engineering, Wenzhou, CN; Ningbo University with the
  laboratory / research institute chain, Ningbo, CN; Zhejiang University with the department and the Cyrus Tang
  Center joined by "and" as one unit, Hangzhou, CN. Dai 1,3. ok.
- nakamura2016a (5; printed): Kyoto University, Department of Electronic Science and Engineering, Kyoto, JP; Osaka
  Prefecture University, Department of Physics and Electronics, Sakai, JP (prefecture not recorded); Kyoto University,
  Photonics and Electronics Science and Engineering Center, Kyoto, JP. Marker 4 = contact line (confirmed; NK1 2
  errors). Noda 1,3. ok.
- leuthold2001 (2; prose, slots from header): "The authors are with" Bell Labs, Lucent Technologies: org Lucent
  Technologies + unit Bell Labs, Holmdel, US (committed form; LE1 Bell Labs org + Lucent `more_orgs` also passes,
  review-only). ok.

## Fixes

Note-only; no field, marker or slot changes. Each replaced string occurs once in `headers.yaml`.

- F1 eltes2019 note (line 122): the statements precede the title and author line in both text layers. Replace
  `printed before the title and author line in the text layer`
  with
  `printed before the title and author line in both text layers`
- F2 schneider2018 note (line 241): same. Replace
  `printed before the author line in the text layer`
  with
  `printed before the author line in both text layers`
- F3 watts2008 note (line 222): the first two words of the org are legible; the last word and the city are garbled.
  Replace
  `(org and city not legible as words)`
  with
  `(the last word of the org and the city garbled)`
- F4 absil2017 note (line 148): the "Dept," spelling is in both text layers; the period is seen on the page render.
  Replace
  `as Dept, in the text layer (Dept. on the page)`
  with
  `as Dept, in both text layers (Dept. on the page render)`

## Observations (no YAML change)

- O1 absil2017 #10-#12 (Balakrishnan, Lepage, Golshani): no marker in the text, PDF layer or render; no re-record
  route unless another source prints their affiliation. Not inferred.
- O2 watts2008: the block is readable only on the page render (scan OCR); no checker route offline. Stays unreadable
  (lit_h57 chang2008 precedent for render-only text).
- O3 Known review-only checker gaps reconfirmed: campus omission passes (LI1, liu2002 P2; EL3 unit omission passes);
  a parent in `more_orgs` passes (YN1); locality alternatives inside a printed place pair or a campus string pass (IM1
  Busan, SV1 San Diego); org / unit order for Bell Labs not enforced (LE1). The last-author contact markers are
  checked in this layout (SH2, CZ1).

## Lists for the coordinator

- Re-record list: none.
- D426 review list: none (douglas2016 #4 Andy / Andrew is a D287 nickname with agreeing initials).
- Org round (10 unmapped strings, 14 rows): Calient Networks, US (1); Data Storage Institute, SG (3); IBM Integrated
  Supply Chain Procurement, IT (2); Intexys Photonics, FR (1); Max-Planck-Institut für Physik komplexer Systeme, DE
  (1); Silicon Radar GmbH, DE (1, present address); Technion - Israel Technology Institute + unit EE Dept., IL (2;
  alias candidate for the Technion); Tufts University, US (1); University of California, Santa Cruz + unit Jack Baskin
  School of Engineering, US (1; campus not in the registry, D301); Varioprint AG + unit Engineering, CH (1).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 1 warning; derived files byte-identical | batch as written |
| DG1 | douglas2016 without slot 4 | 2 errors | explicit slot required |
| AB1 | absil2017 #10-#12 with marker 1, status ok | 6 errors | no printed marker; unreadable required |
| YA1 | yang2019a block 2 with the department as unit | 2 errors | not one segment with the org; unit omission correct |
| EL1 / EL2 / EL3 / EL4 | eltes2019 P4 as affiliation / Kroh without P4 / P6 without unit / Popoff without P2 | 2 / 3 / 0 / 3 errors | present address and statements verified; EL3 review-only |
| NO1 | notaros2022 block 3 as affiliation | 2 errors | present address verified |
| SH1 / SH2 | shang2017b Qin without dropped 2 / Yoo without dropped 4 | 2 / 2 errors | dropped markers required |
| CZ1 / NK1 | coratozanarella2023 Lipson without 5 / nakamura2016a Takahashi without 4 | 2 / 2 errors | dropped markers required |
| YG1 | yanikgonul2019 Yanikgonul without P2 | 3 errors | also-with statement required (D361) |
| DA1 | dangel2008 Gmür on P1 | 5 errors | statement subjects verified |
| WT1 | watts2008 as ok with a single Sandia National Labs block and four authors | 2 errors | garbled block not verifiable; unreadable required |
| IM1 / SV1 / LI1 / LE1 / YN1 | Busan / San Diego / no campus / Bell Labs org / A*STAR more_orgs | 0 errors each | review-only alternatives; extractor forms follow the rules and committed majority |
| FIX | F1-F4 applied (second scratch copy) | 0 errors, 1 warning; derived files byte-identical; 4 note lines differ | fixes safe |

## Verdict

GO. Apply F1-F4 (note text only; no derived-file change beyond the stamp). All extractor calls in the brief confirmed:
douglas2016 nickname slot 4; absil2017 partial; watts2008 unreadable; yang2019a block 2 unit not recorded; eltes2019 /
schneider2018 statements before the author line; eltes2019 was-with IHP + now-with Silicon Radar GmbH present
address; TU Berlin FG Si-Photonik as unit after the org; dash-joined orgs and IBM Integrated Supply Chain Procurement
kept as printed; leuthold2001 Lucent Technologies + Bell Labs; notaros2022 present address; all dropped markers
(shang2017b 2, 3, 4; coratozanarella2023 4, 5; nakamura2016a 4); A*STAR parents not copied; im2020 Pusan;
savanier2016 campus San Diego with La Jolla; douglas2016 note free of box or street text.
