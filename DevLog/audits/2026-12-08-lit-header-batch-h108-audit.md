---
title: Fresh-context audit of the lit author-affiliation batch lit_h108 (26 papers)
date: 2026-12-08
mode: read-only on the batch (wrote only this record and scratchpad show dumps / one page render / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h108/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D416, D426, D442, D466, D629, D886); D285, D288, D301 from DevLog-008; format from the lit_h107 audit
verdict: GO after F1 (behroozpour2016, 2 rows) and F2 (ladd2010 block 7 joint-institute form); 184 slots audited (+ 8 printed authors of the unreadable pasquazi2011), 182 recorded + 2 no_header (behroozpour2016 #1 / #3, recoverable: F1); 0 wrong names or slots; 1 wrong block structure (F2); 0 wrong fields otherwise; pasquazi2011 unreadable confirmed (no sanctioned form passes); 0 privacy findings
---

# Lit header batch audit: lit_h108 (2026-12-08)

## Scope

Batch lit_h108: 26 papers. Numbered / lettered blocks for 15 (pasquazi2011, pasquazi2010, halioua2011, krause2012,
pelc2011, alloatti2011, zhang2021h, kondratiev2023, ladd2010, kuramochi2010, boeck2010, satyan2009, jiang2011,
latkowski2015; pasquazi2011 unreadable); single unmarked blocks for 5 (cheng2012, bouwmeester1997, spillane2003,
hayashi2011, chen2011f); IEEE prose footnote statements for 7 (shimizu2022, bhandare2005, ishii2009, fleming1981,
behroozpour2016, kita2014, leuthold2013). 184 slots in compare.csv, 20 papers `slots_from_header` (exactly the
papers.csv rows with `n_authors_meta` 0, pasquazi2011 included), 224 rows. Restricted corpus: this record names only
authors, orgs, units, cities and countries; no paper text is quoted, and no contact, street, building, campus-site,
postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h108 --corpus lit --codes <id> --pdf`
  (all 26), cheng2012 and latkowski2015 also with `--pages 2`; output in the session scratchpad `h108_audit/show/`
  only. Page 1 of fleming1981 rendered with pdftoppm (80 dpi, `h108_audit/render/`) and looked at (the author line
  is missing from both text layers).
- Contact-line markers (masked in `show`): only the first characters of each contact line on page 1 of `text.md`
  printed (hayashi2011, pasquazi2010, halioua2011, chen2011f, pelc2011, alloatti2011, kuramochi2010, boeck2010,
  satyan2009: asterisk; krause2012 / jiang2011 / kondratiev2023: dagger or asterisk contact lines; zhang2021h:
  4 / 5 / 6 contact lines and an asterisk corresponding-author line; pasquazi2011: no symbol).
- Per slot: printed name vs the `show` author list (or the header order for the 20 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subjects, was-with / is-currently-with clauses, coverage).
- Committed batches grepped for each form question: Joint Quantum Institute blocks (lit_h02, lit_h14, lit_h27,
  lit_h85, lit_h88, lit_h105: org Joint Quantum Institute with NIST and University of Maryland in `more_orgs`; D629
  hickstein2019 F1); "was with A and is currently / now with B" clauses (lit_h07 ishii2003, lit_h09 ozdemir2021,
  lit_h109: was-with block recorded, present address in the note; lit_h56 jeong2020 unreadable only because its cue
  fell inside the recorded statement window); CEA + unit LETI (2 committed blocks, plus 10+ `more_orgs` CEA / LETI);
  dash-joined Ghent University - IMEC (D416 (5) / D426, 5 committed blocks); NTT lab chains with the full company
  name (lit "Nippon Telegraph and Telephone (NTT) Photonics Laboratories" unit under NTT Corporation); INRS forms
  (6 committed variants); 3M (lit_h06 gradkowski2023: org 3M, the 3M Center site name not recorded); campus forms
  (University of California + Santa Barbara / Berkeley; IBM Research Europe + Zurich).
- All 224 rows of `header_rows.csv` read by paper: roles primary 186, additional 34, present address 4; basis
  printed 147, prose 54, single 23; grade A 224; locators `p.1 header` 156, `p.1 footnote` 54, `p.2 header` 14;
  20 unmapped org strings. `compare.csv`: 182 `recorded`, 2 `no_header` (behroozpour2016 #1 / #3).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, street, road,
  rue, avenue, blvd, drive, route, suite, room, building, box, P.O., cedex, zip, every street / site name printed in
  this batch's blocks searched by its printed spelling and not repeated here, every 2+-digit token). Hits: D-numbers,
  years in paper ids and notes, the date in the file comment, and type words in notes ("street address", "postal
  code", "building name", "mail code", "suite number", "ward", "campus name"). No street, building, postal code,
  P.O. box or contact text anywhere, notes included.
- Probes on scratch copies (`h108_audit/tools/probe.py` + one JSON edit file per variant in `h108_audit/edits/`;
  scratch `LIT_BASE` holding a copy of lit_h108, `RunLog` redirected to `h108_audit/logs/`). BASE: 0 errors,
  0 warnings, derived files byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml` (sha256
  5d6a0730...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41, unchanged during the audit. md5 of
  every batch file identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h108 | 26 / 26 | 184 (+ 8 printed authors of pasquazi2011) | 181 | pasquazi2011 (8 authors, unreadable: no sanctioned form passes) | 2 slots (behroozpour2016 #1 / #3, F1) | 0 | 1 slot (ladd2010 #5 block structure, F2) |

- Papers ok 24, partial 1 (behroozpour2016; ok after F1), unreadable 1 (pasquazi2011). `slots_from_header` 20;
  `author_list_differs` 0; explicit slots 0; dropped-marker entries 3 (zhang2021h #11 / #12 / #13, contact
  footnotes); prose papers 7; unreadable authors 2 (behroozpour2016; 0 after F1); 20 unmapped org strings (19 after
  F2 removes the University of Maryland + Joint Quantum Institute key; University of Maryland without unit stays).
- Per paper (slots / rows): pasquazi2011 0 / 0; cheng2012 5 / 5; pasquazi2010 8 / 8; bouwmeester1997 6 / 6;
  spillane2003 4 / 4; hayashi2011 5 / 5; shimizu2022 10 / 13; halioua2011 8 / 10; chen2011f 3 / 3; krause2012 5 / 5;
  pelc2011 8 / 9; alloatti2011 17 / 24; bhandare2005 6 / 6; zhang2021h 13 / 17; kondratiev2023 15 / 23; ishii2009
  3 / 3; ladd2010 6 / 9 (10 after F2); kuramochi2010 6 / 11; boeck2010 4 / 6; fleming1981 2 / 3; behroozpour2016
  7 / 5 (7 after F1); satyan2009 5 / 7; kita2014 3 / 3; leuthold2013 20 / 21; jiang2011 7 / 9; latkowski2015 8 / 9.
- Privacy findings: 0. Notes: 24 correct, 2 rewritten with the data fixes (F1, F2).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (184) | 184 | 0 | 0 | 0 |
| markers (182 readable authors) | 182 | 2 unreadable (F1: readable) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (224 rows) | 223 | 2 rows missing (F1) | 0 | 1 (ladd2010 block 7, F2) |
| roles (primary / additional / present address) | 224 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (26) | 24 | 0 | 0 | 0 (2 rewritten with F1 / F2) |

## Per-paper findings

- pasquazi2011 (8 printed authors; unreadable, slots from header): author line Pasquazi, Peccianti, Park (1), Little
  (2), Chu (2-3 range), Morandotti, Azaña (1), Moss (4 + double asterisk). Blocks: 1 Ultrafast Optical Processing,
  INRS-EMT (parent Université du Québec after it), Varennes, CA; 2 Infinera Corp., Annapolis, US; 3 Department of
  Physics and Materials Science, City University of Hong Kong, no place; 4 CUDOS, School of Physics, University of
  Sydney, state only, AU; then a double-asterisk present-address line that prints "D.J. Moss" between the marker and
  the Present Address cue (School of Electrical and Computer Engineering, RMIT University, Melbourne, AU). Question
  (1), probes PA1-PA8: every sanctioned form fails. PA1 (block `**` printed + present_address, Moss 4 + `**`) 6
  errors: the name between marker and cue defeats the marker test in the PDF layer, the md layer erases the
  asterisks, and the cue still lands in block 4's window. PA2 (chen2000 lit_h17 form: present address not recorded,
  Moss readable) 2 errors: cue inside block 4's window. PA3 (Moss unreadable carrying 4) 2 errors; PA8 (Moss
  unreadable, block 4 not recorded) 2 errors: the cue moves into block 3's window. PA5 (`**` as basis pdf) 5
  errors; PA7 (`**` printed, Moss unreadable) 4 errors. Only PA4 (present-address block with marker "" and basis
  layout, Moss carrying 4 and "") and PA6 (marker `**` with basis layout) pass (0 errors, grade B row). Neither is
  sanctioned: basis layout is defined for blocks without printed markers (D173 / D286f), and PA4 records a printed
  marker as "". Unreadable is the only passing sanctioned form; the note's values and the gap description are
  accurate (marker assignments, range 2-3, state-only block 4, no place for block 3). Correct handling (O1).
- cheng2012 (5; single, `p.2 header`): page 1 is a cover with the names only; page 2 prints the author line with
  membership designations and one unmarked block: Department of Electronic Engineering, The Chinese University of
  Hong Kong, Hong Kong, HK. Slots match the list. ok.
- pasquazi2010 (8; printed, slots from header): 1 Ultrafast Optical Processing + "INRS- Énergie, Matériaux et
  Télécommunications" (org as printed, alias to INRS), Varennes, CA; 2 Infinera Corp., Annapolis, US; 3 CUDOS,
  School of Physics + University of Sydney, state only, AU. Asterisk on Pasquazi = contact line. Question (6): org
  as printed is correct (committed INRS variants are all as printed). ok.
- bouwmeester1997 (6; single, slots from header): Institut für Experimentalphysik, Universität Innsbruck, Innsbruck,
  AT; detached umlauts written as intended (D282). Source is the arXiv repost (source.json route arxiv). ok.
- spillane2003 (4; single, slots from header): Thomas J. Watson Laboratory of Applied Physics, California Institute
  of Technology, Pasadena, US. ok.
- hayashi2011 (5; single): Optical Communications R&D Laboratories, Sumitomo Electric Industries, Ltd., Yokohama,
  JP; street and ward before the city not recorded (named by type only). Asterisk = contact line. List
  "Eisuke SASAOKA" auto-matched. ok.
- shimizu2022 (10; prose): P1 NTT Network Innovation Labs. + NTT Corporation, Yokosuka, JP (authors 1, 2, 5, 10);
  P2 same (authors 3, 4, 9) with clause P3 NTT Device Technology Laboratories, Atsugi, JP; P4 NTT Device Technology
  Laboratories, Atsugi, JP (authors 6-8). All subjects verified. ok.
- halioua2011 (8; printed, slots from header): 1 Laboratoire de Photonique et de Nanostructures, Marcoussis, FR (the
  CNRS unit code printed after it is a parent designation, not copied; no joint-unit wording printed); 2 Photonics
  Research Group, Department of Information Technology + Ghent University, Ghent, BE; 3 Université Paris Denis
  Diderot, Paris, FR. Raineri 1,3 + asterisk (contact). ok.
- chen2011f (3; single, slots from header): University of California + campus Santa Barbara (printed without a
  comma, D301 / D916 form), Department of Electrical and Computer Engineering, Santa Barbara, US. ok.
- krause2012 (5; printed, slots from header): 1 Thomas J. Watson, Sr., Laboratory of Applied Physics + California
  Institute of Technology, Pasadena, US; 2 School of Engineering and Applied Sciences + University of Rochester,
  Rochester, US. Asterisks = equal contribution, dagger = contact (footnotes checked). arXiv preprint. ok.
- pelc2011 (8; printed, slots from header): 1 E. L. Ginzton Laboratory, Stanford University, Stanford, US; 2
  Information Technology Laboratory, National Institute of Standards and Technology, Gaithersburg, US; 3 USTC
  Shanghai Institute for Advanced Studies, Shanghai, CN. ok.
- alloatti2011 (17; printed, slots from header): 1 IPQ + KIT, Karlsruhe, DE; 2 IMT + KIT, no city, DE; question (4):
  3 GigOptix Inc. with Switzerland only (country CH, no city) plus a second GigOptix site in Bothell, USA as a
  structured `more_orgs` entry (US printed in its own segment; AL1 block country US also passes because the window
  holds USA, so the checker does not decide it: CH is the place printed for GigOptix Inc., correct; AL2 without the
  entry passes too, so recording it is the extractor's correct choice, not checker-forced); 4 CEA + unit LETI,
  Grenoble, FR (committed form; the campus-site name and street not recorded); 5 Ghent University – IMEC (dash-joined,
  D416 (5) / D426) + Photonics Research Group, Gent, BE (department printed after the org not copied). Marker runs
  verified in both layers (Bogaerts 5 glued to "P. Dumon"). ok.
- bhandare2005 (6; prose, slots from header): "The authors are with" Chair for Optical Communication and
  High-Frequency Engineering, the University of Paderborn (article as printed), Paderborn, DE. ok.
- zhang2021h (13; printed, slots from header): 1 MOE key laboratory, TEDA institute and School of Physics chain +
  Nankai University, Tianjin, CN; 2 Collaborative Innovation Center of Extreme Optics + Shanxi University, Taiyuan,
  CN; 3 Collaborative Innovation Center of Light Manipulations and Applications + Shandong Normal University, Jinan,
  CN. Markers 4 / 5 / 6 = contact lines (dropped, verified by line start), asterisk = corresponding author. ok.
- kondratiev2023 (15; printed): 9 blocks (Technology Innovation Institute + Directed Energy Research Centre, Abu
  Dhabi, AE; Russian Quantum Center, Moscow; Skolkovo Institute of Science and Technology, Skolkovo; Moscow Institute
  of Physics and Technology, Dolgoprudny; Lomonosov Moscow State University + Faculty of Physics, Moscow (RU); SUSTech
  + Shenzhen Institute for Quantum Science and Engineering, Shenzhen; International Quantum Academy, Shenzhen; the
  Suzhou CAS institute (no comma, org as printed) + Key Laboratory of Nanodevices and Applications, Suzhou; USTC +
  Hefei National Laboratory, Hefei (CN)). List forms A. N. Danilin, K. N. Min'kov, Daria Sokol, Steevy Cordette,
  Wei Ge Liang auto-matched (initials agree). ok.
- ishii2009 (3; prose, slots from header): question (9): one statement for all authors; unit "Nippon Telegraph and
  Telephone Corporation (NTT) Photonics Laboratories" as printed before NTT Corporation (org), prefecture only
  (locality ""; IS1 with the prefecture as locality passes but is wrong under D288), JP. Matches the committed NTT
  forms (full company name inside the lab unit under NTT Corporation). ok.
- ladd2010 (6; printed): 1 Edward L. Ginzton Laboratory, Stanford University, Stanford, US; 2 Physikalisches
  Institut, Universität Stuttgart, no city (street and postal code only), DE; 3 Institute for Quantum Computing and
  Department of Physics and Astronomy + University of Waterloo, Waterloo, CA; 4 Perimeter Institute, Waterloo, CA; 5
  Nano Electronics Research Laboratories + NEC Corporation, Tsukuba, JP; 6 Frontier Research System + The Institute
  of Physical and Chemical Research (RIKEN), Wako, JP; 8 Centre for Quantum Photonics, H. H. Wills Physics Laboratory
  & Department of Electrical and Electronic Engineering + University of Bristol, Bristol, GB. Question (7): block 7
  prints the Joint Quantum Institute, the University of Maryland with its physics department, and NIST, College Park,
  USA. The extractor made JQI a unit of the University of Maryland with NIST in `more_orgs`, so Monroe's row carries
  an unmapped "University of Maryland" with a JQI unit. The committed form for every JQI block (6 batches) is the
  joint institute as org with the University of Maryland and NIST in `more_orgs`, no campus (D629 hickstein2019 F1
  corrected exactly this unit-of-one-partner reading); the department printed between the university and NIST is
  dropped (OFC contract rule). LA1 0 errors; JQI then maps by name (org_joint_quantum_institute): F2. Otherwise ok.
- kuramochi2010 (6; printed, slots from header): 1 NTT Basic Research Laboratories + NTT Corporation, Atsugi-shi (as
  printed, D366), JP; 2 CREST + "Japan Agency of Science and Technology" (as printed), Kawaguchi, JP. ok.
- boeck2010 (4; printed, slots from header): 1 Department of Electrical and Computer Engineering, University of
  British Columbia, Vancouver, CA; question (8): 2 "Currently at" (CUES currentlyat) present address: Centre National
  de la Recherche Scientifique (alias CNRS) + structured `more_orgs` Grenoble University with unit Grenoble Electrical
  Engineering Lab, no city (Grenoble printed only inside names), FR. BO2 (role affiliation) 2 errors. A joint-unit
  reading (lab as org, CNRS + university in `more_orgs`, D466) cannot pass: the block opens with CNRS directly after
  the cue, and no UMR wording is printed. ok.
- fleming1981 (2; prose, slots from header): question (3). The page render shows the author line (capitals,
  Mark W. Fleming, Member, IEEE, and Aram Mooradian); neither text layer carries it (the page also holds the end of
  the previous paper's biographies), so the names come from the footnote statements (M. W. Fleming, A. Mooradian),
  which the checker verifies. P1 "was with" Lincoln Laboratory + Massachusetts Institute of Technology, Cambridge,
  country "" (state only); P2 "He is now with" Central Research Laboratories + 3M Center, St. Paul, country ""
  (`present_address`; FL2 with US 2 errors); P3 Mooradian, same as P1. Org "3M Center" is the only printed form of
  the company (in lit_h06 gradkowski2023 it is a site name next to org 3M); FL1 (org 3M) also passes, but 3M Center
  is the printed string: keep it and alias it in the org round (O3). ok.
- behroozpour2016 (7; prose, slots from header, partial): statements 1 (B. Behroozpour) and 3 (N. Quack) "was with"
  the University of California, Berkeley, and continue in the same sentence with "and is currently with" (Bosch
  Research and Technology Center, Palo Alto, US; EPFL, Lausanne, CH); statement 2 University of California at
  Berkeley (four authors); statement 4 Finisar Corporation, Fremont, US. Question (2): the clause form indeed does not
  accept "and is currently with" (B2 / B3 clause blocks 4 / 2 errors), but the was-with statements verify on their
  own: B1 (both authors readable carrying P1 / P3, present addresses not recorded) 0 errors, 2 rows. That is the
  committed form for this exact gap (lit_h07 ishii2003, lit_h09 ozdemir2021, sibling lit_h109); lit_h56 jeong2020 is
  not a precedent (there the cue fell inside the recorded statement window and failed). Making the two authors
  unreadable withholds two verified affiliation-of-work rows: F1. Campus Berkeley (D301) on all three UC blocks,
  guest-editor line not an author: ok.
- satyan2009 (5; printed, slots from header): 1 / 2 Department of Electrical Engineering / Department of Applied
  Physics + California Institute of Technology, Pasadena, US (mail codes and street not recorded); 3 Telaris Inc.,
  Santa Monica, US; 4 "Current address" (D442) Raytheon Co. + Space and Airborne Systems, El Segundo, US. ok.
- kita2014 (3; prose, slots from header): "The authors are with" Graduate School of Engineering, Tohoku University,
  Sendai, JP. ok.
- leuthold2013 (20; prose): P1 the ETH-Zurich, Zurich, CH (Leuthold, Günter); P2 the Karlsruhe Institute of
  Technology, Karlsruhe, DE (7 authors); P3 the GigOptix, Inc., Zürich, CH; P4 the Rainbow Photonics AG, Zurich, CH
  (Jazbinsek, Günter); P5 the AMO GmbH, Aachen, DE; P6 the CEA + unit LETI, Grenoble, FR (site name and street not
  recorded); question (5): P7 "CEA Grenoble" printed before the city: org CEA + campus Grenoble (a distinct CEA
  centre, D301; IBM Research Europe + Zurich precedent), unit "the Department of Optronics", Grenoble, FR; LE1 (no
  campus) also passes, review-only; the campus form keeps the row unmapped until the registry has the centre (D301,
  no fallback), as designed. P8 / P9 Ghent University – IMEC + the Photonics Research Group, Department of
  Information Technology chain, Gent, BE. Peter Günter carries P1 and P4 (LE2 without P4: 2 errors, D354). List forms
  Christian G. Koos, W. Freude, Mojca Jazbinšek, T. Wahlbrink, H. Kurz, Jean-Marc Fédéli auto-matched. ok.
- jiang2011 (7; printed, slots from header): 1 National Institute of Standards and Technology, Boulder, US; 2 State
  Key Laboratory of Precision Spectroscopy + East China Normal University, Shanghai, CN (dangling "and"); 3 University
  of Colorado + Department of Physics, Boulder, US (the city follows the department, so no campus). ok.
- latkowski2015 (8; printed, slots from header, `p.2 header`): cover page 1; page 2 author line with markers: 1 COBRA
  Research Institute, Department of Electrical Engineering + Eindhoven University of Technology, Eindhoven, NL; 2
  Optics Research Group + TU Delft, Delft, NL; 3 SMART Photonics, Eindhoven, NL. ok.

## Fixes

Each replaced string occurs once in `headers.yaml` (line numbers of the stamped file). Both fixes applied together on
a scratch copy (FIX probe): 0 errors, 0 warnings; papers ok 25, unreadable 1; `header_rows.csv` 224 -> 227 rows
(behroozpour2016 #1 / #3 P1 / P3 University of California, Berkeley, org_university_of_california_berkeley;
ladd2010 #5 Joint Quantum Institute, org_joint_quantum_institute, + University of Maryland + NIST); `compare.csv`
2 `no_header` -> 0 and Monroe gains org_joint_quantum_institute; `unmapped_orgs.csv` key "University of Maryland,
Joint Quantum Institute" -> "University of Maryland" (no unit).

- F1 behroozpour2016 (lines 328, 330, 337, 339): record both was-with statements (lit_h07 ishii2003 form). Replace
  `  status: partial\n  slots_from_header: true\n  note: "no author list in the literature cache (slots from the header, D352); affiliations printed as footnote statements (prose); statements 1 (author 1)`
  with
  `  status: ok\n  slots_from_header: true\n  note: "no author list in the literature cache (slots from the header, D352); affiliations printed as footnote statements (prose); statements 1 (author 1)`
  then in the note replace
  `say was with (the affiliation of the work) and continue in the same sentence with and is currently with (present address); checker gap: the clause form does not accept and is currently with (lit_h56 jeong2020), so the present addresses cannot be recorded: authors 1 and 3 unreadable, carry their was-with statements, no rows; to re-record after a checker fix: author 1 University of California, campus Berkeley (US) and present address Bosch Research and Technology Center, Palo Alto, US; author 3 University of California, campus Berkeley (US) and present address EPFL, Lausanne, CH;`
  with
  `say was with (the affiliation of the work, recorded as P1 and P3) and continue in the same sentence with and is currently with plus a present address that the checker cannot attribute (no clause form for it), so the present addresses are not recorded (lit_h07 ishii2003, lit_h09 ozdemir2021 precedent): author 1 Bosch Research and Technology Center, Palo Alto, US; author 3 EPFL, Lausanne, CH;`
  then replace
  `{name: "Behnam Behroozpour", markers: ["P1"], unreadable: true}`
  with
  `{name: "Behnam Behroozpour", markers: ["P1"]}`
  and
  `{name: "Niels Quack", markers: ["P3"], unreadable: true}`
  with
  `{name: "Niels Quack", markers: ["P3"]}`
- F2 ladd2010 block 7 (line 277) and note (line 269): joint-institute form (lit_h02 / lit_h14 / lit_h27 / lit_h105,
  D629). Replace
  `{marker: "7", basis: printed, org: "University of Maryland", unit: "Joint Quantum Institute", more_orgs: ["National Institute of Standards and Technology"], locality: "College Park", country: "US"}`
  with
  `{marker: "7", basis: printed, org: "Joint Quantum Institute", more_orgs: ["University of Maryland", "National Institute of Standards and Technology"], locality: "College Park", country: "US"}`
  and in the note replace
  `block 7 prints the Joint Quantum Institute, the University of Maryland with its physics department after it (department not copied) and NIST (more_orgs);`
  with
  `block 7 prints the joint institute Joint Quantum Institute with the University of Maryland and NIST (recorded as three organizations, joint institute as org, no campus, as lit_h02 / lit_h14 / lit_h27 / lit_h105; the physics department printed between the university and NIST is dropped);`

## Observations (no YAML change)

- O1 pasquazi2011: a present-address footnote that prints the author's name between its symbol marker and the cue
  has no sanctioned recording: the name blocks the marker test, and an unrecorded cue right after the last block
  fails that block (or the previous one). The layout-basis forms PA4 / PA6 pass but stretch D173 / D286f (a printed
  marker recorded as layout). Owner list: either let the marker test skip a printed author name between marker and
  cue, or rule PA6 (marker `**`, basis layout, grade B) acceptable for this pattern. Re-record list: pasquazi2011
  #1-#8 (8 authors, 9 rows + 1 present address).
- O2 behroozpour2016: after F1 the present addresses (Bosch Research and Technology Center, EPFL) stay in the note
  until the clause pattern accepts "and is currently / now with" (same gap as ishii2003, ozdemir2021, lit_h109).
- O3 Org round: "3M Center" (fleming1981 present address) is the 1981 printed form of 3M; alias to org_3m with a
  curation note, or the coordinator may rule org "3M" (FL1 passes). "CEA, Grenoble" (leuthold2013 P7) waits for a CEA
  Grenoble centre record (D301). CEA + unit LETI rows map to org_cea while the registry also holds org_cea_leti
  (committed form; mapping question for the org round, not this batch).
- O4 Tool: `unmapped_orgs.csv` keys structured `more_orgs` members with the block's country, not the member's
  (alloatti2011 "GigOptix" listed with CH; its row in `header_rows.csv` correctly carries Bothell, US). The org-round
  request for GigOptix should read the row country.
- O5 Review-only alternatives that also pass (extractor forms follow the rules): leuthold2013 P7 without campus (LE1);
  ishii2009 locality = prefecture (IS1, wrong under D288); alloatti2011 block 3 country US (AL1, US is printed only in
  the second site's segment) or without the Bothell entry (AL2).
- O6 fleming1981: slot names are the footnote forms (M. W. Fleming, A. Mooradian); the page render prints Mark W.
  Fleming and Aram Mooradian (not in either text layer). Listed for the D426 review.

## Lists for the coordinator

- Re-record list: pasquazi2011 #1-#8 (after O1); behroozpour2016 #1 / #3 present addresses (after O2).
- D426 review list: fleming1981 #1 / #2 (initials-only slot names, full names on the page render only).
- Org round (20 unmapped strings, 19 after F2): 3M Center (O3), CEA, Grenoble (O3), GigOptix / GigOptix Inc. / the
  GigOptix, Inc. (O4), Grenoble University, Japan Agency of Science and Technology, Laboratoire de Photonique et de
  Nanostructures, Perimeter Institute, Raytheon Co., Telaris Inc., The Institute of Physical and Chemical Research
  (RIKEN), USTC Shanghai Institute for Advanced Studies, University of Colorado, University of Maryland (no campus on a
  plain `more_orgs` string, known C3 / G4 gap), University of Waterloo, Universität Innsbruck, Université Paris Denis
  Diderot, the Rainbow Photonics AG, the University of Paderborn.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived files byte-identical | batch as written |
| PA1 / PA5 / PA7 | pasquazi2011 `**` present address as printed / pdf / printed with Moss unreadable | 6 / 5 / 4 errors | name between marker and cue; cue in block 4 window |
| PA2 / PA3 / PA8 | no present-address block; Moss readable / unreadable with 4 / unreadable, block 4 dropped | 2 / 2 / 2 errors | cue falls into block 4 or block 3 window |
| PA4 / PA6 | present address basis layout with marker "" / marker `**` | 0 / 0 errors | pass, not sanctioned (O1) |
| B1 | behroozpour2016 #1 / #3 readable on P1 / P3, status ok | 0 errors | committed ishii2003 form (F1) |
| B2 / B3 | present addresses as clause blocks (both / Quack only) | 4 / 2 errors | no clause form for "and is currently with" |
| LA1 / LA2 | ladd2010 block 7 JQI as org + UMD + NIST / + NIST only | 0 / 0 errors | F2 form verified (UMD kept: printed) |
| FL1 / FL2 | fleming1981 P2 org 3M / country US | 0 / 2 errors | O3; no country printed |
| LE1 / LE2 | leuthold2013 P7 without campus / Günter without P4 | 0 / 2 errors | campus review-only; P4 required |
| AL1 / AL2 | alloatti2011 block 3 country US / without Bothell entry | 0 / 0 errors | checker does not decide; extractor form correct |
| IS1 | ishii2009 locality = prefecture | 0 errors | review-only; D288 says "" |
| BO2 | boeck2010 block 2 as affiliation | 2 errors | Currently at cue verified |
| FIX | F1 + F2 applied (scratch copy) | 0 errors, 0 warnings; rows 224 -> 227; no_header 2 -> 0 | fixes safe |

## Verdict

GO after F1-F2. F1 (behroozpour2016, 2 rows) restores two verified affiliation-of-work rows under the committed
ishii2003 / ozdemir2021 form; F2 (ladd2010 block 7) replaces a unit-of-one-partner reading of the Joint Quantum
Institute with the committed joint-institute form. Calls confirmed: pasquazi2011 unreadable (no sanctioned form
passes; O1); fleming1981 names from the statements, present address 3M Center + Central Research Laboratories, no
country; alloatti2011 GigOptix Inc. CH + structured GigOptix Bothell US, CEA + unit LETI; leuthold2013 P7 CEA + campus
Grenoble, Günter on P1 and P4; pasquazi2010 INRS org as printed; boeck2010 Currently at present address with CNRS +
structured Grenoble University, no city; ishii2009 NTT unit chain with empty locality; cheng2012 / latkowski2015
`p.2 header`; all fields and notes free of street, building, postal, box and contact text.
