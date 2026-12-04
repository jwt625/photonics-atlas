---
title: Fresh-context audit of the lit author-affiliation batch lit_h93 (24 papers)
date: 2026-12-04
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h93/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 through D941 (D352-D369, D412, D426, D442, D779, D868, D882, D886, D916); D249, D285, D287, D288, D301 from DevLog-008; format from the lit_h90 audit
verdict: GO with F1 / F2 (two note wordings, no row change); 133 slots audited, 131 recorded + 2 no_header (besse1996 #4, kennedy2002 #1, both correct handling); noe1988 unreadable confirmed (no slots); 0 wrong fields; 2 imprecise notes
---

# Lit header batch audit: lit_h93 (2026-12-04)

## Scope

Batch lit_h93: 24 papers. IEEE prose footnote statements for 12 (rasras2009, barwicz2005, manolatou1999a, besse1996,
ramadan1998, simard2011, domenech2014, robinson2004, jinguji1996, munoz2002, doerr2011a, malik2013); numbered blocks
for 6 (liu2019f, kennedy2002, liu2017c, hammond2021, sarmientomerenguel2015, deng2016a); single unmarked blocks for 4
(yoshida2017, mekis2012, chen2017a; dai2012d as a "The author is with" footnote); grouped layout for 1 (castro2005);
unreadable 1 (noe1988). 133 slots in compare.csv (noe1988 has none), 14 papers `slots_from_header`, 146 rows.
Restricted corpus: this record names only authors, orgs, units, cities and countries; no paper text is quoted beyond
OCR garble tokens already named in the batch notes, and no contact, street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h93 --corpus lit --codes <id> --pdf`
  (all 24); output in the session scratchpad `h93_audit/show/` only.
- Page 1 rendered (pdftoppm, scratchpad only, deleted after use) for the three scans the extractor flagged
  (noe1988, besse1996 incl. a 600 dpi crop of the P5 city, kennedy2002) and for jinguji1996. Nothing from the renders
  is recorded beyond what the notes already say.
- Per slot: printed name vs the `show` author list (or the header order for the 14 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subject names, was / is now / pronoun statements, coverage of every statement that
  names an author).
- Committed lit batches grepped for each form question: Alcatel-Lucent + unit Bell Laboratories (lit_h50, h82, h86,
  h87 x3; unit-first print order) and the one-string forms (lit_h56, h76, h87, h13 / h89 slash form); deceased "was
  with" recorded as the work affiliation (lit_h50 only precedent, same handling); ETH Zurich forms (all print a city,
  none with the city only inside the org name); IEF with Université Paris-Sud and CNRS in more_orgs (lit_h10, h18,
  h64, h66, h76, pilot); Japanese "-shi" / "-mura" localities (Atsugi-shi, Yokohama-shi etc.; lit_h85 kitoh1995
  Tokai-mura with the same interleaved-line layout); VLC Photonics S.L. (lit_h80, h85, h89).
- All 146 rows of `header_rows.csv` read by paper: roles primary 141, present address 4 (besse1996 P2, P5;
  hammond2021 4; robinson2004 P2), additional 1 (liu2019f Mo Li block 2); basis prose 59, printed 52, single 29,
  grouped 6; grade A 146; locators `p.1 header` 86, `p.1 footnote` 60; org match name 128, alias 8, ror 3, unmapped 7.
  `compare.csv`: 131 `recorded`, 2 `no_header` (besse1996 #4 Melchior, kennedy2002 #1 Kennedy).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, building, bat,
  street, road, avenue, blvd, rue, route, suite, room, hall, box, P.O., cedex, campus words, each street / site token
  printed in this batch's blocks searched by its printed spelling and not repeated here, every 2+-digit token). Hits:
  the file comments, type words in notes ("street address(es)", "postal codes", "building"), the field name `campus`,
  "Alcatel" / "Patel" substring false positives, years 1988 / 1996, "DevLog-011", and the OCR token "16" inside the
  noe1988 note. No street, building number, postal code, P.O. box or e-mail text anywhere, notes included. The IEEE
  download stamps (licensed-use line) are not recorded.
- Probes on scratch copies (`h93_audit/probes/probe.py` + `v1.py` / `v2.py`, scratch `LIT_BASE`, `RunLog` redirected
  to `h93_audit/logs/`; 44 runs: base write run, 42 variants, fixed write run). BASE_W: 0 errors, 0 warnings, derived
  files byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml` (sha256 ac60372d...). Checker
  `scripts/ofc_headers.py` last modified 2026-12-02 01:41, before the extractor's check (2026-12-04 01:10), unchanged
  during the audit. md5 of every repo batch file identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h93 | 24 / 24 | 133 | 131 | 2 (besse1996 #4, kennedy2002 #1) | 0 | 0 slots; 2 notes (kennedy2002, jinguji1996) | 0 |

- Papers ok 21, partial 2 (besse1996, kennedy2002), unreadable 1 (noe1988, 3 printed authors); `slots_from_header` 14
  (exactly the papers.csv rows with `n_authors_meta` 0); `author_list_differs` 0; explicit slots 1 (hammond2021 #2,
  redundant, O1); dropped-marker entries 0; prose papers 12; unreadable authors 2; 5 unmapped org strings (7 rows).
- Per paper (slots / rows): rasras2009 12 / 12; barwicz2005 2 / 2; manolatou1999a 6 / 6; besse1996 4 / 5;
  ramadan1998 3 / 3; castro2005 6 / 6; liu2019f 3 / 4; simard2011 5 / 5; domenech2014 4 / 4; kennedy2002 2 / 1;
  liu2017c 13 / 13; hammond2021 4 / 5; yoshida2017 3 / 3; dai2012d 1 / 1; mekis2012 20 / 20; robinson2004 2 / 3;
  noe1988 0 / 0; jinguji1996 5 / 5; chen2017a 5 / 5; sarmientomerenguel2015 13 / 23; munoz2002 3 / 3; doerr2011a
  4 / 4; deng2016a 6 / 6; malik2013 7 / 7.
- Privacy findings: 0. Notes: 22 correct, 2 imprecise (F1, F2).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (133) | 133 | 0 | 0 | 0 |
| markers (131 readable authors) | 131 | 2 unreadable (besse1996 #4, kennedy2002 #1) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (146 rows) | 146 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 146 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (24) | 22 | 0 | 2 | 0 |

## Per-paper findings

- rasras2009 (12; prose, slots from header): three statements; statement 1 prints Alcatel-Lucent then Bell
  Laboratories, Murray Hill: org Alcatel-Lucent + unit Bell Laboratories (majority committed form; RA1 one-string
  "Alcatel-Lucent, Bell Laboratories" 0 errors, review-only); BAE Systems, Nashua, US; MIT, Cambridge, US. Membership
  designations not in names. RA2 (Beals on P2) 4 errors. ok.
- barwicz2005 (2; prose, slots from header): Barwicz is with RLE, MIT, Cambridge, US; Haus "deceased, was with" the
  same RLE / MIT block: recorded as P2 (affiliation of the work, D354), the deceased remark not a block (D249), as the
  only precedent lit_h50. BA1 (Haus without a block) 4 errors (D361 coverage); BA2 (Haus on P1) 5; BA3 (P2 as present
  address) 3. Two blocks with identical fields are correct (two statements, contract). ok.
- manolatou1999a (6; prose, slots from header): MIT EECS (Manolatou, Khan, Haus) and MIT Physics (Fan, Villeneuve,
  Joannopoulos), Cambridge, US; names as printed (initials for 1, 2, 5, 6). MA1 (Haus on P2) 4 errors. ok.
- besse1996 (4; partial, slots from header): render confirms the statements as extracted. P1 Besse was with IQE,
  ETH-Zurich, Switzerland (city only inside the org name: locality "", lit rule for a city inside an org name;
  BE5 locality "Zurich" 0 errors, review-only); P2 "He is now with" EPFL Department of Microengineering, Lausanne
  (present address; BE6 as affiliation 2 errors); P3 Gini and Melchior (printed "H. Melchoir" in the statement; render
  confirms the print spelling); P4 Bachmann was with IQE ETH-Zurich; P5 "He is now with" Alcatel Alsthom Recherche,
  "Marcoussi" (the 600 dpi render prints Marcoussi, so the recorded locality is as printed; BE4 "Marcoussis" 2 errors).
  Melchior readable (BE1) 2 errors: `unreadable` with the statement marker kept is required by the checker and is the
  contract form (BE2 without the marker also passes; carrying it keeps the statement consistent). BE3 (Bachmann
  without P5) 3, BE7 (Besse without P1) 4, BE8 (Gini on P4) 4. 1 `no_header`, 5 rows. ok as partial.
- ramadan1998 (3; prose): "The authors are with" Microelectronics Sciences Laboratories, Columbia University, New York,
  US; "Richard M. Osgood Jr." vs list Richard M. Osgood matched. ok.
- castro2005 (6; grouped, slots from header): render-free check in both layers: Castro, Geraghty / UA ECE, Tucson;
  Honkanen / UA Optical Sciences Center, Tucson; Greiner, Iazikov, Mossberg / LightSmyth Technologies, Inc., Eugene;
  all US (streets, suite, states, postal codes not recorded). CA1 (Honkanen on G1) 3 errors. ok.
- liu2019f (3; printed): UW ECE and UW Physics, Seattle, US; dagger = equal contribution (footnote printed on a later
  page of text.md, confirmed), asterisk = contact; symbols need no entry. LI1 (Mo Li without 2) 1 error. ok.
- simard2011 (5; prose): COPL, Department of Electrical and computer engineering (case as printed), Université Laval,
  Québec, CA; TeraXion, Québec, CA; Bédard "is with" École d'actuariat, Université Laval with no place: locality and
  country empty (SI1 country CA 2 errors; SI2 locality Québec 2 errors). S. Bédard vs list S. Bedard matched. SI3
  (Bédard on P1) 5. ok.
- domenech2014 (4; prose, slots from header): VLC Photonics S.L., Valencia, ES (lit_h80 / h85 / h89 form); Optical and
  Quantum Communications Group, iTEAM Research Institute, UPV, Valencia, ES; detached accents written with the
  intended letters (D282). DM1 (Doménech on P2) 5 errors. ok.
- kennedy2002 (2; partial, slots from header): both text layers carry an apostrophe after "Kennedy" where the render
  prints a superscript 1 (lookalike, D286d: not folded); block 1 prints no organization at all, only a city line, a
  postal code and a contact line (render). Author 1 `unreadable`: correct (KE1 readable with no markers 1 error).
  Block 2 Purdue School of Engineering and Technology, Indianapolis, no country printed (KE2 country US 2 errors);
  KE3 (Eberhart without 2) 2. Note wording imprecise: F1. 1 `no_header`, 1 row. ok as partial.
- liu2017c (13; printed): Tsinghua unit chain (national laboratory / SKL, Department of Electronic Engineering),
  Beijing, CN; Institute of Semiconductors, Chinese Academy of Sciences + unit R&D Center for Semiconductor Lighting,
  Beijing, CN. LC1 (Yan on 1) 2 errors. ok.
- hammond2021 (4; printed): Georgia Tech ECE, Atlanta; Simpetus, LLC, San Francisco; MIT Mathematics, Cambridge;
  block 4 "now at" X, the Moonshot Factory, Mountain View (present address; HA3 as affiliation 2 errors); all US.
  Oskooi carries 2 and 4 (HA2 without 4: 3 errors). HA1: without `slot: 2` the name auto-matches the list form
  Ardavan F. Oskooi (0 errors, identical rows): the explicit slot is redundant but harmless (O1). ok.
- yoshida2017 (3; single): RIEC, Tohoku University, "Sendai-shi" (hyphenated across the line in the text; "-shi" kept,
  D366 / D288 Atsugi-shi form), JP; ward printed before the city named in the note (D366), prefecture, street and
  postal code not recorded. YO1 "Sendai" / YO2 the ward both 0 errors (locality review-only, O3). ok.
- dai2012d (1; single): "The author is with" the COER / SKL / Zhejiang Provincial Key Laboratory chain, Zhejiang
  University, Hangzhou, CN; `single` with `p.1 footnote` (brackett1990 / dai2018 precedent; DA1 prose 2 errors). List
  form "Daoxin Dai A" is the D412 artefact (note says so). ok.
- mekis2012 (20; single): Luxtera, Inc., Carlsbad, US (street, state, postal code not recorded); 20 names as printed
  with initials, all matched to the list (Pinguet, Tan, De Dobbelaere included). MK1 (unprinted unit) 4 errors
  (negative control). ok.
- robinson2004 (2; prose, slots from header): Robinson "was with" UCLA EE (org University of California + campus Los
  Angeles, locality Los Angeles, US: D301 committed form; RO1 without campus 0 errors, review-only) and "He is now with"
  Nanophotonics Group, Cornell University, Ithaca, US (present address; RO2 as affiliation 2 errors; RO3 Robinson
  without P2 3 errors); Rahmat-Samii UCLA EE (P3). ok.
- noe1988 (0; unreadable, slots from header): the render prints the author line (NOÉ, HEIDRICH, HOFFMANN) and three
  legible statements (Noé was with Siemens AG, Munich; he is now with Bellcore, Red Bank; Heidrich and Hoffman with the
  Heinrich-Hertz-Institut, Berlin), but both text layers (the `--pdf` view is the same OCR layer) read the family name
  as "No6", "is" as "16" and "are" as "arc:"; the statement spells author 3 "Hoffman" in print as well. NO1 (full
  record) 8 errors: P1 subject not compatible with the author, the "now with" of the garbled next sentence falls in
  the P1 window (present-address cue), P2 and P3 verbs not found; NO2 (P1 only, authors 2-3 unreadable) 4 errors.
  "F.R.G." is not a country name the checker knows (DE needs germany / deutschland), so even a readable statement
  would carry country "". No passing record exists: `unreadable` with nothing recorded is required. The note's
  printed values (not recorded) match the render. ok as unreadable.
- jinguji1996 (5; prose, slots from header): "The authors are with" NTT Opto-Electronics Laboratories, Tokai-mura, JP.
  In both text layers the publisher identifier line is extracted between "Tokai-mura," and the district / prefecture /
  postal code / Japan line; the render prints the statement unbroken with Japan at its end, so JP is printed in the
  block (JI1 country "" 0 errors: D809 O2 gap, so the recorded JP is the precise form). "Yasuhiro Hida" written with the
  intended letters for the OCR "H[ida" (D282). Note wording says the statement is interrupted: F2. ok.
- chen2017a (5; single): ORC, University of Southampton, Southampton, GB (street, county, postal code not recorded). ok.
- sarmientomerenguel2015 (13; printed, slots from header): Universidad de Málaga + unit Departamento Ingeniería de
  Comunicaciones, ETSI Telecomunicación, Málaga, ES; Institut d'Electronique Fondamentale with more_orgs Université
  Paris-Sud and CNRS (the dash-joined UMR number, the building number and the postal code not recorded), Orsay, FR
  (lit_h10 / h64 / h66 / pilot form; SA1 without more_orgs 0 errors, review-only); National Research Council Canada,
  Ottawa, CA (province, postal code not recorded). 13 marker runs checked in both layers. SA2 (Halir on 2) 2 errors. ok.
- munoz2002 (3; prose, slots from header): "The authors are with" the group / IMCO2 Research Institute / Departamento de
  Comunicaciones chain (line-break hyphen joined), Universidad Politécnica de Valencia, Valencia, ES (ror match). ok.
- doerr2011a (4; prose, slots from header): "The authors are with" Bell Laboratories, Alcatel-Lucent, Holmdel, US: org
  Alcatel-Lucent + unit Bell Laboratories (lit_h50 / h82 / h86 / h87 form; DO1 Bell Laboratories org + Alcatel-Lucent
  more_orgs 0 errors, review-only). ok.
- deng2016a (6; printed): Peking University SKL + School chain, Beijing, CN; MIT Microphotonics Center, Cambridge, US.
  JURGEN vs list Jürgen matched. DE1 (Michel on 1) 3 errors. ok.
- malik2013 (7; prose, slots from header): statement 1 (extracted one word per line in part) Photonics Research Group,
  Ghent University, Ghent, BE (Malik, Muneeb, Pathak, Roelkens); statement 2 imec, Leuven, BE (Shimura, Van
  Campenhout, Loo). ML1 (Roelkens on P2) 4 errors. ok.

## Extractor calls (verified)

1. noe1988 unreadable: confirmed. The page render is legible, but both text layers (the `--pdf` view included) are
   OCR-garbled at the subject and both verbs; no record passes (NO1, NO2).
2. besse1996 partial: confirmed. "Melchoir" is the print spelling (render); Melchior unreadable is required (BE1); P1,
   P3, P4 ETH-Zurich with locality "" (city only inside the org name); P2 EPFL and P5 Alcatel Alsthom Recherche present
   addresses with "Marcoussi" as printed (render, BE4).
3. kennedy2002 partial: handling confirmed (lookalike marker, block 1 without an organization; KE1, KE2); note wording
   fixed in F1. Purdue School block without country: confirmed.
4. rasras2009 / doerr2011a Alcatel-Lucent + unit Bell Laboratories: confirmed for both print orders (RA1, DO1
   review-only alternatives).
5. barwicz2005 Haus "deceased, was with" recorded as the work affiliation: confirmed (lit_h50 precedent; BA1-BA3).
6. dai2012d single with `p.1 footnote`: confirmed (DA1).
7. hammond2021 slot 2: the explicit slot passes but is not needed (HA1, O1); block 4 present address confirmed (HA3).
8. robinson2004 University of California + campus Los Angeles, Cornell present address: confirmed (RO1-RO3).
9. sarmientomerenguel2015 IEF + more_orgs Université Paris-Sud, CNRS, UMR and building numbers not recorded: confirmed.
10. simard2011 Bédard block without city / country: confirmed (SI1, SI2).
11. yoshida2017 "Sendai-shi", jinguji1996 country JP: confirmed (JP printed at the end of the statement; F2 fixes only
    the note wording).
12. castro2005 grouped layout: confirmed (CA1).
13. No street, building number, postal code, P.O. box or e-mail text anywhere in the batch, notes included. Confirmed.

## Fixes (exact YAML edits)

Both are note-only; the fixed file passes `check` with 0 errors / 0 warnings and byte-identical `header_rows.csv`,
`compare.csv` and `unmapped_orgs.csv` (probe FIX_W).

- F1 kennedy2002 note (headers.yaml line 135): the text layers, not the print, carry the apostrophe, and the page
  prints no organization line for block 1 (the current wording implies an organization line lost in extraction).
  Replace
  `conference scan: author 1 marker printed as an apostrophe lookalike and block 1 prints only a city line (its organization line is in neither text layer), so author 1 is unreadable;`
  with
  `conference scan: both text layers read author 1's marker as an apostrophe lookalike (the page render prints a superscript 1) and block 1 prints no organization, only a city line (page render), so author 1 is unreadable;`
- F2 jinguji1996 note (headers.yaml line 244): the interruption is an extraction-order artefact; the render prints the
  statement unbroken. Replace
  `the statement is interrupted by a publisher line before the county, prefecture and country;`
  with
  `both text layers extract the publisher line inside the statement, before the county, prefecture and country (the page render prints the statement unbroken);`

## Observations (no YAML change)

- O1 hammond2021 #2 `slot: 2` is redundant: without it "ARDAVAN OSKOOI" auto-matches "Ardavan F. Oskooi" with
  identical rows (HA1), as lit_h34 babichev2025 Pikhtin. Harmless; the note's "(explicit slot, D369)" is accurate for
  what the YAML holds. Remove only if the coordinator prefers minimal explicit slots.
- O2 Re-record candidates once the checker reads OCR-variant statements or render-verified text: noe1988 (all three
  authors: Siemens AG, Munich P1 + Bellcore, Red Bank present address for Noé; Heinrich-Hertz-Institut für
  Nachrichtechnik Berlin GmbH, Berlin for Heidrich and Hoffmann), besse1996 #4 Melchior (IQE, ETH-Zurich), kennedy2002
  #1 only if a block without an organization ever becomes recordable (it does not today).
- O3 Known checker gaps reconfirmed, all review-only: locality only checked as a substring of the block window (BE5
  "Zurich" inside "ETH-Zurich", YO1 "Sendai", YO2 the ward all pass); printed country recorded empty passes (JI1, D809
  O2); one-string vs org + unit and dropped more_orgs pass (RA1, DO1, SA1); campus omission passes (RO1).
- O4 D412 author-list correction candidate: dai2012d "Daoxin Dai A" (same artefact as the D426 piggott2015 / a2011 /
  a2013 entries).

## Lists for the coordinator

- Re-record list: noe1988, besse1996 #4, kennedy2002 #1 (O2).
- D412 candidates: dai2012d (O4).
- Org round (5 unmapped strings, 7 rows): Alcatel Alsthom Recherche, FR (besse1996); LightSmyth Technologies, Inc., US
  (3 rows, castro2005); Purdue School of Engineering and Technology, no country (kennedy2002); Simpetus, LLC, US and
  X, the Moonshot Factory, US (hammond2021).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE_W | none | 0 errors, 0 warnings; derived files byte-identical | batch as written |
| NO1 / NO2 | noe1988 full prose record / P1 only, authors 2-3 unreadable | 8 / 4 errors | unreadable required |
| BE1 / BE2 | Melchior readable / unreadable without P3 | 2 / 0 errors | unreadable required; marker optional |
| BE3 / BE7 / BE8 | Bachmann without P5 / Besse without P1 / Gini on P4 | 3 / 4 / 4 errors | statement subjects verified |
| BE4 / BE5 / BE6 | locality Marcoussis / P1 locality Zurich / P2 as affiliation | 2 / 0 / 2 errors | as-printed city required; O3; cue verified |
| KE1 / KE2 / KE3 | Kennedy readable without markers / Purdue country US / Eberhart without 2 | 1 / 2 / 2 errors | partial handling verified |
| HA1 / HA2 / HA3 | no explicit slot / Oskooi without 4 / block 4 as affiliation | 0 / 3 / 2 errors | O1; markers and cue verified |
| BA1 / BA2 / BA3 | Haus without block / Haus on P1 / P2 as present address | 4 / 5 / 3 errors | was-with block required |
| DA1 | dai2012d prose P1 | 2 errors | single required |
| SI1 / SI2 / SI3 | P3 country CA / P3 locality Québec / Bédard on P1 | 2 / 2 / 5 errors | empty place verified |
| RO1 / RO2 / RO3 | no campus / P2 as affiliation / Robinson without P2 | 0 / 2 / 3 errors | O3; present address verified |
| SA1 / SA2 | IEF without more_orgs / Halir on 2 | 0 / 2 errors | O3; markers verified |
| YO1 / YO2 / JI1 | Sendai / ward as locality / jinguji country "" | 0 / 0 / 0 errors | O3 |
| RA1 / RA2 / DO1 | one-string org / Beals on P2 / Bell Laboratories as org | 0 / 4 / 0 errors | review-only forms; subject verified |
| CA1 / LI1 / MA1 / ML1 / DE1 / LC1 / DM1 | one author moved or marker removed | 3 / 1 / 4 / 4 / 3 / 2 / 5 errors | markers and subjects verified |
| MK1 | unprinted unit on mekis2012 | 4 errors | negative control |
| FIX_W | F1 + F2 applied | 0 errors, 0 warnings; derived files byte-identical | fixes safe |
