---
title: Fresh-context audit of the lit author-affiliation batch lit_h109 (26 papers)
date: 2026-12-09
mode: read-only on the batch (wrote only this record and scratchpad show dumps / two page renders / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h109/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D380, D410, D412, D426, D442, D466, D1055); D282, D285, D287, D288, D301 from DevLog-008; format from the lit_h107 audit
verdict: GO after F1-F2 (notes only); 174 slots audited, 163 recorded + 11 no_header (all correct handling); 0 wrong slots; 0 wrong fields; 0 data gaps to record; 2 imprecise notes; 0 privacy findings
---

# Lit header batch audit: lit_h109 (2026-12-09)

## Scope

Batch lit_h109: 26 papers. Numbered / symbol blocks for 16 (mashanovich2011, li2014d, dong2010e, gu2012, ortmann2019,
thomson2011a, baehrjones2010, assefa2010a, xu2009, winger2011, zaoui2009, zhu2009, kim2010, watts2011, takahashi2009,
thomson2011); single unmarked blocks for 6 (du2008, chen2009b, su2011, leonsaval2010, hu2009a, witzens2018 as a
footnote statement); IEEE prose footnote statements for 3 (ward2005, young2010, liu2021d); grouped Wiley layout for 1
(ceccarelli2020). 174 slots in compare.csv, 11 papers `slots_from_header` (exactly the papers.csv rows with
`n_authors_meta` 0), 174 rows. Restricted corpus: this record names only authors, orgs, units, cities and countries;
no paper text is quoted, and no contact, street, building, postal or box text is copied (the one building name the
batch holds is referred to by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h109 --corpus lit --codes <id> --pdf`
  (all 26); output in the session scratchpad `h109_audit/show/` only. Page 1 of xu2009 and ceccarelli2020 rendered with
  pdftoppm (90 dpi, scratchpad `h109_audit/render/`) and looked at (department-only block 1; the two Wiley author
  groups and the missing asterisk legend).
- Asterisk / dagger legends: only the first characters of each contact line on page 1 of `text.md` inspected (not
  copied), plus a search for a corresponding-author section and dagger footnotes. Legends printed for every paper whose
  note says the asterisk marks the corresponding author, except ceccarelli2020 (no legend anywhere in `text.md`; F1).
  li2014d dagger = equal contribution (printed footnote); ortmann2019 legend in the end-of-paper corresponding-author
  section.
- Per slot: printed name vs the `show` author list (or the header order for the 11 header-slot papers) and
  `compare.csv`; markers in both text layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subjects, was-with / now-with clauses, coverage).
- Committed batches grepped for each form question: Oracle + unit Sun Labs (4 earlier identical blocks); IBM Research
  Zurich dash variants (hyphen, en dash, em dash map by name; the U+2212 form only here) and the lit_h04 "KTH−Royal
  Institute of Technology" minus-sign precedent (kept as printed, mapped by alias); dash-joined CNR institutes (D426 (5)
  extension); lit_h57 thomson2010 SUPA unit chain with the building name in `skip_between`; lit_h17 foster2006 (G3);
  lit_h104 moller2001 ("The author" single); lit_h07 ishii2003 (was-with + now-with clause not recorded); Wiley group
  form names (lit_h28 / h31 / h42 / h55 audits).
- All 174 rows of `header_rows.csv` read by paper: roles primary 165, additional 7, present address 2 (winger2011 blocks
  2 and 4); basis printed 111, prose 30, single 25, grouped 8; grade A 174; locators `p.1 header` 143, `p.1 footnote`
  31; org match name 136, alias 15, ror 3, ror:no_article 3 (The Institute of Microelectronics), alias:no_parenthetical
  2 (IFN-CNR), unmapped 15 (4 strings). `compare.csv`: 163 `recorded`, 11 `no_header`.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, street, road,
  avenue, blvd, drive, suite, room, hall, building, box, P.O., cedex, zip, postal, plads, strasse, rue, each street /
  building / site / box / campus-box / postal token printed in this batch's blocks searched by its printed spelling and
  not repeated here, every 3+-digit token, the UK / Singapore / Danish / Swiss / Korean / Japanese postal formats).
  Hits: the file comment, type words in notes ("street address", "postal box", "campus mail box", "building name",
  "postal code", "science-park name", "site name"), D-numbers, the date and "011" in the comment. The thomson2011
  building name is held only in that block's `skip_between` (headers.yaml line 390, D380 form, thomson2010
  precedent); it appears in no note and in none of `header_rows.csv`, `compare.csv`, `unmapped_orgs.csv`. No street,
  building, postal code, P.O. box or e-mail text anywhere else, notes included.
- Probes on scratch copies (`h109_audit/tools/probe.py` + one edit file per variant in `h109_audit/edits/`; scratch
  `LIT_BASE` holding a copy of lit_h109, `RunLog` redirected to `h109_audit/logs/`). BASE: 0 errors, 0 warnings, derived
  files byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml` (sha256 4d883d06...). Checker
  `scripts/ofc_headers.py` last modified 2026-12-02 01:41, before the extractor's check (2026-12-09 00:25), unchanged
  during the audit. md5 of every repo batch file identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h109 | 26 / 26 | 174 | 163 | 11 (li2014d #2; xu2009 #1 / #2 / #3 / #5; zaoui2009 #7; zhu2009 #1 / #2 / #3 / #5 / #7) | 0 | 2 notes (F1, F2) | 0 |

- Papers ok 23, partial 3 (xu2009, zaoui2009, zhu2009), unreadable 0. `slots_from_header` 11; `author_list_differs`
  1 (li2014d); explicit slots 2 (li2014d Lan Li 1, Hongtao Lin 0); dropped-marker entries 0; prose papers 3; grouped
  papers 1; single-statement footnote paper 1 (witzens2018); unreadable authors 10; extra author (slot 0) 1; 4 unmapped
  org strings (15 rows).
- Per paper (slots / rows): ward2005 11 / 11; ceccarelli2020 6 / 8; mashanovich2011 7 / 7; li2014d 9 / 9; dong2010e
  10 / 10; gu2012 9 / 9; ortmann2019 8 / 9; witzens2018 1 / 1; thomson2011a 8 / 8; baehrjones2010 7 / 7; du2008 4 / 4;
  assefa2010a 7 / 7; chen2009b 4 / 4; xu2009 5 / 1; winger2011 8 / 10; young2010 8 / 8; zaoui2009 8 / 7; su2011 10 /
  10; zhu2009 7 / 2; leonsaval2010 3 / 3; hu2009a 3 / 3; kim2010 3 / 5; watts2011 5 / 6; takahashi2009 7 / 8;
  liu2021d 11 / 11; thomson2011 5 / 6.
- Privacy findings: 0. Notes: 24 correct, 2 imprecise (F1, F2).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (174) | 174 | 0 | 0 | 0 |
| markers (163 readable authors + Hongtao Lin) | all | 10 unreadable (correct) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (174 rows) | 174 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 174 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (26) | 24 | 0 | 2 (F1, F2) | 0 |

## Per-paper findings

- ward2005 (11; prose, slots from header): "The authors are with" Bookham Inc., Caswell, GB ("U.K."); postal code not
  recorded; membership designations ignored. ok.
- ceccarelli2020 (6; grouped, slots from header): full-name author line (Ceccarelli, Acconcia, Gulinatti, Ghioni,
  Rech, Osellame) defines the slots; the YAML keeps that order and the group form names (F. Ceccarelli, R. Osellame in
  group 1; G. Acconcia, A. Gulinatti, M. Ghioni, I. Rech in group 2), every initial agreeing with the full names. Render
  confirms the two groups, each above its own block. G1 = the dash-joined "Istituto di Fotonica e Nanotecnologie –
  Consiglio Nazionale delle Ricerche (IFN-CNR)" as one org (as printed, D426 (5) extension; maps to the IFN registry org
  by alias:no_parenthetical) + structured `more_orgs` Politecnico di Milano, unit Dipartimento di Fisica, Milano, IT
  (joined by "and" in the same block; place printed in that member's segment); G2 Politecnico di Milano, unit
  Dipartimento di Elettronica, Informazione e Bioingegneria, Milano, IT. CE2 (Osellame on G2) 4 errors: grouping
  verified. CE1 (full names) and CE3 (more_orgs removed) pass: review-only, the extractor's form follows the Wiley
  precedents and records more. The asterisk follows Osellame in the full-name line; no legend is printed anywhere in
  the text (the contact line under group 1 carries none; render checked), so "asterisk marks the corresponding author"
  is imprecise: F1. Otherwise ok.
- mashanovich2011 (7; printed): 1 University of Surrey, unit Advanced Technology Institute, Faculty of Engineering and
  Physical Sciences, Guildford, GB (county after the city in the note); 2 Institute of Materials Research and
  Engineering, Singapore, SG, the A*STAR parent (printed with its expanded name) not copied (contract parent rule; MA1
  with the parent in `more_orgs` 0 errors, review-only). Boqian Xiong / list B. Q. Xiong, Milos Nedeljkovic / list
  Miloš Nedeljković auto-matched. ok.
- li2014d (9; printed, numbered list blocks "1." to "4."): list prints Lan Li at slots 1 and 2 and omits Hongtao Lin
  (printed second, markers 1 and dagger). Lan Li `slot: 1` (LI2 without it: 1 error, matches slots 1 and 2), Hongtao
  Lin `slot: 0` + `author_list_differs`: correct (different name; LI1 with `slot: 2` passes with a warning only, but
  D287 forbids an explicit slot for a different name). Blocks 1 University of Delaware, unit Department of Materials
  Science and Engineering, Newark; 2 University of Texas at Austin, unit chain Center for Mechanics of Solids,
  Structures and Materials, Department of Aerospace Engineering and Engineering Mechanics, Austin; 3 University of
  Central Florida, unit chain College of Optics and Photonics, CREOL, Department of Materials Science and Engineering,
  Orlando; blocks 1-3 print a state only, country "" (LI3 with "US" on block 1: 2 errors); 4 IRradiance Glass Inc.,
  Orlando, US (unmapped). Richardson 3,4 verified. Daggers = equal contribution (footnote printed), symbol marks need
  no entry. ok.
- dong2010e (10; printed): 1 Kotura Inc., Monterey Park, US; 2 Oracle, unit Sun Labs (printed before the org), San
  Diego, US (committed form, 4 identical earlier blocks). ok.
- gu2012 (9; printed): 1 Columbia University, New York, US; 2 The Institute of Microelectronics (article as printed;
  maps to the IME registry org), Singapore, SG; the science-park line is address text, named by type only. Initial
  forms agree with the list. ok.
- ortmann2019 (8; printed, symbol markers): dagger The University of Texas + campus Austin (D301), unit Department of
  Physics, Austin, US ("United States"); double dagger "IBM Research−Zurich", Rüschlikon, CH. The dash is U+2212 in
  both text layers (ACS sets its dashes as minus signs, also in the title); kept as printed, as lit_h04 "KTH−Royal
  Institute of Technology" (mapped later by alias). OR1 (hyphen) also passes; the matcher folds en / em dash but not
  U+2212, so the 7 rows are unmapped until the org round adds the alias (O3). Asterisks: legend in the end-of-paper
  corresponding-author section. J. Fompeyrine (list) / Jean auto-matched. ok.
- witzens2018 (1; single): the only block is the first-page footnote statement with the singular subject "The author";
  recorded `single` with `locator: "p.1 footnote"` (moller2001 precedent): RWTH Aachen University, unit Institute of
  Integrated Photonics, Aachen, DE. WI1 (prose P1) 2 errors (subject does not name the author): the extractor's form is
  the only passing one. Name in capitals as printed. ok.
- thomson2011a (8; printed, slots from header): 1 University of Surrey, unit Advanced Technology Institute, Guildford,
  GB (county after the city, TA1 with the county as locality also passes: checker leniency, extractor correct); 2 CEA,
  unit LETI (comma-joined, committed form), Grenoble, FR; site name and street not recorded. "J-M. Fedeli" split across
  the line break verified. ok.
- baehrjones2010 (7; printed): 1 University of Washington, Department of Electrical Engineering, Seattle, US; 2
  Cornell University, Cornell NanoScale Science and Technology Facility, Ithaca, US; 3 University of Washington,
  Applied Physics Laboratory, Seattle, US. The campus mail box is named by type only. ok.
- du2008 (4; single, slots from header): Rutgers the State University of New Jersey (as printed), unit Department of
  Physics & Astronomy, locality "" and country "" (nothing printed after the org; DU1 with "US" 2 errors). ok.
- assefa2010a (7; printed, slots from header): 1 IBM T. J. Watson Research Center, Yorktown Heights, US; 2 IBM Almaden
  Research Center, San Jose, US (unmapped). ok.
- chen2009b (4; single): Cornell University, School of Electrical and Computer Engineering, Ithaca, country "" (state
  only; CH1 with "US" 2 errors). ok.
- xu2009 (5; printed, partial): block 1 prints only "Center For Nanoscale Systems"; Cornell University, Ithaca is
  printed once after block 2 (render confirms both lines). Shared org suffix = gap G3 (foster2006): XU1 (block 1 with
  org Cornell University) 4 errors ("unit and org are not one contiguous printed segment"). XU2 (block 1 with org
  "Center For Nanoscale Systems", no place) passes with 0 errors, but that string is the registry's Harvard facility
  (org_center_for_nanoscale_systems, parent Harvard): the 4 rows would map to the wrong institution, so the
  extractor's call (block 1 not recorded; Xu, Gabor, Alden, McEuen unreadable) is right (O1). Block 2 Cornell
  University, unit Laboratory of Atomic and Solid State Physics, Ithaca, country "" (state only; XU3 with "US" 2
  errors). van der Zande readable (marker 2 only). Correct handling.
- winger2011 (8; printed): 1 California Institute of Technology, unit Thomas J. Watson, Sr., Laboratory of Applied
  Physics, Pasadena, US; 2 "Current address" Universidade Estadual de Campinas, unit Instituto de Física "Gleb
  Wataghin" (detached accent folded, D282), Campinas, BR, `present_address`; 3 Technical University of Denmark, unit
  DTU Fotonik, Department of Photonics Engineering, Kgs. Lyngby (as printed), DK; 4 "Current address" University of
  Copenhagen, unit Niels Bohr Institute, Copenhagen, DK, `present_address`. Both present-address rows derived (Mayer
  Alegre, Stobbe). WG1 / WG2 (role affiliation) 2 errors each (D442 cue). The note says the institute is printed after
  the university; it is printed before it (only the acronym follows): F2. Otherwise ok.
- young2010 (8; prose): P1 Intel Corporation, Hillsboro, US (seven authors, subject with initials); P2 Intel
  Corporation, Hillsboro, US for Palermo's separate "was with" statement (affiliation of the work, primary; two
  statements naming one org are two blocks). The "and is now with" clause (a department of Texas A&M University,
  College Station, US) is not recordable: YO1 (clause block, `present_address`) 2 errors ("'and (also) with' + first
  field not printed"; the clause pattern has no "now" form, ishii2003 / ozdemir2021 gap); YO2 (Palermo on P1, P2
  removed) 4 errors. Guest-editor sentence names no author. Jason T. S. Liao / list Jason T.-S. Liao auto-matched. ok.
- zaoui2009 (8; printed, slots from header, partial): 1 University of California + campus Santa Barbara (printed
  without a comma), Santa Barbara, US; the ECE Department after the campus not recorded (ZA2 with the unit: 2 errors,
  the 12-letter campus gap; committed Santa Barbara precedent); 2 Intel Corporation, Santa Clara, US; 3 prints only a
  street address and a Swiss place, no organization: ZA1 (block 3 with an empty org) 3 errors ("block '3' has no
  org"), so Pauchard unreadable is the only passing form; 4 University of Virginia, ECE Department, Charlottesville,
  US. Correct handling.
- su2011 (10; single, slots from header): Institute of Semiconductors, Chinese Academy of Sciences (one printed name,
  contract example), unit State Key Laboratory on Integrated Optoelectronics, Beijing, CN; postal box named by type
  only. ok.
- zhu2009 (7; printed, partial): blocks 1 and 2 on one line, block 1 only the Department of Electrical and Systems
  Engineering, the org Washington University in St. Louis printed once after block 2: G3 (ZH1 with the org on block 1:
  9 errors, incl. "unit and org are not one contiguous printed segment"). Block 2 Washington University in St. Louis,
  unit Department of Energy, Environmental & Chemical Engineering, St. Louis, US; dagger "Present address" Peking
  University, unit chain State Key Laboratory for artificial microstructure (lower case as printed), Institute of
  Modern Optics, Beijing, CN, `present_address`, carried only by Xiao (unreadable, so no row; ZH2 Xiao readable with the
  dagger alone: 3 errors). Zhu, Ozdemir, Xiao, He, Yang unreadable; Lin Li and Da-Ren Chen readable. Correct handling.
- leonsaval2010 (3; single, slots from header): The University of Sydney, unit Institute of Photonics and Optical
  Science, School of Physics, locality "" (Sydney only inside the org name, D288), AU. LS1 with locality Sydney passes
  (checker leniency); the extractor's empty locality is the rule (lit_h86 zhang2019j precedent: London only inside the
  college name, locality empty). ok.
- hu2009a (3; single): Universität Paderborn, unit Angewandte Physik, Paderborn, DE. ok.
- kim2010 (3; printed, slots from header): three Seoul National University blocks: Department of Physics and
  Astronomy & Inter-university Semiconductor Research Center (one printed unit segment), Seoul; Department of
  Biophysics and Chemical Biology, Seoul; Advanced Institutes of Convergence Technology, Suwon (province after the city
  in the note); "South Korea" = KR. Jeon 1,2,3 verified. ok.
- watts2011 (5; printed, slots from header): 1 Massachusetts Institute of Technology, unit Research Laboratory of
  Electronics, Cambridge, US; 2 Sandia National Labs (as printed, unmapped), Albuquerque, US (postal box by type only);
  3 University of New Mexico, unit Center for High Technology Materials, Albuquerque, US. Zortman 2,3 verified. ok.
- takahashi2009 (7; printed, slots from header): 1 Kyoto University, unit Department of Electronic Science and
  Engineering and Photonics and Electronics Science and Engineering Center (one printed segment), Kyoto, JP; 2 Osaka
  Prefecture University, unit Nanoscience and Nanotechnology Research Center (N2RC), Sakai, JP. ok.
- liu2021d (11; prose): P1 Harbin Institute of Technology (Shenzhen) (parenthesized place inside the org, kept;
  maps to the Shenzhen campus org), unit Department of Electronic and Information Engineering, Shenzhen, CN (eight
  authors); P2 same org, unit Department of Science (Song); P3 Shanghai Jiao Tong University, unit State Key
  Laboratory of Advanced Optical Communication Systems and Networks, Shanghai, CN (Du, He). Author line split around
  ORCID icons, all 11 names verified in order. Zi Wang / list Zi Xin Wang auto-matched with a dropped given-name
  syllable: D426 review list. ok.
- thomson2011 (5; printed): 1 Heriot Watt University (no hyphen, as printed), unit Scottish Universities Physics
  Alliance (SUPA), School of Engineering and Physical Sciences, Physics Department, building name in `skip_between`
  (TH1 without it: 2 errors, "unit and org are not one contiguous printed segment"), Edinburgh, GB ("Scotland",
  thomson2010 form); 2 University of Bath, Department of Physics, Bath, GB (district before the city in the note); 3 /
  4 University of Sydney, units Institute of Photonics and Optical Science, School of Physics / Sydney Institute for
  Astronomy, School of Physics, locality "" (state only; TS1 with Sydney passes, leniency), AU. Bland-Hawthorn 3,4
  verified. ok.

## Fixes

Each replaced string occurs once in `headers.yaml` (line numbers of the stamped file). Both applied together on a
scratch copy (FIX probe): 0 errors, 0 warnings; `header_rows.csv`, `compare.csv` and `unmapped_orgs.csv`
byte-identical (notes only).

- F1 ceccarelli2020 note (line 26): no printed legend for the asterisk. Replace
  `(recorded as a structured more_orgs entry with its own unit); asterisk marks the corresponding author;`
  with
  `(recorded as a structured more_orgs entry with its own unit); an asterisk follows the last author in the full-name author line (no printed legend);`
- F2 winger2011 note (line 218): the institute is printed before the university. Replace
  `block 2 prints the institute and the university acronym after the university (acronym line not copied), then a state;`
  with
  `block 2 prints the institute before the university and the university acronym after it (acronym not copied), then a state;`

## Observations (no YAML change)

- O1 xu2009: once G3 (shared org suffix) is fixed, block 1 must be recorded with the suffix org (Cornell University,
  unit Center For Nanoscale Systems, Ithaca). The tempting org-only form ("Center For Nanoscale Systems") passes today
  (XU2, 0 errors) but would map 4 authors to the Harvard facility in the registry. Same re-record for zhu2009 (Washington
  University in St. Louis, unit Department of Electrical and Systems Engineering), which also releases Xiao's Peking
  University present-address row.
- O2 Checker leniency seen (review-only, extractor forms follow the rules): locality accepted when the city is printed
  only inside the org name (LS1, TS1) or is a county (TA1); a structured `more_orgs` entry may be dropped (CE3); full
  names pass in a grouped layout when the full-name line precedes the groups (CE1); an explicit slot for a different
  name only warns (LI1); a hyphen is accepted for a printed U+2212 (OR1); parent in `more_orgs` accepted (MA1).
- O3 The org matcher folds en / em dashes but not U+2212 (MINUS SIGN): "IBM Research−Zurich" (7 rows) is unmapped while
  the hyphen / en / em dash forms map by name. Org round: alias to org_ibm_research_zurich (lit_h04 KTH−Royal
  precedent), or fold U+2212 in the matcher normalization.
- O4 young2010 #5 Palermo present address (Texas A&M University, College Station, US) waits on the "was with A and is
  now with B" checker gap (ishii2003, ozdemir2021).

## Lists for the coordinator

- Re-record list: xu2009 #1 / #2 / #3 / #5 and zhu2009 #1 / #2 / #3 / #5 / #7 (after G3, see O1); young2010 #5 present
  address (after O4). zaoui2009 #7 stays without rows (no organization printed).
- D412 author-list correction list: li2014d slot 2 (list repeats Lan Li; printed author 2 is Hongtao Lin, slot 0 /
  extra author).
- D426 review list: liu2021d #2 Zi Wang / list Zi Xin Wang (dropped given-name syllable).
- Org round (4 unmapped strings, 15 rows): IBM Research−Zurich, Rüschlikon, CH (7; O3); Sandia National Labs,
  Albuquerque, US (4); IBM Almaden Research Center, San Jose, US (2); IRradiance Glass Inc., Orlando, US (2).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived files byte-identical | batch as written |
| LI1 / LI2 / LI3 | li2014d Hongtao Lin slot 2 / Lan Li without slot / block 1 country US | 0 errors + 1 warning / 1 / 2 errors | slot 1 required; slot 2 for Lin forbidden by D287 (warning only); no country printed |
| XU1 / XU2 / XU3 | xu2009 block 1 with org Cornell / block 1 org-only CNS / block 2 country US | 4 / 0 / 2 errors | G3 confirmed; XU2 maps to Harvard (O1), rejected; no country printed |
| ZH1 / ZH2 | zhu2009 block 1 with the suffix org / Xiao readable with the dagger only | 9 / 3 errors | G3 confirmed; Xiao unreadable required |
| ZA1 / ZA2 | zaoui2009 block 3 without org / block 1 unit ECE Department | 3 / 2 errors | no-org block not recordable; campus gap |
| TH1 | thomson2011 `skip_between` removed | 2 errors | building span required and verified |
| WI1 | witzens2018 as prose P1 | 2 errors | "The author" not a named subject; single form required |
| YO1 / YO2 | young2010 now-with clause as present address / Palermo on P1 | 2 / 4 errors | clause not recordable; was-with block required |
| CE1 / CE2 / CE3 | ceccarelli2020 full names / Osellame on G2 / more_orgs removed | 0 / 4 / 0 errors | grouping verified; CE1, CE3 review-only |
| OR1 | ortmann2019 hyphen for U+2212 | 0 errors | review-only; as printed kept (O3) |
| MA1 | mashanovich2011 A*STAR in `more_orgs` | 0 errors | review-only; parent rule |
| WG1 / WG2 | winger2011 block 2 / block 4 as affiliation | 2 / 2 errors | present-address cue verified |
| LS1 / TS1 / TA1 | locality Sydney (leonsaval2010, thomson2011 block 4) / Surrey (thomson2011a) | 0 / 0 / 0 errors | checker leniency; extractor values are the rule |
| DU1 / CH1 | country US for du2008 / chen2009b | 2 / 2 errors | no country printed |
| FIX | F1-F2 applied (scratch copy) | 0 errors, 0 warnings; derived files byte-identical | fixes safe |

## Verdict

GO after F1-F2 (note text only; no row changes). Extractor calls confirmed: (1) li2014d Lan Li slot 1, Hongtao Lin
slot 0 with `author_list_differs`; (2) xu2009 and zhu2009 partial under G3 (foster2006), zaoui2009 partial (block 3
prints no organization, Pauchard unreadable); (3) thomson2011 building name only in `skip_between` (D380 form, in no
note or derived file); (4) witzens2018 `single` footnote statement (moller2001); (5) young2010 now-with Texas A&M
clause not recorded (ishii2003); (6) ceccarelli2020 grouped Wiley layout, IFN-CNR as org with Politecnico di Milano as
structured `more_orgs`; (7) ortmann2019 "IBM Research−Zurich" with the printed minus sign, mashanovich2011 A*STAR
parent not copied, empty locality / country where none is printed (leonsaval2010, thomson2011 blocks 3-4; du2008,
chen2009b, xu2009, li2014d blocks 1-3); (8) winger2011 two "Current address" present-address rows. All fields and
notes free of street, building, postal, box and contact text.
