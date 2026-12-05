---
title: Fresh-context audit of the lit author-affiliation batch lit_h95 (28 papers)
date: 2026-12-04
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; one read-only `git status` on logs/ was run by mistake, nothing changed)
scope: data/_staging/people/lit_headers/lit_h95/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D412, D416, D426, D442, D461, D466, D699, D809, D882, D941); D249, D285, D287, D288, D301 from DevLog-008; format from the lit_h92 / lit_h93 audits
verdict: GO with F1 (heiblum1975 unreadable -> partial, one recoverable row) and note-only F2-F4; 187 slots audited, 184 recorded + 3 no_header (yoo2021 #1, vazimali2022 #1 #2, correct handling); 0 wrong fields; 1 missed row (heiblum1975 #2); 3 imprecise notes
---

# Lit header batch audit: lit_h95 (2026-12-04)

## Scope

Batch lit_h95: 28 papers. Numbered blocks for 7 (kieninger2018, shi2017, zhang2017e, jouguet2013, song2019,
barwicz2014, shalaginov2021); IEEE prose footnote statements for 13 (xie2022a, debaes2003, dumais2017a, chen2018d,
felipe2016, zhou2019a, wang2020c, mahajan2021, zhang2009, he2020, yoo2021, lee2009, dupuis2015); single unmarked
blocks for 6 (hughes2018, srinivasan2002, xia2006a, urata2022, lu2015c; dai2016a as a "The author is with"
footnote); unreadable 2 (heiblum1975, vazimali2022). 187 slots in compare.csv (heiblum1975 has none), 9 papers
`slots_from_header` (exactly the papers.csv rows with `n_authors_meta` 0), 206 rows. Restricted corpus: this record
names only authors, orgs, units, cities and countries; no paper text is quoted, and no contact, street, building,
postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h95 --corpus lit --codes <id> --pdf`
  (all 28), plus `--pages 2` for the three cover-page papers (zhang2017e, barwicz2014, lu2015c); output in the session
  scratchpad `h95_audit/show/` only.
- Page 1 rendered (pdftoppm, scratchpad only, deleted after use) for heiblum1975 (full page) and vazimali2022 (header
  crop). Nothing from the renders is recorded beyond the names and fields the notes and F1 state.
- Per slot: printed name vs the `show` author list (or the header order for the 9 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subject names, was / is now / pronoun statements, coverage of every statement
  that names an author).
- Committed batches grepped for each form question: Alibaba (ofc_h07 / ofc_h12 org Alibaba Group + unit Alibaba Cloud
  [Computing]; registry org_alibaba_group with Alibaba Cloud as a curated subsidiary alias); joint French units (IEF,
  C2N, IMS with CNRS / university in more_orgs: lit_h10, h18, h20, h44, h87, h93); Lincoln Laboratory as unit of MIT
  (5 lit rows); UCF College of Optics & Photonics unit forms; hyphenated-country empty country (lit_h09, lit_h20 x2,
  lit_h59 F1); glued letter markers unreadable (lit_h74 shastri2021); prose papers with an unreadable author
  (lit_h08, h09, h14, h50, h57, h66, h81, h85, h93); render-read names when the author line is in neither text layer
  (lit_h81 tkach1986 F3); "The author is with" as `single` (lit_h87 brackett1990, lit_h93 dai2012d).
- All 206 rows of `header_rows.csv` read by paper: roles primary 190, additional 13, present address 3 (felipe2016 P3,
  lee2009 P2, dupuis2015 P3); basis prose 99, printed 78, single 29; grade A 206; locators `p.1 footnote` 100,
  `p.1 header` 88, `p.2 header` 18; org match name 166, alias 25, ror 4, unmapped 11 (7 strings). `compare.csv`: 184
  `recorded`, 3 `no_header`.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, tel, street,
  road, avenue, blvd, rue, route, suite, room, hall, box, P.O., cedex, campus, building, each street / site token
  printed in this batch's blocks searched by its printed spelling and not repeated here, every 2+-digit token). Hits:
  the file comments, type words in notes ("street addresses", "postal codes"), the field name `campus` and "D301",
  "Intel" (tel), "HEUNGJOON KIM" (an "ON K" substring), years, D-numbers, batch ids, author positions and "Univ.
  Paris-Sud 11" (printed organization name). No street, building number, postal code, P.O. box or e-mail text
  anywhere, notes included. The licensed-use download stamps (yoo2021, heiblum1975) are not recorded.
- Probes on scratch copies (`h95_audit/probes/probe.py` + `v1.py` / `v2.py` / `v3.py`, scratch `LIT_BASE`, `RunLog`
  redirected to `h95_audit/logs/`; 42 runs: base write run, 40 variants, fixed write run, plus a debug read of the
  heiblum1975 text layers). BASE_W: 0 errors, 3 warnings (zhang2017e order differs; shalaginov2021 slots 13 and 15),
  derived files byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml` (sha256 52caff9c...).
  Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41, before the extractor's check (2026-12-04 20:53),
  unchanged during the audit. md5 of every repo batch file identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h95 | 28 / 28 | 187 (+2 heiblum1975 slots after F1) | 184 | 3 (yoo2021 #1, vazimali2022 #1 #2) | 1 (heiblum1975 #2 Harris, F1; paper currently has no slots) | 0 slots; 3 notes (felipe2016, dai2016a, vazimali2022) | 0 |

- Papers ok 25, partial 1 (yoo2021), unreadable 2 (heiblum1975, vazimali2022); after F1: ok 25, partial 2,
  unreadable 1. `slots_from_header` 9; `author_list_differs` 0; explicit slots 2 (shalaginov2021 #13, #15, both
  required: SH1 / SH2); dropped-marker entries 1 (kieninger2018 #1 marker 4, contact); prose papers 13; unreadable
  authors 1 (yoo2021 #1; 2 after F1); 7 unmapped org strings (11 rows; 8 / 12 after F1).
- Per paper (slots / rows): kieninger2018 12 / 15; shi2017 7 / 10; xie2022a 2 / 2; zhang2017e 11 / 11; debaes2003
  8 / 8; dumais2017a 16 / 16; dai2016a 1 / 1; hughes2018 4 / 4; chen2018d 6 / 6; jouguet2013 5 / 12; srinivasan2002
  2 / 2; xia2006a 3 / 3; felipe2016 10 / 12; song2019 7 / 8; barwicz2014 2 / 2; zhou2019a 3 / 3; heiblum1975 0 / 0
  (2 / 1 after F1); wang2020c 2 / 4; shalaginov2021 18 / 20; mahajan2021 24 / 24; zhang2009 4 / 4; he2020 5 / 5;
  yoo2021 1 / 0; urata2022 14 / 14; lu2015c 5 / 5; vazimali2022 2 / 0; lee2009 4 / 5; dupuis2015 9 / 10.
- Privacy findings: 0. Notes: 25 correct, 3 imprecise (F2-F4); heiblum1975 note rewritten by F1.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (187) | 187 | 0 | 0 | 0 |
| markers (184 readable authors) | 184 | 3 unreadable / unrecorded (yoo2021 #1, vazimali2022 #1 #2) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (206 rows) | 206 | 1 missed row (heiblum1975 #2, F1) | 0 | 0 |
| roles (primary / additional / present address) | 206 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (28) | 24 | 0 | 3 (F2-F4) | 1 claim refuted (heiblum1975, F1) |

## Per-paper findings

- kieninger2018 (12; printed): KIT IPQ, Karlsruhe and KIT IMT, Eggenstein-Leopoldshafen, DE; University of Washington
  Department of Chemistry, Seattle, US. Marker 4 on author 1 points to the contact line: `dropped_markers` correct
  (KI1 without it 2 errors). List forms Y. Kutuvantavida, S. Wolf, W. Freude, Juned Nassir Kemal, Christian G. Koos
  all auto-matched. ok.
- shi2017 (7; printed): INTEC Department, Ghent University, Ghent, BE; IMEC, Heverlee, BE (street and postal codes
  not recorded). ok.
- xie2022a (2; prose, slots from header): "Alibaba Cloud, Alibaba Group, Sunnyvale": org Alibaba Group + unit Alibaba
  Cloud (ofc_h07 / ofc_h12 form, registry alias; lit_h26 ji2026 unit-first form). XI1 (Alibaba Cloud + more_orgs) and
  XI2 (one string) both 0 errors, review-only. Marvell Technologies, Inc., Santa Clara, US. Author line "By CHONGJIN
  XIE, Fellow IEEE, AND BO ZHANG, Member IEEE": names in capitals as printed. ok.
- zhang2017e (11; printed, cover page): page 1 prints names only; page 2 carries the marked author line and four blocks
  (SJTU SKL / institute / department chain, Shanghai; City, University of London EEE, London, GB; ECNU Department of
  Electrical Engineering, Shanghai; SJTU Advanced Electronics Materials and Devices, Shanghai). `p.2 header` required
  (ZE1 `p.1 header` 22 errors). Printed order differs from the list (list puts Liping Xu, Jianping Chen at 2, 3):
  D363 warning, slots by name, compare `order_differs` true. Xing Wu / Xing Yang Wu, Jian Xu / Jian Xin Xu
  auto-matched (dropped middle name). ZE2 (Jian Xu on 1) 3 errors. ok.
- debaes2003 (8; prose, slots from header): VUB Laboratories for Applied Physics and Photonics, Brussels, BE (Debaes,
  Thienpont); Stanford Departments of Electrical Engineering and Applied Physics, Ginzton Laboratory, Stanford, US
  (six authors). DB1 (Thienpont on P2) 4 errors. ok.
- dumais2017a (16; prose): statement 1 Huawei Technologies Canada Company, Ltd., Ottawa (hyphenated across the line,
  joined by the checker), CA; statement 2 All Optics Laboratory, Huawei Technologies Company, Ltd., Wuhan, CN. Both
  statements print "C. Zhang". Statement 2's subject runs F. Zhao, X. Tu, C. Zhang, S. Yan ... in author-line order,
  so its C. Zhang sits between authors 7 and 9: only author 8 (Chunhui) fits; statement 1 then holds author 5
  (Chunshu), whose list position also falls inside statement 1's run (authors 1-5). The extractor's call is sound.
  The checker cannot tell the two apart (DZ1 swap 0 errors) but needs one C. Zhang on each (DZ2 both on P2: 2
  errors). An unmasked fragment of statement 2's contact line in the `show` output is also consistent (not copied).
  "Eric" printed vs list "Éric" matched. ok (judgment call, verified by order).
- dai2016a (1; single, `p.1 footnote`): "The author is with" the COER / SKL / provincial key laboratory / college chain,
  Zhejiang University, Hangzhou, CN. Prose fails (DA1 2 errors: "The author" names no author); `single` is the
  committed form. List "Daoxin Dai A" is the D412 artefact. Note precedent label imprecise: F3. ok.
- hughes2018 (4; single): Stanford Department of Electrical Engineering, and Ginzton Laboratory (unit as printed with
  the comma), Stanford, US. ok.
- chen2018d (6; prose): "The authors are with" SKL of Advanced Optical Communication Systems and Networks, Peking
  University, Beijing, CN. "Yan Li" auto-matches list slot 4 "Yan Jun Li"; forcing slot 5 (Yanping Li) fails (CH1 2
  errors). ok.
- jouguet2013 (5; printed, slots from header): block 1 "LTCI, CNRS - Telecom ParisTech": LTCI as org with CNRS and
  Telecom ParisTech in more_orgs (D285, the lit IEF / C2N / IMS form); block 4 "Laboratoire Charles Fabry de l'Institut
  d'Optique - CNRS - Univ. Paris-Sud 11" as org + two more_orgs, Palaiseau (street and site name on the next line not
  recorded). JO1 (no more_orgs) and JO2 (Telecom ParisTech org + unit LTCI, the ofc_h01 form) both 0 errors,
  review-only; the extractor's form matches the lit majority. SeQureNet, Paris; ETH Zurich Institute for Theoretical
  Physics, Zurich, CH. "Sébastien" written for the detached accent (D282). ok.
- srinivasan2002 (2; single, slots from header): Caltech Department of Applied Physics, Pasadena, US. ok.
- xia2006a (3; single, slots from header): IBM Thomas J. Watson Research Center, Yorktown Heights; the block prints
  NY and no country: country "" correct (XA1 US 2 errors). ok.
- felipe2016 (10; prose): statement 1 (eight authors) Fraunhofer HHI, Berlin, DE; Polatynski "was with" HHI (P2) and
  "He is now with" VPI Photonics GmbH, Berlin (P3 present address; FE2 as affiliation 2 errors; FE3 without P3 3;
  FE5 without P2 4); Schell "is with" HHI, Berlin with "Ger-many" split across the line (country "", FE1 DE 2 errors;
  lit_h20 precedent) "and also with" Technische Universität Berlin (P5 clause; FE4 without P5 3 errors). Polatynski
  / Połatyński and Heinz-Gunter / list Heinz‐Gunter (U+2010) matched. Note statement numbering imprecise: F2. ok.
- song2019 (7; printed): Kyoto University Department of Electronic Science and Engineering, Kyoto, JP; Sungkyunkwan
  University Department of Electrical and Computer Engineering, Suwon, KR ("South Korea"). Dagger and asterisk are
  symbols, no entry needed. ok.
- barwicz2014 (2; printed, cover page): IBM T.J. Watson Research Center, Yorktown Heights, US; IBM Research-Tokyo,
  Kawasaki, JP; `p.2 header` required (BA1 4 errors). ok.
- zhou2019a (3; prose): "The authors are with" Google Inc., Mountain View, US. ok.
- heiblum1975 (0; unreadable, slots from header): render confirms the extractor's reading of the page: the author line
  (MORDEHAI HEIBLUM, JAY H. HARRIS, membership designations) is in neither text layer; statement 1 (Heiblum, UC
  Berkeley EECS, Berkeley, "Calif.", no country) has its continuation line extracted before the statement in both
  layers (HE1: P1 first field not found, also with `continued`); statement 2 prints the family name glued to the verb
  ("Harrisis") in both layers and on the scan itself. The note's conclusion that statement 2 cannot be recorded does
  not hold: the checker reads "J. H. Harris" as the subject and verifies National Science Foundation, Washington
  (HE2 / FIX_W 0 errors; HE4 Harris without the block 7 errors; HE5 country US 3 errors). Recording Harris with
  Heiblum unreadable (no marker) is F1. Caveat for the coordinator: the md layer passes because its coverage scan
  reads statement 1's subject together with the preceding line's last word and finds no author; the pdf layer (blank
  line before the statement) flags statement 1 as unrecorded (D361). The checker passes on either clean layer by
  design (`check_provenance`), statement 1 is not recordable in any form, and its only author is unreadable, so F1
  follows the D361 intent (the statement is named in the note). If the coordinator prefers not to rely on the md
  layer here, keep the paper unreadable and replace the note clause "and the second glues the family name to the
  verb, so no statement can be recorded and the coverage check cannot be met" by "the second (J. H. Harris, National
  Science Foundation, Washington) verifies, but recording it alone leaves statement 1 unrecorded in the pdf layer
  (D361)". Values in the current note match the render. gap (F1).
- wang2020c (2; prose): "The authors are with" the COER / SKL + International Research Center chain (printed without a
  separator, kept as one unit), Zhejiang University, Hangzhou, CN, "and also with" Ningbo Research Institute,
  Zhejiang University, Ningbo, CN (clause block; WA1 without `clause` 4 errors). D412 "Daoxin Dai A". ok.
- shalaginov2021 (18; printed): six blocks as printed (MIT DMSE, Cambridge; UMass Lowell ECE, Lowell; MIT Lincoln
  Laboratory unit, Lexington (lit form); UCF College of Optics & Photonics + department chain, Orlando; MIT Materials
  Research Laboratory, Cambridge; Lockheed Martin Corporation + unit Missiles and Fire Control, Orlando), all US,
  states not recorded. Dagger = equal contribution (symbol, no entry). Explicit slots: Anuradha / Anu Agarwal
  (nickname, same initial, distinctive family name, D287) and Clara Rivero-Baleine / Clara Rivero (name-part
  variant); neither auto-matches (SH1, SH2: 2 errors each), so both are required. "Carlos Rios" / "Carlos Rı́os"
  matched. ok.
- mahajan2021 (24; prose): Mahajan "is with the Assembly and Test Technology Department of Intel Corporation",
  Chandler, US (unit + org); 23 authors with Intel Corporation, Santa Clara, US. Names as printed (list adds middle
  initials). MA1 (Xiaoqian Li on P1) 4 errors. ok.
- zhang2009 (4; prose, slots from header): "The authors are with" Institute of Microelectronics, Singapore, SG; parent
  A*STAR not copied (contract). "Guo-Qiang (Patrick) Lo" as printed. ok.
- he2020 (5; prose): SJTU SKL + Department of Electronic Engineering chain, Shanghai, CN. ok.
- yoo2021 (1; partial): the statement is printed without any word space in both layers. YO1 (`single`, author
  readable) 2 errors (first field not located), YO2 (prose, author readable) 2 errors (subject not readable): partial
  with the unreadable author carrying P1 is the only passing form (lit_h08 / h14 / h81 precedent). Org University of
  California + campus Davis (D301; YO3 without campus 0 errors, review-only). 1 `no_header`, 0 rows. ok as partial.
- urata2022 (14; single): "Google LLC" only, no place: locality and country "" correct (UR1 US 2 errors). List forms
  "Zhou, Xiang", "Hutchinson, Darren" (inverted) matched. ok.
- lu2015c (5; single, cover page, slots from header): page 2 author line and the SJTU SKL + department chain,
  Shanghai, CN; `p.2 header` required (LU1 2 errors). ok.
- vazimali2022 (2; unreadable): render prints superscript letters (a; a,b + asterisk) and blocks a (UCF, CREOL, College
  of Optics and Photonics, Orlando, Florida, United States) and b (UCF ECE, Orlando, Florida, United States); the note's
  values match. Both layers lose the superscripts: author 2's markers glued to the name, author 1's "a" extracted on
  its own line after the name (ORCID icon between), both block markers glued to the first word. VA1 (`printed`) 8,
  VA2 (`pdf`) 10, VA3 (author 1 + block a only, author 2 unreadable) 4 errors: no passing record, unreadable
  required (D416 G1, lit_h74 shastri2021). Note wording on author 1 imprecise: F4. ok as unreadable.
- lee2009 (4; prose, slots from header): Lee "was with" Columbia EE, New York (P1) and "He is now with" IBM T. J. Watson
  Research Center, Yorktown Heights (P2 present address; LE1 as affiliation 2 errors; LE2 without P2 3 errors);
  three authors Columbia EE (P3). Two blocks with identical fields are correct (two statements). ok.
- dupuis2015 (9; prose): eight authors IBM T. J. Watson Research Center, Yorktown Heights (P1); Rylyakov "was with"
  the same (P2) and "He is now with" Coriant Advanced Technology Group, New York (P3 present address, one org as
  lit_h31 ma2015 / lit_h88 F1; DU1 as affiliation 2 errors; DU2 Rylyakov on P1 5 errors). ok.

## Extractor calls (verified)

1. dumais2017a C. Zhang: confirmed. Statement 2's C. Zhang is fixed to author 8 by its author-line-ordered subject;
   statement 1's is then author 5. The checker cannot verify which (DZ1), so the order argument in the note is the
   evidence; sound.
2. xie2022a Alibaba Group + unit Alibaba Cloud: confirmed (ofc_h07 / ofc_h12 form, registry alias; XI1, XI2
   review-only).
3. jouguet2013 LTCI and Laboratoire Charles Fabry as orgs with CNRS / Telecom ParisTech and CNRS / Univ. Paris-Sud 11 in
   more_orgs: confirmed (D285, lit IEF / C2N / IMS form; JO1, JO2 review-only).
4. felipe2016 P4 country empty (hyphenated "Ger-many"), VPI Photonics present address: confirmed (FE1, FE2, FE3).
   Note numbering fixed in F2.
5. zhang2017e, barwicz2014, lu2015c `p.2 header`: confirmed (ZE1, BA1, LU1); zhang2017e order differs: confirmed
   (D363 warning).
6. dai2016a `single` with `p.1 footnote`: confirmed (DA1); precedent label fixed in F3.
7. urata2022 Google LLC with empty locality / country; xia2006a country empty: confirmed (UR1, XA1).
8. shalaginov2021 explicit slots 13 and 15: confirmed and required (SH1, SH2).
9. heiblum1975 unreadable: not confirmed. Statement 1 is not recordable (HE1), but statement 2 verifies (HE2, FIX_W):
   F1 records Harris and makes the paper partial. vazimali2022 unreadable: confirmed (VA1-VA3); note F4. yoo2021
   partial: confirmed (YO1, YO2), note correct.
10. lee2009 #1 IBM Watson and dupuis2015 #3 Coriant present addresses: confirmed (LE1, LE2, DU1, DU2).
11. No street, building number, postal code, P.O. box or e-mail text anywhere in the batch, notes included. Confirmed.

## Fixes (exact YAML edits)

All four applied together pass `check` with 0 errors / 3 warnings (the base warnings); `header_rows.csv` and
`compare.csv` unchanged except the heiblum1975 lines (+1 row: JAY H. HARRIS, P1, National Science Foundation,
Washington, country "", prose, grade A, `p.1 footnote`; +2 compare slots: #1 `no_header`, #2 `recorded`);
`unmapped_orgs.csv` +1 string (National Science Foundation, no country). Probe FIX_W.

- F1 heiblum1975 (headers.yaml lines 238-243): record statement 2; author 1 unreadable. Replace the whole item
  (from `- source_id: lit:heiblum1975` through `  authors: []`) with

```yaml
- source_id: lit:heiblum1975
  status: partial
  slots_from_header: true
  note: "no author list in the literature cache (slots from the header, D352); 1975 scan: the author line is not in either text layer, names as the page render prints them (lit_h81 tkach1986 precedent); affiliations printed as two first-page footnote statements (prose); statement 1 (author 1) is split by the OCR (its unit continues on a line extracted before the statement, so its fields cannot be verified): author 1 unreadable, no rows (printed on the render, not recorded: Department of Electrical Engineering and Computer Sciences, University of California, Berkeley, state only, no country); statement 2 (author 2, recorded as P1) prints a district and no country (country empty); membership designations in the author line"
  affiliations:
    - {marker: "P1", basis: prose, org: "National Science Foundation", locality: "Washington", country: "", locator: "p.1 footnote"}
  authors:
    - {name: "MORDEHAI HEIBLUM", markers: [], unreadable: true}
    - {name: "JAY H. HARRIS", markers: ["P1"]}
```

  (Fallback if the coordinator does not accept the md-layer pass, see the heiblum1975 finding: keep the item, replace
  in its note `and the second glues the family name to the verb, so no statement can be recorded and the coverage
  check cannot be met` with `and the second (J. H. Harris, National Science Foundation, Washington) verifies, but
  recording it alone leaves statement 1 unrecorded in the pdf layer (D361)`.)
- F2 felipe2016 note (line 184): Schell's statement is the fourth statement (block P4), not the third. Replace
  `statement 3 (author 10) prints a second affiliation in an and also with clause (clause block); statement 3 prints its first country hyphenated`
  with
  `statement 4 (author 10, block P4) prints a second affiliation in an and also with clause (clause block P5); statement 4 prints its first country hyphenated`
- F3 dai2016a note (line 115): dai2012d is in lit_h93, not lit_h87. Replace
  `(lit_h87 brackett1990 / dai2012d precedent)` with `(lit_h87 brackett1990 / lit_h93 dai2012d precedent)`
- F4 vazimali2022 note (line 385): author 1's marker is not glued. Replace
  `the letter markers are not superscripts in either layer: they are glued to the names and to the first word of both blocks in the text and the PDF layer`
  with
  `the letter markers are not superscripts in either layer: author 2's markers are glued to the name, author 1's marker is extracted on its own line after the name (an ORCID icon is printed between them), and both block markers are glued to the first word of the block in the text and the PDF layer`

## Observations (no YAML change)

- O1 Checker gap (coverage, D361): in heiblum1975 the md-layer statement scan reads the subject of statement 1
  together with the last word of the preceding line ("This") and finds no author, while the pdf layer (blank line
  in between) finds it. A subject parse that stops at a sentence end on the previous line would make both layers
  agree.
- O2 Re-record candidates once the checker supports them: vazimali2022 (glued letter markers, D416 G1; both authors),
  yoo2021 #1 (statement without word spaces), heiblum1975 #1 (statement continuation extracted before the statement).
- O3 Known checker gaps reconfirmed, review-only: dropped more_orgs or one-string org forms pass (XI1, XI2, JO1, JO2);
  campus omission passes (YO3); which of two same-initial authors carries a statement is not verifiable (DZ1).
- O4 D412 author-list correction candidates: dai2016a and wang2020c "Daoxin Dai A" (same artefact as lit_h93
  dai2012d).

## Lists for the coordinator

- Re-record list: vazimali2022, yoo2021 #1, heiblum1975 #1 (O2).
- D412 candidates: dai2016a, wang2020c (O4).
- Org round (7 unmapped strings, 11 rows; +1 with F1): LTCI, FR (2 rows), Telecom ParisTech, FR (2), SeQureNet, FR (2),
  Laboratoire Charles Fabry de l'Institut d'Optique, FR, Univ. Paris-Sud 11, FR (jouguet2013); Marvell Technologies,
  Inc., US (xie2022a); Vrije Universiteit Brussels, BE (2, debaes2003); with F1 National Science Foundation, no
  country (heiblum1975).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE_W | none | 0 errors, 3 warnings; derived files byte-identical | batch as written |
| DZ1 / DZ2 | dumais2017a Zhangs swapped / both on P2 | 0 / 2 errors | order argument is the only evidence; one per statement required |
| XI1 / XI2 | Alibaba Cloud org + more_orgs / one string | 0 / 0 errors | review-only forms |
| JO1 / JO2 | LTCI without more_orgs / Telecom ParisTech org + unit LTCI | 0 / 0 errors | review-only forms |
| FE1 / FE2 / FE3 / FE4 / FE5 | P4 country DE / P3 as affiliation / Polatynski without P3 / Schell without P5 / Polatynski without P2 | 2 / 2 / 3 / 3 / 4 errors | empty country, present address and statements verified |
| SH1 / SH2 | shalaginov2021 without slot 13 / 15 | 2 / 2 errors | explicit slots required |
| DA1 | dai2016a prose P1 | 2 errors | single required |
| YO1 / YO2 / YO3 | yoo2021 single readable / prose readable / no campus | 2 / 2 / 0 errors | partial required; O3 |
| LE1 / LE2 / DU1 / DU2 | present address as affiliation / Lee without P2 / same for Coriant / Rylyakov on P1 | 2 / 3 / 2 / 5 errors | present addresses verified |
| UR1 / XA1 | country US on urata2022 / xia2006a | 2 / 2 errors | empty country required |
| ZE1 / BA1 / LU1 | `p.1 header` instead of `p.2 header` | 22 / 4 / 2 errors | cover-page locator required |
| ZE2 / KI1 / CH1 / MA1 / WA1 / DB1 | Jian Xu on 1 / no dropped 4 / Yan Li slot 5 / Xiaoqian Li on P1 / wang2020c P2 without clause / Thienpont on P2 | 3 / 2 / 2 / 4 / 4 / 4 errors | markers, slots and subjects verified |
| HE1 | heiblum1975 both statements, P1 with `continued` | 3 errors | statement 1 not recordable |
| HE2 | Heiblum unreadable, Harris on the NSF block | 0 errors | statement 2 recordable (F1) |
| HE4 / HE5 / HE6 | F1 with Harris unmarked / NSF country US / Heiblum unreadable carrying P1 | 7 / 3 / 0 errors | Harris verified by the statement; HE6 passes but is wrong data (Heiblum is not in statement 2) |
| VA1 / VA2 / VA3 | vazimali2022 printed / pdf basis / author 1 + block a only | 8 / 10 / 4 errors | unreadable required |
| FIX_W | F1-F4 applied | 0 errors, 3 warnings; only heiblum1975 lines differ | fixes safe |
