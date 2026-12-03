---
title: Fresh-context audit of the lit author-affiliation batch lit_h90 (25 papers)
date: 2026-12-02
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h90/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 through D916 (D352-D369, D380, D412, D426 G6, D442, D779, D868, D882, D886, D888); D249, D285, D287, D288, D301 from DevLog-008; format from the lit_h87 audit
verdict: GO, no required fix; 170 slots audited, 166 recorded + 4 no_header (rabiei2013 #1, #2, #4, #5: D426 G6 handling, correct); 0 wrong fields; 0 gaps to record; 0 imprecise notes; 1 precedent question for the coordinator (O1: rabiei2013 #3 readable with a dropped affiliation marker, kues2017 form, vs the lit_h79 foster2011 unreadable form)
---

# Lit header batch audit: lit_h90 (2026-12-02)

## Scope

Batch lit_h90: 25 papers. Numbered blocks for 10 (dong2012, lin2024a, labroille2014, jiang2015, xue2016, rabiei2013,
griffith2012, xiong2015, carroll2013, maegami2015), IEEE prose footnote statements for 13 (lee2008, thomson2010a,
watanabe2017, yang2009, arafin2017, pavarelli2015, wang2005, vermeulen2012, poon2009, seok2015, suzuki2019, janz2004,
brouckaert2008), single unmarked blocks for 2 (lu2012; dai2018 as a "The author is with" single-author footnote).
170 slots (compare.csv), 6 papers `slots_from_header`; 179 rows. Restricted corpus: this record names only authors,
orgs, units, cities and countries; no paper text is quoted and no contact, street, building, site-code, postal or box
text is copied (such spans are named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h90 --corpus lit --codes <id> --pdf`
  (all 25; xiong2015 also with `--pages 2`); output in the session scratchpad `h90_audit/show/` only.
- Per slot: printed name vs the `show` author list (or the header order for the 6 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subject names, was / is now / pronoun statements, coverage of every statement that
  names an author).
- Masked contact lines: the first character of each contact line in `text.md` read without printing the line
  (xue2016 lines start with 3 and 4; maegami2015 with 2 and 3; rabiei2013 with 3 and the asterisk; dong2012 and
  carroll2013 with the asterisk). This confirms the extractor's contact-marker calls without exposing any address.
- Committed lit batches grepped for each form question: Bell Labs forms (Alcatel-Lucent + unit Bell Labs 3 incl.
  lit_h64; Alcatel-Lucent + unit Bell Laboratories in lit_h50 / lit_h86; one-string Alcatel-Lucent Bell Labs 1), CEA
  forms (CEA + unit LETI 27; CEA-LETI 5, CEA-Leti 6, CEA/LETI-Minatec in lit_h21 more_orgs, CEA-LETI-MINATEC none
  before), French joint units with CNRS in more_orgs (IEF, C2N, INL, LTM, IMS precedents, D285 / D466), Tsinghua
  University + unit Tsinghua-Berkeley Shenzhen Institute (2 committed), National Research Council + unit (2
  committed), University of Surrey (none committed), the D426 G6 partial papers (lit_h46 wu2017, lit_h47 du2024,
  lit_h70 levy2011, lit_h76 miller2015, lit_h79 foster2011) and the garbled-block partial lit_h82 kues2017.
- All 179 rows of `header_rows.csv` read by paper: roles primary 166, additional 12, present address 1; basis printed
  90, prose 86, single 3; grade A 179; locators `p.1 header` 86, `p.1 footnote` 87, `p.2 header` 6; org match name
  116, alias 44, ror 2, unmapped 17. `compare.csv`: 166 `recorded`, 4 `no_header` (rabiei2013 #1, #2, #4, #5).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, building,
  street, road, avenue, rue, route, suite, room, hall, box, P.O., cedex, Canadian / UK postal patterns, US state and
  Canadian province abbreviations, every 2+-digit token, and each street / postal token printed in this batch's blocks
  searched by its printed spelling and not repeated here). Hits: the file comments; type words in notes ("street
  address(es)", "postal codes", "building number", "Cedex designation"); 4-digit years, decision ids and batch ids;
  "British Columbia", "California", "Florida" only inside org names; CA only as the country code. The thomson2010a
  note names the two site names printed in statement 2 (as committed notes in lit_h05, lit_h10 and lit_h54 do); no
  street, building number, postal code, P.O. box or e-mail text anywhere, notes included.
- Download stamps: page 1 of the IEEE papers carries a licensed-use stamp naming a university. Not recorded anywhere.
- Probes on scratch copies (`h90_audit/probes/probe.py` + `v0.py` / `v1.py`, scratch `LIT_BASE`, `RunLog` redirected
  to `h90_audit/logs/`; 45 runs: one base write run, 44 variants). BASE_W: 0 errors, 1 warning (suzuki2019 printed
  order), derived files byte-identical to the stamped ones. Checker `scripts/ofc_headers.py` last modified
  2026-12-02 01:41, before the extractor's stamped check (23:01), unchanged during the audit. md5 of every repo batch
  file identical before and after the audit; `check_stamp.txt` matches `headers.yaml` (sha256 a1ca1744...).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h90 | 25 / 25 | 170 | 166 | 4 (rabiei2013 #1, #2, #4, #5) | 0 | 0 | 0 |

- Papers ok 24, partial 1 (rabiei2013), unreadable 0; `slots_from_header` 6 (labroille2014, griffith2012,
  thomson2010a, dai2018, yang2009, janz2004: exactly the papers.csv rows with `n_authors_meta` 0);
  `author_list_differs` 0; explicit slots 0; present addresses 1 row (seok2015 P3); additional rows 12 (lin2024a #1,
  labroille2014 #5 x4, jiang2015 #5, xue2016 #2 / #6 / #8 / #9, griffith2012 #4, xiong2015 #1); dropped-marker entries 9
  (contact lines xue2016 #1 / #9, maegami2015 #1 / #7, rabiei2013 #5; equal contribution jiang2015 #1 / #2;
  unrecordable G6 block rabiei2013 #3 / #5); prose papers 13; unreadable authors 4 (rabiei2013); 6 unmapped org
  strings (17 rows).
- Per paper (slots / rows): dong2012 5 / 5; lin2024a 30 / 31; lu2012 2 / 2; labroille2014 6 / 10; lee2008 13 / 13;
  jiang2015 5 / 6; xue2016 9 / 13; rabiei2013 5 / 1; griffith2012 4 / 5; thomson2010a 4 / 4; dai2018 1 / 1; xiong2015
  5 / 6; watanabe2017 5 / 5; yang2009 3 / 3; carroll2013 5 / 5; arafin2017 2 / 2; maegami2015 8 / 8; pavarelli2015
  7 / 7; wang2005 3 / 3; vermeulen2012 7 / 7; poon2009 4 / 4; seok2015 5 / 6; suzuki2019 12 / 12; janz2004 14 / 14;
  brouckaert2008 6 / 6.
- Privacy findings: 0. Notes: 25 correct.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (170) | 170 | 0 | 0 | 0 |
| markers (166 readable authors) | 166 | 4 unreadable (rabiei2013, G6) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (179 rows) | 179 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 179 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (25) | 25 | 0 | 0 | 0 |

## Per-paper findings

- dong2012 (5; printed): both blocks print Bell Labs before Alcatel-Lucent: org Alcatel-Lucent, unit Bell Labs,
  Holmdel / Murray Hill, US (lit_h64 committed form for the same string; DO1 Bell Labs org + more_orgs 0 errors,
  review-only). Asterisk = contact line (confirmed). Lawrence L. Buhl vs list L. L. Buhl matched. DG1 (Y.-K. Chen on 1)
  3 errors. ok.
- lin2024a (30; printed, arXiv): all 30 marker runs checked in both layers (Lin 1,2 ... Chrostowski 1*); blocks UBC
  ECE Vancouver CA; Sun Yat-sen SKL + school chain Guangzhou CN; Queen's Physics Kingston CA; Université Laval ECE
  Québec City CA (detached accents, D282); NRC + unit Advanced Electronics and Photonics Research Centre (printed
  before the org) Ottawa CA (committed form); Tsinghua University + unit TBSI Shenzhen CN (2 committed). Jens Schmid /
  Leslie A. Rusch vs list Jens H. Schmid / Leslie Ann Rusch matched (initials agree). LI1 (Shastri on 1) 2 errors. ok.
- lu2012 (2; single): Stanford University, Stanford, US (state not recorded); list "Jelena Vuckovic A" is the D412
  artefact (note says so). Asterisk = contact line. LU1 (unprinted unit) 2 errors (negative control). ok.
- labroille2014 (6; printed, slots from header): CAILabs Rennes FR; Alcatel-Lucent Bell Labs (one string as printed)
  Nozay FR; Laboratoire Kastler Brossel with Université Pierre et Marie Curie, ENS, CNRS in more_orgs, Paris, FR
  (joint research unit as its own org, D285 / D466; street and postal text not recorded). Treps 1,3; Jian 1 plus the
  asterisk (contact line). LA1 (more_orgs dropped) 0 errors (review-only); LA2 (Treps without 3) 3 errors. ok.
- lee2008 (13; prose): three statements: Columbia EE (Lee, Chen, Biberman, Liu, Hsieh, Chou, Osgood, Bergman), Columbia
  Applied Physics and Applied Mathematics (Dadap), IBM Thomas J. Watson Research Center, Yorktown Heights (Xia, Green,
  Sekaric, Vlasov), all New York / US. Funding sentences name authors without "with": correctly not recorded.
  "Richard M. Osgood Jr." (comma before Jr. not copied) vs list Richard M. Osgood matched. LE1 (Osgood on P2) 4
  errors. ok.
- jiang2015 (5; printed): Rochester Institute of Optics and Physics and Astronomy, Rochester, US; block 3 prints
  University of Rochester then New York (state, as the other blocks show "Rochester, New York") then USA: locality ""
  (D288); Caltech + unit Thomas J. Watson, Sr., Laboratory of Applied Physics, Pasadena, US. Marker 5 = equal
  contribution (dropped on #1, #2), asterisk = contact. JI1 (Jiang without 5) 2 errors; JI2 / JI3 (block 3 locality
  New York / Rochester) 0 errors each (review-only; see O3). ok.
- xue2016 (9; printed): Purdue ECE and Birck Nanotechnology Center, West Lafayette, US (street, state, postal not
  recorded). Markers 3 (Xue) and 4 (Weiner) point to the two masked contact lines (line starts confirmed): dropped as
  contact footnotes. XU1 (Xue without 3) 2 errors; XU2 (Weiner without 4) 2 errors. ok.
- rabiei2013 (5; partial): block 1 prints CREOL, The College of Optics and Photonics, then a building number, then
  University of Central Florida, Orlando, US; block 2 UCF ECE, Orlando, US. RA6 (block 1 as unit + org without a skip
  span) 3 errors (unit / org not contiguous): the only passing record of block 1 would store the building number in
  `skip_between`, which the contract forbids (D426 G6, D779). RA7 (CREOL chain as the org without UCF) still fails
  (Fathpour). Authors 1, 2, 4 (marker 1 only) unreadable, no rows: correct. Author 3 Khan keeps block 2 with marker 1
  in `dropped_markers` (kues2017 form; RA4 without the entry 2 errors; RA3 Khan unreadable also 0 errors, see O1).
  Author 5 Fathpour (last author, 1,2,3): RA1 readable with markers 2 + dropped 1, 3 fails 2 errors (the D886 KU1
  last-author prefix gap, still open), so `unreadable` is required; RA2 (no markers) and RA5 (dropped 3 removed) both
  0 errors (unreadable authors' runs are not fully checked; the recorded form is the complete one). Marker 3 and the
  asterisk point to the two contact lines (line starts confirmed). 4 `no_header`, 1 row (Khan, UCF ECE). ok as partial.
- griffith2012 (4; printed, slots from header): Cornell AEP, ECE and Kavli Institute at Cornell for Nanoscale Science,
  Ithaca, US (no building number printed here, unlike lit_h79 foster2011). GR1 (Lipson without 3) 1 error. ok.
- thomson2010a (4; prose, slots from header): statement 1 Advanced Technology Institute, University of Surrey, then
  only the county Surrey and a postal code, U.K.: locality "" (D288; TH1 locality Surrey 0 errors, review-only),
  country GB; statement 2 CEA, LETI, then two site names and a Cedex designation, Grenoble, France: org CEA + unit LETI
  (27 committed rows; TH2 one-string "CEA, LETI" 0 errors, review-only). Jean-Marc Fedeli as printed. ok.
- dai2018 (1; single, slots from header): Proceedings of the IEEE byline; "The author is with" the COER / SKL Modern
  Optical Instrumentation / Zhejiang Provincial Key Laboratory for Sensing Technologies / College of Optical Science and
  Engineering chain, Zhejiang University, Hangzhou, China. DA1 (prose P1) 2 errors (singular subject not read as
  naming the author): single is the only passing form (lit_h87 brackett1990 / hibino2002 precedent). DA2 (locator
  header) 0 errors (review-only); `p.1 footnote` is where it is printed. ok.
- xiong2015 (5; printed): page 1 is a cover with bare names; marked line and blocks on page 2: NRC Canada + unit
  Information and Communications Technologies, Moncton, CA (province, postal not recorded); Carleton Department of
  Electronics, Ottawa, CA. XI1 (`p.1 header`) 14 errors; XI2 (block 1 locality Ottawa) 2 errors. ok.
- watanabe2017 (5; prose): "The authors are with" ETH Zurich Institute of Electromagnetic Fields, Zurich, CH. List
  T. Watanabe / Yuriy Myronovych Fedoryshyn matched. ok.
- yang2009 (3; prose, slots from header): KAIST EECS, Daejeon, KR (Republic of Korea); Jilin University College of
  Electronic Science and Engineering, Changchun, CN. YA1 (Zhang on P1) 5 errors. ok.
- carroll2013 (5; printed): Pavia Physics and Electrical, Computer and Biomedical Engineering, Pavia, IT; block 3
  "CEA-LETI-MINATEC" as printed, Grenoble, FR (Cedex dropped; alias to org_cea_leti). CA1 (CEA + unit LETI) 0 errors:
  both forms pass; as-printed dash-joined name follows D426 / lit_h21 (see O2). CR1 (Menezo on 1) 3 errors. Lucio C.
  Andreani vs list Lucio Claudio matched. ok.
- arafin2017 (2; prose): UCSB ECE: org University of California + campus Santa Barbara, locality Santa Barbara, US
  (D301, committed form). AR1 (country "") 0 errors (known D809 O2 gap). ok.
- maegami2015 (8; printed): single marked block AIST (full name with acronym), Tsukuba, JP (street, prefecture, postal
  not recorded). Markers 2 (Maegami) and 3 (Kamei) point to the two masked contact lines (confirmed). MA1 / MA2 2
  errors each. Masahiko Mori vs list M. Mori matched. ok.
- pavarelli2015 (7; prose): "The authors are with" Tyndall National Institute, then the parent University College
  Cork, Cork, Ireland: parent not copied (lit_h08, D442 palmer2026 form; PA1 with UCC in more_orgs 0 errors,
  review-only). Peter A. O'Brien (typographic apostrophe) matched. ok.
- wang2005 (3; prose): University of Alabama in Huntsville + unit Nano and Micro Devices Center, Huntsville, US
  (unmapped, org round). ok.
- vermeulen2012 (7; prose): statement 1 (one word per line in the text layer) Department of Information Technology,
  Photonics Research Group, Ghent University-IMEC, Gent, BE (dash-joined as printed, maps Ghent University + imec);
  statement 2 IMEC, Leuven, BE. VE1 (Verheyen on P1) 4 errors. Gunther / Günther and Shankar / Shankar Kumar matched.
  ok.
- poon2009 (4; prose): Photonic Device Laboratory, ECE, HKUST, "Hong Kong SAR, China": locality Hong Kong, country HK
  (contract rule; PO1 country CN 0 errors, review-only). Andrew W. Poon vs list Andrew W. O. Poon matched. ok.
- seok2015 (5; prose): statement 1 (Seok, Han, Muller, Wu) UC Berkeley EECS, Berkeley, US; Quack "was with" UC
  Berkeley (P2, campus form, locality Berkeley, US printed) and "He is now with" EPFL (detached accents), Lausanne,
  Switzerland (P3 present address). SE1 (P3 as affiliation) 2 errors; SE2 (Quack without P3) 3 errors; SE3 (Quack on
  P1) 5 errors. ok.
- suzuki2019 (12; prose): "The authors are with the AIST", Tsukuba, JP. YAML in printed order (Suzuki, Konoike, ...,
  Ikeda), which differs from the list order (Namiki 2nd in the list, 10th printed): the 1 warning (D363). SU1 (YAML in
  list order) 0 errors: the order is review-only; printed order is the contract form. ok.
- janz2004 (14; prose, slots from header): NRC Canada, Ottawa, CA (6 authors); LNL Optenia Inc., Ottawa, CA (6);
  Laval University Mathematics and Statistics, Québec City, CA; "is with Department" (no article) Concordia Mechanical
  and Industrial Engineering, Montreal, CA. JA1 (Dossou on P1) 5 errors. ok.
- brouckaert2008 (6; prose): Photonics Research Group, Department of Information Technology, "Ghent University—IMEC"
  (em dash as printed, D426), Gent (postal code before it), BE. BR1 (Ghent University + IMEC in more_orgs) 0 errors
  (review-only). ok.

## Extractor calls (verified)

1. rabiei2013 partial (D426 G6): confirmed. Block 1 cannot be recorded without storing the building number (RA6, RA7).
   Authors 1, 2, 4 unreadable: confirmed. Author 3 keeps block 2 with marker 1 dropped: passes and matches the lit_h82
   kues2017 form (accepted in D882); the lit_h79 foster2011 form (author with a G6 block plus another block made
   unreadable) also passes (RA3): O1. Author 5 keeps marker 2 but unreadable: required (RA1, KU1 gap).
2. dai2018 "The author is with" as single, locator `p.1 footnote`: confirmed (DA1; brackett1990 precedent).
3. Masked contact-line markers dropped (xue2016 3 / 4, maegami2015 2 / 3, rabiei2013 3): confirmed from the contact
   line starts and the probes (XU1, XU2, MA1, MA2).
4. Empty locality: thomson2010a P1 (county Surrey only) and jiang2015 block 3 (state New York only): confirmed (D288).
5. Org splits: dong2012 unit Bell Labs + org Alcatel-Lucent (lit_h64 form); labroille2014 four orgs (D285);
   thomson2010a CEA + unit LETI (majority form); pavarelli2015 parent UCC not copied; carroll2013 CEA-LETI-MINATEC and
   brouckaert2008 Ghent University—IMEC as printed; xiong2015 blocks on cover page 2 with NRC city Moncton (XI1, XI2);
   seok2015 was-with + EPFL present address (SE1-SE3); suzuki2019 printed order (SU1, warning only): all confirmed.
6. No street, building number, postal code, P.O. box or e-mail text anywhere in the batch, notes included; download
   stamps not recorded. Confirmed.

## Fixes (exact YAML edits)

None required. No slot, marker, role, locator, block field or note is wrong.

## Observations (no YAML change)

- O1 Precedent split for an author who carries an unrecordable block plus a recordable one: lit_h82 kues2017 (and now
  rabiei2013 #3) keeps the author readable with the lost marker in `dropped_markers`; lit_h79 foster2011 #5 and lit_h70
  levy2011 make the author unreadable and keep the other marker. Both pass the checker. The readable form yields a
  true row (Khan, UCF ECE) but its `aff_role` is primary although the printed first affiliation is CREOL. Coordinator
  choice; if the foster2011 form is preferred, the edit is line 146 ->
  `    - {name: "Saeed Khan", markers: ["2"], unreadable: true}` (rows 179 -> 178, rabiei2013 no rows) plus the note
  clause "author 3 keeps block 2 (marker 1 dropped with the reason)" -> "author 3 keeps marker 2 but is unreadable
  (lit_h79 foster2011 form)". Not a fix under the current D882 acceptance.
- O2 CEA naming: carroll2013 "CEA-LETI-MINATEC" maps by alias to `org_cea_leti` while thomson2010a CEA + LETI maps to
  `org_cea`; the same lab gets two org ids depending on the printed form (committed state across batches; org round).
- O3 Known checker gaps reconfirmed, all review-only: locality not enforced against the block (JI2, JI3 "Rochester"
  not printed in jiang2015 block 3 passes; TH1); printed country recorded empty passes (AR1, D809 O2); a dropped
  more_orgs member or a one-string vs org + unit split passes (LA1, PA1, DO1, TH2, CA1, BR1); locator header vs
  footnote not enforced for single blocks (DA2); HK vs CN not enforced when China is also printed (PO1); unreadable
  authors' marker runs only partly checked (RA2, RA5).
- O4 Re-record list: rabiei2013 block 1 (CREOL, The College of Optics and Photonics, University of Central Florida,
  Orlando, US) for authors #1-#5 once a verified address-free skip for building numbers exists (D426 G6), and #5
  Fathpour (block 2) once the KU1 last-author prefix gap is closed.
- O5 `show` contact masking leaves wrapped domain fragments in its terminal output (watanabe2017, seok2015,
  suzuki2019). Scratchpad only; nothing reaches the batch.

## Lists for the coordinator

- Re-record list: rabiei2013 (O4).
- D412 author-list correction candidates: lu2012 #2 "Jelena Vuckovic A".
- Org round (6 unmapped strings, 17 rows): ENS, Laboratoire Kastler Brossel, Université Pierre et Marie Curie
  (labroille2014); LNL Optenia Inc. (6 rows, janz2004); National Research Council + Advanced Electronics and Photonics
  Research Centre, CA (5 rows, lin2024a); University of Alabama in Huntsville (3 rows, wang2005).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE_W | none | 0 errors, 1 warning; derived files byte-identical | batch as written |
| RA1 / RA2 / RA3 / RA4 / RA5 | Fathpour readable / Fathpour no markers / Khan unreadable / Khan without dropped 1 / Fathpour without dropped 3 | 2 / 0 / 0 / 2 / 0 errors | KU1 gap; O1 alternative passes; dropped entry required for a readable author |
| RA6 / RA7 | block 1 as unit + UCF / CREOL chain as org | 3 / 1 errors | G6 confirmed |
| DA1 / DA2 | dai2018 prose / header locator | 2 / 0 errors | single required; locator review-only |
| XU1 / XU2 / MA1 / MA2 / JI1 | contact or equal-contribution marker removed | 2 each | dropped markers verified |
| TH1 / JI2 / JI3 | Surrey / New York / Rochester as locality | 0 / 0 / 0 errors | locality review-only (O3) |
| DO1 / LA1 / TH2 / PA1 / CA1 / BR1 | alternative org splits | 0 each | review-only forms (O3) |
| LA2 / GR1 / DG1 / CR1 / LI1 | one marker removed or moved | 3 / 1 / 3 / 3 / 2 errors | markers verified |
| XI1 / XI2 | xiong2015 `p.1 header` / Ottawa for block 1 | 14 / 2 errors | cover page and city verified |
| SE1 / SE2 / SE3 | P3 as affiliation / Quack without P3 / Quack on P1 | 2 / 3 / 5 errors | was-with and present address verified |
| SU1 | suzuki2019 in list order | 0 errors | order review-only |
| LE1 / JA1 / VE1 / YA1 | one author moved to another statement | 4 / 5 / 4 / 5 errors | statement subjects verified |
| AR1 / PO1 | country "" / CN for HK | 0 / 0 errors | known gaps |
| LU1 | unprinted unit on lu2012 | 2 errors | negative control |
