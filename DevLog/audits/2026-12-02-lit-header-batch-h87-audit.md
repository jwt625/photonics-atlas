---
title: Fresh-context audit of the lit author-affiliation batch lit_h87 (29 papers)
date: 2026-12-02
mode: read-only on the batch (wrote only this record and scratchpad show dumps / page renders / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h87/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 through D888 (D352-D369, D380, D412, D416, D426, D442, D572, D756, D809, D882, D886, D888); D249, D285, D287, D288, D301 from DevLog-008; format from the lit_h81 audit
verdict: GO with F1 (piels2013: the two pronoun present-address statements are now recordable and required by D361; 2 rows added, both map); 192 slots audited, 187 recorded + 5 no_header (chen2010b x4 unreadable scan, brackett1990 #1 unreadable author line), all correct handling; 0 wrong fields; 1 gap (piels2013 #1, #2 present addresses, F1); 1 imprecise note (piels2013, replaced by F1)
---

# Lit header batch audit: lit_h87 (2026-12-02)

## Scope

Batch lit_h87: 29 papers. IEEE prose footnote statements for 18 (doerr2012, halir2018, liow2009, doerr2009, kopp2011,
manolatou1999, vivien2006, cardenas2014, lee2013, piels2013, zirngibl1992, horikawa2018, augustin2017, adar1993,
chen2011a, he1998, okuno1999, heyn2013), single unmarked blocks for 6 (roelkens2007a, saber2018, zhu2010, xu2021f,
plus brackett1990 and hibino2002 as "The author is with" single-author footnotes), numbered blocks for 4 (wade2015,
zheng2010, dwivedi2015, dong2010c), 1 unreadable image-only scan (chen2010b). 192 slots (compare.csv), 12 papers
`slots_from_header`; 210 rows. Restricted corpus: this record names only authors, orgs, units, cities and countries;
no paper text is quoted and no contact, street, building, site, postal or box text is copied (such spans are named by
type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h87 --corpus lit --codes <id> --pdf`
  (all 29); output in the session scratchpad `h87_audit/show/` only. Page 1 of chen2010b and brackett1990 rendered
  with pdftoppm (`h87_audit/render/`) and looked at.
- Per slot: printed name vs the `show` author list (or the header order for the 12 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, skip spans, city,
  country); role; locator; notes; prose statements (subject names, verb, was / is now / pronoun / clause statements,
  coverage of every statement that names an author).
- Committed lit batches grepped for each form question: Bell Labs forms (Alcatel-Lucent + unit Bell Laboratories 7,
  Alcatel-Lucent Bell Laboratories 5, AT&T Bell Laboratories 6, AT & T Bell Laboratories 1), CEA + unit LETI (7) and
  INL + INSA forms, Institut d'Electronique Fondamentale + Universite Paris-Sud forms, C2N with CNRS / Paris-Sud /
  Paris-Saclay in more_orgs, campus forms (University of Colorado + Boulder 25, UC + Berkeley locality Berkeley 15
  vs "" 1, UCSB "was with ... Santa Barbara." with locality Santa Barbara and country "" in lit_h72), IBM Systems and
  Technology Group + unit Microelectronics Division (committed precedent), Sun Microsystems + unit Physical Sciences
  Center (2), `skip_between` values (D380 site / building names, 15 committed), DTU Fotonik and Aurrion forms, the
  singular "The author is with" single-block form (lit_h46, h64, h72, h82-h85).
- All 210 rows of `header_rows.csv` read by paper: roles primary 198, additional 8, present address 4; basis prose
  154, printed 39, single 17; grade A 210; locators `p.1 footnote` 155, `p.1 header` 55; org match name 122, alias
  48, ror 18, alias:no_parenthetical 6, unmapped 16. `compare.csv`: 187 `recorded`, 5 `no_header` (chen2010b #1-#4,
  brackett1990 #1).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, 3+-digit numbers, street, road,
  avenue, drive, boulevard, suite, building, room, hall, box, P.O., cedex, mail, phone, fax, UMR number, and every
  street, site, campus, park and postal token printed in this batch's blocks, searched by its printed spelling and
  not repeated here). Hits: the file comments; type words in notes ("street address(es)", "postal code(s)",
  "Cedex designations", "UMR number", "site name", "campus name", "technology park name"); 4-digit years and
  decision ids; the campus site name in halir2018 `skip_between` (verified, never stored in rows; D380 form). US
  state abbreviations appear only in the chen2010b note ("Holmdel, NJ, USA", "Murray Hill, NJ, USA"), the same form as
  the committed lit_h81 tkach1986 note. No contact, URL, postal code, street, building, P.O. box or e-mail text
  anywhere, notes included.
- Download stamps: page 1 of the IEEE scans carries a licensed-use stamp naming a university (both layers / renders).
  Not recorded anywhere. Confirmed.
- Probes on scratch copies (`h87_audit/probes/probe.py` + `variants.py`, scratch `LIT_BASE`, `RunLog` redirected to
  `h87_audit/logs/`; 37 runs: 34 variants, two base write runs, one fix write run). md5 of every repo batch file
  identical before and after the audit; `check_stamp.txt` matches `headers.yaml` (sha256 7066b718...).
- Checker moved during the audit (O1): `scripts/ofc_headers.py` (uncommitted D886 work plus a new pronoun-subject
  change) was modified at 01:24:49 and again at 01:26:46, after the extractor's stamped check at 01:22:13 (0 errors,
  4 warnings). BASE_W at 01:25 (01:24:49 version): 4 errors, all piels2013 (both pronoun statements named an author
  and were not recorded, D361). BASE_W2 at 01:35 (01:26:46 version, the pronoun-subject rule applied only to
  recorded blocks): 0 errors, 4 warnings, derived files byte-identical to the stamped ones. All 34 variants and FIX1_W
  ran on the 01:26:46 version.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h87 | 29 / 29 | 192 | 185 | 5 (chen2010b #1-#4, brackett1990 #1) | 2 (piels2013 #1, #2 present addresses, F1) | 0 | 0 |

- Papers ok 27, partial 1 (brackett1990), unreadable 1 (chen2010b); `slots_from_header` 12 (doerr2009, zhu2010,
  zirngibl1992, adar1993, chen2011a, zheng2010, he1998, dwivedi2015, hibino2002, okuno1999, heyn2013, dong2010c:
  exactly the papers.csv rows with `n_authors_meta` 0); `author_list_differs` 0; explicit slots 4 (vivien2006 #2,
  #6, #7, #8; the 4 warnings); present addresses 4 rows (vivien2006 P3, P5; cardenas2014 P3; piels2013 P5), 6 after
  F1; additional rows 8 (halir2018 P2 x4, liow2009 P3, P5, P6, dwivedi2015 block 3); dropped markers 0; prose
  papers 18; unreadable authors 1 (brackett1990 #1); 6 unmapped org strings (16 rows).
- Per paper (slots / rows): roelkens2007a 3 / 3; chen2010b 4 / 0; doerr2012 3 / 3; halir2018 8 / 15; liow2009 8 / 11;
  doerr2009 9 / 9; kopp2011 5 / 6; wade2015 8 / 8; manolatou1999 6 / 6; saber2018 3 / 3; vivien2006 9 / 18; zhu2010
  7 / 7; cardenas2014 6 / 7; brackett1990 1 / 0; lee2013 14 / 14; piels2013 5 / 6 (8 after F1); zirngibl1992 3 / 3;
  horikawa2018 11 / 11; augustin2017 14 / 14; adar1993 5 / 5; chen2011a 5 / 5; xu2021f 3 / 3; zheng2010 12 / 12;
  he1998 6 / 6; dwivedi2015 5 / 6; hibino2002 1 / 1; okuno1999 6 / 6; heyn2013 9 / 9; dong2010c 13 / 13.
- Privacy findings: 0. Notes: 28 correct, 1 imprecise (piels2013, rewritten by F1).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (192) | 192 | 0 | 0 | 0 |
| markers (187 readable authors) | 185 | 2 (piels2013 #1, #2 present-address statements not recorded, F1) + 5 unreadable / no author line | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (210 rows) | 210 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 210 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (29) | 28 | 0 | 1 (piels2013, F1) | 0 |

## Per-paper findings

- roelkens2007a (3; single): Ghent University – IMEC (en dash kept as printed, D426) with PRG (INTEC), Ghent, BE
  ("Belgium" printed after the street and postal code). ok.
- chen2010b (4; unreadable): image-only scan; text.md and the PDF text layer hold only the copyright stamp line
  (confirmed). The page render prints the four names and three statements exactly as the note lists them (L. Chen and
  C. R. Doerr with Bell Laboratories, Alcatel-Lucent, Holmdel; Y.-K. Chen same org, Murray Hill; T.-Y. Liow with
  Institute of Microelectronics after a science-park site name, Singapore). The note holds names, orgs, cities,
  countries and the state abbreviation NJ only (no street, postal code or e-mail); the site is named by type. Nothing
  recorded, 4 slots `no_header`: dumon2004a (D756) handling. ok.
- doerr2012 (3; prose): "The authors are with" Bell Laboratories, Alcatel-Lucent, Holmdel, US: org Alcatel-Lucent,
  unit Bell Laboratories (committed majority for the comma form). Lawrence L. Buhl vs list L. L. Buhl matched. ok.
- halir2018 (8; prose, capitals): statement 1 (four authors) unit chain Departamento de Ingeniería de
  Comunicaciones, ETSI Telecomunicación, then the campus site name, then Universidad de Málaga, Málaga, ES:
  `skip_between` carries the campus name (D380 site-name form; HA1 without it 2 errors, unit / org not contiguous);
  "and also with" Bionand Center for Nanomedicine and Biotechnology (technology-park name not recorded), Málaga, ES as
  clause block P2 (HA3 without `clause` 4 errors; HA2 Halir without P2 2 errors). Statement 2 C2N with CNRS, Univ.
  Paris-Sud, University of Paris-Saclay in more_orgs, Orsay (first printed city; C2N acronym and Cedex not copied),
  FR: the committed C2N form. ORC University of Southampton, GB ("U.K."); NRC Canada, Ottawa, CA. J. GONZALO
  WANGÜEMERT-PÉREZ vs list Juan Gonzalo matched by name; DANIEL BENEDIKOVIC vs Benedikovič folded. ok.
- liow2009 (8; prose): statement 1 (six authors) Institute of Microelectronics, Singapore, SG (A*STAR parent not
  copied); statement 2 Song IME + clause SKL on Integrated Opto-Electronics, College of Electronic Science and
  Engineering, Jilin University, Changchun, CN; statement 3 Kwong printed "is with the with the": `skip_prefix: "with
  the"` (LI1 without it 12 errors) + clause National University of Singapore; pronoun statement 4 "He is also with"
  Republic Polytechnic, Singapore, SG, additional (LI2 Kwong without P6 3 errors; LI3 P6 as present address 2
  errors). Jun-Feng Song / Ming-Bin Yu vs list Junfeng / Mingbin matched. ok.
- doerr2009 (9; prose, slots from header): three statements, the third extracted one word per line in the text
  layer: Alcatel-Lucent + Bell Laboratories, Holmdel (Doerr, Winzer, Chandrasekhar, L. Chen) and Murray Hill (Y.-K.
  Chen, Rasras), US; Institute of Microelectronics (science-park site name after it, not recorded), Singapore, SG.
  Header order matches the YAML order. DO1 (Y.-K. Chen on P1) 4 errors. ok.
- kopp2011 (5; prose): CEA, LETI and then a campus name (not recorded), Grenoble, FR: org CEA unit LETI (committed form,
  7); Orobtchouk "is with" Institut des Nanotechnologies de Lyon, its UMR number (not recorded), INSA de Lyon,
  Villeurbanne, FR: INL org + INSA de Lyon in more_orgs (D285; the committed lit form with INSA spelled out in
  more_orgs). KO1 (more_orgs dropped) 0 errors: review-only. Regis Orobtchouk / Emmanuel Augendre vs list initials
  matched. ok.
- wade2015 (8; printed): University of Colorado Boulder (org + campus Boulder, locality Boulder; 25 committed rows),
  ECE department, US; MIT RLE, Cambridge, US; University of California, Berkeley (org + campus Berkeley, locality
  Berkeley: the 15-row majority form), EECS, US. Asterisk = corresponding author. Amir Atabaki / Rajeev Ram /
  Vladimir Stojanović vs list longer forms matched by name. WA1 (block 3 locality "") 0 errors (review-only), WA2
  (Atabaki on 1) 2 errors. ok.
- manolatou1999 (6; prose): two MIT statements, EECS (Manolatou, Haus) and Physics (Johnson, Fan, Villeneuve,
  Joannopoulos), Cambridge, US. MA1 (Haus on P2) 4 errors. ok.
- saber2018 (3; single, capitals): McGill ECE, Montreal, CA. ok.
- vivien2006 (9; prose): P1 five authors IEF with Universite Paris-Sud (more_orgs, committed form), Orsay, FR;
  Lardenois "was with" IEF (P2) + "He is now with" CEA/LETI, Grenoble, FR (P3, present address; VI2 as affiliation 2
  errors); Grillot "was with" IEF (P4) + "He is now with" Laboratoire d'Etudes des Nanostructures a Semiconducteurs
  (unit, printed before the org), Institut National des Sciences Appliquees, city printed "Strasbourgh" (copied as
  printed), FR (P5; VI3 Grillot without P5 3 errors); Fédéli and El Melhaoui CEA/LETI, Grenoble, FR (P6). The
  funding sentence names orgs without author subjects: correctly not recorded. Explicit slots #2 Pascal, #6 Grillot,
  #7 Laval, #8 Fedeli: the list holds the family name only, the printed full names carry it (name-part variant,
  D287); VI1 (Pascal without `slot`) 2 errors (no match, slot 2 left unmatched), so the explicit slots are required.
  ok; D426 review list and D412 list-artefact candidate.
- zhu2010 (7; single, slots from header): OFS Labs, Somerset, US (street, state, postal code not recorded); "F. V.
  Dimarcello" split across a line, folded. Asterisk = contact line. ok.
- cardenas2014 (6; prose): Cornell ECE, Ithaca, US (P1); Luo "was with" Cornell ECE (P2) + "He is now with" the
  Institute of Microelectronics, "Singapore" plus a postal code (P3 present address, locality Singapore, country SG;
  CA1 as affiliation 2 errors); Morton Photonics Inc., West Friendship, US; Lipson ECE + Kavli Institute (unit chain,
  extracted one word per line), Cornell University, Ithaca, US. Name forms (Cardenas, Kevin Luke, Michal Lipson)
  matched. ok.
- brackett1990 (1; partial): 1990 scan; the author line is in neither text layer (confirmed: title, then the
  abstract); the render prints "CHARLES A. BRACKETT" with a membership designation, which is the recorded name
  (lit_h81 F3 / D882 render-name precedent). The footnote "The author is with" Bell Communications Research,
  Morristown, NJ with a postal code and no country: single block, country "", locator `p.1 footnote` (lit_h46 /
  h64 / h72 singular-subject precedent). BR1 (author readable) 3 errors: the name cannot be found in either layer, so
  `unreadable` is the only passing record; BR2 (name in list form) 0 errors (name not checked for unreadable
  authors). No rows; 1 `no_header`. ok as partial.
- lee2013 (14; prose): statement 1 (13 authors) IBM T. J. Watson Research Center, Yorktown Heights (then "New York,
  NY"), US; Shank "is with" IBM Systems and Technology Group with Microelectronics Division printed after it
  (hyphenated across a line), Essex Junction, US: unit Microelectronics Division (the committed lit form for the same
  string; LE1 without unit 0 errors, review-only). Renato Rimolo-Donadio / Edward Kiewra vs list matched. ok.
- piels2013 (5; prose): seven statements in printed order: Piels "was with" UC, Santa Barbara (no city or country
  beyond the campus) then "She is now with" DTU Fotonik, Technical University of Denmark, Kgs. Lyngby, Denmark;
  Bauters "was with" UC, Santa Barbara then "He is now with" Aurrion, Inc. (a street address follows), Goleta, USA;
  Davenport and Bowers ECE UCSB, US; Heck "was with" University of California Santa Barbara, Santa Barbara, USA then
  "He is now with" Aarhus University, Aarhus, Denmark. The extractor recorded only Heck's present address (P5) and
  explained the other two as a checker gap. With the checker at 01:26:46, the pronoun subject is resolved for
  recorded blocks: the two statements are recordable (FIX1_W 0 errors, 0 new warnings) and their checks are real
  (PI2 DTU block as affiliation 2 errors; PI3 Bauters without the Aurrion marker 3 errors). D361 requires every
  statement that names an author to be recorded, so the two present addresses are a gap: F1. The was-with blocks'
  locality "Santa Barbara" with country "" (campus printed once, statement ends) is the lit_h72 committed form (PI6
  locality "" 0 errors, review-only; PI7 country US 2 errors, so "" is required). Note imprecise: "statements 1 and
  2" counts only the was-with statements while "statement 4" counts the pronoun statements too (F1 rewrites it).
- zirngibl1992 (3; prose, slots from header): 1992 scan, page 1 begins with the end of the preceding paper; "The
  authors are with" AT & T Bell Laboratories (spaced ampersand as printed; 1 committed row), the laboratory site name
  hyphenated across an interleaved log-number line (not recorded), Holmdel, no country (ZI1 country US 2 errors). ok.
- horikawa2018 (11; prose): AIST, Tsukuba, JP (Horikawa); PETRA, Tsukuba, JP (ten authors). ORCID icons break the
  author line, folded. ok.
- augustin2017 (14; prose): SMART Photonics, Eindhoven, NL; Institute for Photonic Integration (unit), Eindhoven
  University of Technology, Eindhoven (hyphenated), NL; VPI Photonics, Berlin, DE; PhoeniX Software, Enschede, NL.
  List forms (Steven E. F. Kleijn, Huub P. M. M. Ambrosius, Sergei F. Mingaleev) matched. AU1 (Latkowski on P1) 4
  errors. ok.
- adar1993 (5; prose, slots from header): AT&T Bell Laboratories, Murray Hill, no country. ok.
- chen2011a (5; prose, slots from header): two statements naming "Alcatel-Lucent Bell Laboratories" (one string,
  committed form 5): Holmdel and Murray Hill, US. ok.
- xu2021f (3; single, capitals): COER + SKL for Modern Optical Instrumentation, Zhejiang University (campus site name
  before Hangzhou, not recorded), Hangzhou, CN. List slot 2 "Daoxin Dai A" (D412 artefact). ok.
- zheng2010 (12; printed, slots from header): Sun Microsystems + unit Physical Sciences Center (committed form 2),
  San Diego, US; Luxtera Inc., Carlsbad, US. Asterisk = contact line. ok.
- he1998 (6; prose, slots from header): NRC of Canada + unit Institute for Microstructural Sciences, Ottawa, CA. ok.
- dwivedi2015 (5; printed, slots from header): block 1 PRG, Ghent University-imec, then the department and the
  NB-Photonics centre (printed after the org, not recorded, lit_h01 precedent), Ghent, BE; block 2 IMEC, Leuven, BE
  (street not recorded); block 3 opens with the cue "Also with:" Luceda Photonics, Dendermonde, BE: additional
  affiliation (D886; DW1 as present address 2 errors, DW2 Bogaerts without 3: 1 error). ok.
- hibino2002 (1; single, slots from header): "The author is with" NTT Photonics Laboratories (unit), NTT Corporation,
  Kanagawa (prefecture only, locality ""), JP. HB1 (locality Kanagawa) 0 errors: known prefecture gap; "" is the
  D288 value. ok.
- okuno1999 (6; prose, slots from header): NTT Opto-Electronics Laboratories and NTT Global Business Headquarters,
  both Ibaraki-ken (prefecture, locality ""), JP. OK1 (Nagase on P1) 5 errors. ok.
- heyn2013 (9; prose, slots from header): statement 1 names P. De Heyn, M. Vanslembrouck, W. Bogaerts, D. Van
  Thourhout: Vanslembrouck is not in the printed author line, so he has no slot and is correctly not recorded; PRG,
  Department of Information Technology, Ghent University-IMEC (across a line), Ghent, BE; statement 2 Interuniversity
  Microelectronics Center (IMEC), Leuven, BE. HE1 (Bogaerts on P2) 4 errors. ok.
- dong2010c (13; printed, slots from header): Kotura Inc., Monterey Park (street not recorded), US; Telcordia
  Technologies, Red Bank, US. ZH1 (Asghari on 2) 2 errors. ok.

## Extractor calls (verified)

1. chen2010b unreadable (image-only scan) with values only in the note: confirmed against the render; the note holds
   no street, postal code or e-mail (site named by type). brackett1990 partial: confirmed (author line absent from
   both layers; BR1 3 errors); "The author is with" recorded single: confirmed (singular-subject precedent).
2. piels2013 present-address statements of authors 1 and 2 not recorded as a checker gap: not confirmed with the
   checker as it stands at 01:26:46; they record cleanly and D361 requires them (F1). Same pattern as lit_h86
   rabiei2002 (re-record list).
3. halir2018 campus site name in `skip_between` and Bionand clause block: confirmed (HA1, HA3). liow2009 `skip_prefix:
   "with the"` for the doubled words: confirmed (LI1). Kwong pronoun "He is also with" Republic Polytechnic as an
   additional affiliation: confirmed (LI2, LI3). lee2013 Microelectronics Division as unit printed after the org:
   confirmed (committed form for the same string). dwivedi2015 block 3 "Also with:" additional (D886): confirmed
   (DW1). heyn2013 M. Vanslembrouck in statement 1, not in the author line: confirmed, nothing recorded for him.
4. Org conventions: Alcatel-Lucent + unit Bell Laboratories (doerr2012, doerr2009), one-string Alcatel-Lucent Bell
   Laboratories (chen2011a): both committed forms, confirmed. kopp2011 CEA + LETI, INL without the UMR number + INSA
   de Lyon in more_orgs: confirmed. wade2015 / piels2013 university + campus: confirmed (D301 / D756 forms).
5. vivien2006 explicit slots #2, #6, #7, #8 against family-name-only list entries: confirmed (D287 name-part
   variant; VI1 shows they are required).
6. No street, building, postal code, P.O. box or e-mail text anywhere in the batch, notes included; download stamps
   not recorded. Confirmed.

## Fixes (exact YAML edits)

All in `data/_staging/people/lit_headers/lit_h87/headers.yaml`.

F1 (piels2013, D361: record the two pronoun present-address statements; markers renumbered in printed statement
order). Lines 229-239, replace

```
    - {marker: "P1", basis: prose, org: "University of California", campus: "Santa Barbara", locality: "Santa Barbara", country: "", locator: "p.1 footnote"}
    - {marker: "P2", basis: prose, org: "University of California", campus: "Santa Barbara", locality: "Santa Barbara", country: "", locator: "p.1 footnote"}
    - {marker: "P3", basis: prose, org: "University of California", campus: "Santa Barbara", unit: "Department of Electrical and Computer Engineering", locality: "Santa Barbara", country: "US", locator: "p.1 footnote"}
    - {marker: "P4", basis: prose, org: "University of California", campus: "Santa Barbara", locality: "Santa Barbara", country: "US", locator: "p.1 footnote"}
    - {marker: "P5", basis: prose, role: present_address, org: "Aarhus University", locality: "Aarhus", country: "DK", locator: "p.1 footnote"}
  authors:
    - {name: "Molly Piels", markers: ["P1"]}
    - {name: "Jared F. Bauters", markers: ["P2"]}
    - {name: "Michael L. Davenport", markers: ["P3"]}
    - {name: "Martijn J. R. Heck", markers: ["P4", "P5"]}
    - {name: "John E. Bowers", markers: ["P3"]}
```

with

```
    - {marker: "P1", basis: prose, org: "University of California", campus: "Santa Barbara", locality: "Santa Barbara", country: "", locator: "p.1 footnote"}
    - {marker: "P2", basis: prose, role: present_address, org: "Technical University of Denmark", unit: "DTU Fotonik", locality: "Kgs. Lyngby", country: "DK", locator: "p.1 footnote"}
    - {marker: "P3", basis: prose, org: "University of California", campus: "Santa Barbara", locality: "Santa Barbara", country: "", locator: "p.1 footnote"}
    - {marker: "P4", basis: prose, role: present_address, org: "Aurrion, Inc.", locality: "Goleta", country: "US", locator: "p.1 footnote"}
    - {marker: "P5", basis: prose, org: "University of California", campus: "Santa Barbara", unit: "Department of Electrical and Computer Engineering", locality: "Santa Barbara", country: "US", locator: "p.1 footnote"}
    - {marker: "P6", basis: prose, org: "University of California", campus: "Santa Barbara", locality: "Santa Barbara", country: "US", locator: "p.1 footnote"}
    - {marker: "P7", basis: prose, role: present_address, org: "Aarhus University", locality: "Aarhus", country: "DK", locator: "p.1 footnote"}
  authors:
    - {name: "Molly Piels", markers: ["P1", "P2"]}
    - {name: "Jared F. Bauters", markers: ["P3", "P4"]}
    - {name: "Michael L. Davenport", markers: ["P5"]}
    - {name: "Martijn J. R. Heck", markers: ["P6", "P7"]}
    - {name: "John E. Bowers", markers: ["P5"]}
```

and replace the note on line 227 with

```
  note: "affiliations printed as first-page footnote statements (prose); authors 1, 2 and 4 each have a was with statement (University of California, Santa Barbara; org + campus, D301) followed by a pronoun present-address statement (She / He is now with): P2 DTU Fotonik, Technical University of Denmark, Kgs. Lyngby, DK; P4 Aurrion, Inc., Goleta, US; P7 Aarhus University, Aarhus, DK; the was with statements of authors 1 and 2 print no city or country beyond the campus (country empty); the Aurrion statement prints a street address (not recorded); membership designations in the author line; states and postal codes not recorded"
```

Probe of the batch with F1 applied (FIX1_W, write run on a scratch copy, checker version 01:26:46): 0 errors, 4
warnings (the vivien2006 explicit slots); rows 210 -> 212 (piels2013 #1 Technical University of Denmark / DTU
Fotonik, Kgs. Lyngby, DK, present address, `org_technical_university_of_denmark`; #2 Aurrion, Inc., Goleta, US,
present address, `org_aurrion`); the other piels2013 rows change only their marker labels; `compare.csv`
present_address true for piels2013 #1 and #2 (outcomes unchanged: 187 recorded, 5 no_header); `unmapped_orgs.csv`
unchanged (6 strings). After applying, re-run `uv run python scripts/ofc_headers.py check lit_h87 --corpus lit` with
the final checker (O1).

No other fix: no slot, marker, role, locator or other block field or note is wrong.

## Observations (no YAML change)

- O1 The checker changed twice during this audit (01:24:49, 01:26:46; uncommitted). With the 01:24:49 version the
  batch as written fails 4 errors (piels2013 pronoun statements unrecorded); with 01:26:46 it passes and F1 passes.
  The stamped derived files came from the pre-01:24 version. The coordinator should apply F1 and re-check once the
  checker change is final; lit_h86 rabiei2002 #4 (pronoun present address) can now be re-recorded the same way.
- O2 Known checker gaps reconfirmed, all review-only: a printed country recorded empty passes (PI5 Aurrion country
  "", CA2 cardenas2014 P3 country ""; D809 O2); a prefecture as locality passes (HB1; D572); a dropped more_orgs
  member (KO1) or unit (LE1) passes; the campus-city locality is not enforced (PI6, WA1).
- O3 Campus printed once with no separate city: piels2013 P1 / P3 (and lit_h72) record locality = campus, while
  lit_h81 behroozpour2017 ("University of California at Berkeley") records locality "". Both pass; a one-line
  contract rule would settle it (candidate: locality = the campus place when the campus name is a city).
- O4 `show` contact masking leaves line-wrapped local-part / domain fragments in its terminal output (kopp2011,
  augustin2017, liow2009, horikawa2018). Scratchpad only; nothing reaches the batch (h81 O4).
- O5 vivien2006 P5 city printed "Strasbourgh" (misprint in the source), copied as printed; the org is printed as the
  bare "Institut National des Sciences Appliquees" without a city qualifier, which the org round must resolve from the
  printed place, not from outside knowledge.
- O6 halir2018 note mentions "states" though no state is printed (province ON only); harmless, not fixed.

## Lists for the coordinator

- Re-record list: lit_h86 rabiei2002 #4 present address (O1); piels2013 is handled by F1.
- D426 review list: vivien2006 #2 Daniel Pascal / "Pascal", #6 Frédéric Grillot / "Grillot", #7 Suzanne Laval /
  "Laval", #8 Jean-Marc Fédéli / "Fedeli".
- D412 author-list correction candidates: vivien2006 family-name-only list entries (#2, #6, #7, #8); xu2021f #2
  "Daoxin Dai A".
- Org round (6 unmapped strings, 16 rows; unchanged by F1): INSA de Lyon (kopp2011); Institut National des Sciences
  Appliquees + Laboratoire d'Etudes des Nanostructures a Semiconducteurs (vivien2006, O5); NTT Global Business
  Headquarters (okuno1999); OFS Labs (7 rows, zhu2010); Republic Polytechnic (liow2009); Telcordia Technologies (5
  rows, dong2010c).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE_W (checker 01:24:49) | none | 4 errors (piels2013 pronoun statements unrecorded) | checker moved after the stamp (O1) |
| BASE_W2 (checker 01:26:46) | none | 0 errors, 4 warnings; derived files byte-identical to the stamped ones | batch as written |
| PI1 / FIX1_W | F1 | 0 errors, 4 warnings; rows 212 | F1 passes |
| PI2 / PI3 | DTU block as affiliation / Bauters without P4 | 2 / 3 errors | new blocks verified |
| PI4 / PI5 / PI6 / PI7 | Lyngby / Aurrion country "" / P1 locality "" / P1 country US | 0 / 0 / 0 / 2 errors | locality and empty-country gaps; "" required for P1 |
| LI1 / LI2 / LI3 | no skip_prefix / Kwong without P6 / P6 as present address | 12 / 3 / 2 errors | skip span, pronoun statement and role verified |
| HA1 / HA2 / HA3 | no skip_between / Halir without P2 / P2 not clause | 2 / 2 / 4 errors | campus skip span and clause verified |
| BR1 / BR2 | Brackett readable / list-form name | 3 / 0 errors | unreadable required; name not checked |
| VI1 / VI2 / VI3 | Pascal without slot / P3 as affiliation / Grillot without P5 | 2 / 2 / 3 errors | explicit slots required; roles verified |
| DW1 / DW2 | block 3 present address / Bogaerts without 3 | 2 / 1 errors | "Also with" cue verified |
| CA1 / CA2 | Luo P3 as affiliation / P3 country "" | 2 / 0 errors | cue verified; empty-country gap |
| LE1 / KO1 / WA1 / HB1 | unit dropped / more_orgs dropped / Berkeley locality "" / Kanagawa locality | 0 / 0 / 0 / 0 errors | review-only fields |
| WA2 / ZI1 | Atabaki on 1 / zirngibl1992 country US | 2 / 2 errors | markers and empty country verified |
| DO1 / AU1 / MA1 / OK1 / HE1 / ZH1 | one author moved to another block | 4 / 4 / 4 / 5 / 4 / 2 errors | statement subjects and markers verified |
