---
title: Fresh-context audit of the lit author-affiliation batch lit_h105 (25 papers)
date: 2026-12-07
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h105/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D426, D442, D756); D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h102 / lit_h103 audits
verdict: GO after F1-F2 (field fixes, 5 rows) and F3-F7 (note text); 168 slots audited, 167 recorded + 1 no_header (zimmerman2004 #2, correct handling); 0 wrong slots; 2 wrong fields (moille2019 block 5 campus missing, zimmerman2004 P1 country empty although printed); 0 missed rows; 6 imprecise notes; 0 privacy findings
---

# Lit header batch audit: lit_h105 (2026-12-07)

## Scope

Batch lit_h105: 25 papers. Numbered blocks for 11 (lin2007, moille2019, singh2023, zhang2023j, li2024c, lihachev2021,
yu2023c, li2022d, wan2017a, fukui2021, shang2021a); IEEE prose footnote statements for 5 (zimmerman2004, fukui2020,
yu2018a, loi2018, piels2014); grouped unmarked blocks for 1 (buzaverov2024, D368); single unmarked blocks for 8
(surya2018, lamont2007, henry1986, suh2018b, sure2003, tanzilli2011, mathlouthi2008, bulgan2008). 168 slots in
compare.csv, 7 papers `slots_from_header` (exactly the papers.csv rows with `n_authors_meta` 0), 212 rows. Restricted
corpus: this record names only authors, orgs, units, cities and countries; no paper text is quoted, and no contact,
street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h105 --corpus lit --codes <id> --pdf`
  (all 25); output in the session scratchpad `h105_audit/show/` only.
- Footnote symbols: for every paper whose note names an asterisk / dagger / numbered contact marker, each footnote
  line of page 1 in `text.md` classified by its first character and by whether it is a contact line, a
  corresponding-author line or an equal-contribution line (no contact text copied). Contact markers confirmed:
  zhang2023j 5; yu2023c 7, 8; wan2017a 6, 7; fukui2021 2; bulgan2008 a; moille2019 one dagger line. Asterisk lines
  that are contact lines without a corresponding-author cue: zhang2023j, fukui2021, tanzilli2011, singh2023, lin2007
  (the lin2007 contact line lost its symbol in the extraction). buzaverov2024 prints no asterisk footnote; its only
  contact line is unmarked. lihachev2021 equal-contribution and dagger contact lines are printed at the end of the
  paper (not on page 1).
- Per slot: printed name vs the `show` author list (or the header order for the 7 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subject names, was-with / now-with statements, coverage of every statement that
  names an author).
- Committed batches grepped for each form question: University of Colorado + campus Boulder (about 40 committed
  blocks; hickstein2017 (lit_h102) and lu2019b (lit_h78) print the identical "Department of Physics, University of
  Colorado, Boulder, Colorado" form and record campus Boulder; the only committed block without campus is a lit_h51
  present address); Joint Quantum Institute + NIST / University of Maryland in `more_orgs`, no campus (6 committed
  blocks); Kowloon / HK (21 of 23 committed Kowloon blocks HK); City University of Hong Kong (Dongguan) and Shenzhen
  Research Institute forms (5 committed blocks); SIOM with the CAS parent in the org (12 blocks); ECNU XXL unit (10);
  HKUST Clear Water Bay with locality Hong Kong (5 notes, 6 blocks); Hewlett Packard Enterprise + unit Hewlett
  Packard Labs (7); Tyndall National Institute without University College Cork (30 of 31); X-Celeprint Limited (4);
  University of Sydney with locality empty (16 of 20); Tsinghua University + BNRist in the unit chain (1 earlier
  block); swapped Chinese name order with slot set (6 earlier notes); moller2001 (lit_h104) single-author "The
  author is with" as `single` + `p.1 footnote`; Laboratoire de Physique de la Matière Condensée (one lit_h88 / lit_h91
  homonym in Palaiseau with Ecole Polytechnique; the Nice block here is a different laboratory).
- All 212 rows of `header_rows.csv` read by paper: roles primary 179, additional 30, present address 3 (li2022d 2, 3;
  piels2014 P2); basis printed 132, single 40, prose 24, grouped 16; grade A 212; locators `p.1 header` 187,
  `p.1 footnote` 25; org match name 162, name:no_article 6, alias 14, alias:no_parenthetical 3, ror 3, unmapped 24
  (9 strings). `compare.csv`: 167 `recorded`, 1 `no_header` (zimmerman2004 #2); 0 `order_differs`.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, street,
  road, avenue, blvd, drive, rue, suite, room, hall, building, box, P.O., cedex, zip, chemin, parc, each street /
  building / box / site-code token printed in this batch's blocks searched by its printed spelling and not repeated
  here, every 3+-digit token). Hits: the file comment, type words in notes ("street address", "a building", "a site
  code", "postal codes", "contact line"), D-numbers, paper-id years. Wards in notes: fukui2021 Bunkyo, bulgan2008
  Aoba-ku, wan2017a Clear Water Bay (districts printed before the city, D366). No street, building name or number,
  postal code, P.O. box or e-mail text anywhere, notes included. zimmerman2004 note says "postal address" and names
  no street.
- Probes on scratch copies (`h105_audit/probes/probe.py` + one edit file per variant; scratch `LIT_BASE` holding a
  copy of lit_h105, `RunLog` redirected to `h105_audit/logs/`). BASE: 0 errors, 1 warning (singh2023 explicit slot
  11), derived files byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml` (sha256
  e23c3e48...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41, unchanged during the audit. md5 of
  every repo batch file identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h105 | 25 / 25 | 168 | 167 | 1 (zimmerman2004 #2) | 0 | 0 slots; 6 notes (F2 note part, F3-F7) | 2 fields (F1 moille2019 block 5, 4 rows; F2 zimmerman2004 P1, 1 row) |

- Papers ok 24, partial 1 (zimmerman2004), unreadable 0. `slots_from_header` 7 (lin2007, zimmerman2004, lamont2007,
  henry1986, tanzilli2011, mathlouthi2008, piels2014); `author_list_differs` 0; explicit slots 3 (singh2023 #11
  required: SG1; yu2018a #1 and loi2018 #2 not required: YL1 / LO1 auto-match, harmless); dropped-marker entries 8,
  all contact footnote (zhang2023j #11 5; yu2023c #2 7, #10 7 and 8; wan2017a #14 6, #15 7; fukui2021 #7 2;
  bulgan2008 #1 a); prose papers 5; grouped 1; unreadable authors 1 (zimmerman2004 #2); 9 unmapped org strings
  (24 rows; 8 strings / 20 rows after F1).
- Per paper (slots / rows): buzaverov2024 12 / 16; lin2007 3 / 3; moille2019 10 / 21; singh2023 11 / 11;
  zimmerman2004 2 / 1; zhang2023j 11 / 14; surya2018 4 / 4; li2024c 8 / 10; lamont2007 3 / 3; lihachev2021 11 / 11;
  fukui2020 5 / 5; yu2023c 10 / 16; henry1986 1 / 1; li2022d 8 / 10; yu2018a 5 / 5; wan2017a 15 / 18; suh2018b
  2 / 2; fukui2021 7 / 7; loi2018 10 / 10; sure2003 6 / 6; shang2021a 10 / 11; tanzilli2011 6 / 18; mathlouthi2008
  3 / 3; piels2014 2 / 3; bulgan2008 3 / 3.
- Privacy findings: 0. Notes: 19 correct, 6 imprecise or wrong (moille2019 via F1, zimmerman2004 via F2,
  buzaverov2024, zhang2023j, fukui2021, tanzilli2011, lihachev2021).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (168) | 168 | 0 | 0 | 0 |
| markers (167 readable authors) | 167 | 1 unreadable (zimmerman2004 #2) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (212 rows) | 207 | 0 | 0 | 5 (moille2019 block 5 campus, 4 rows: F1; zimmerman2004 P1 country, 1 row: F2) |
| roles (primary / additional / present address) | 212 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (25) | 19 | 0 | 6 (F1-F7 note parts) | 0 |

## Per-paper findings

- buzaverov2024 (12; grouped): the author line prints numeric markers 1-3, the blocks are printed unmarked, each under
  its own author group in abbreviated form: all twelve above block 1 (Bauman Moscow State Technical University, unit
  FMN Laboratory, Moscow, RU), Buzaverov, Baburin, Rodionov above block 2 (Dukhov Research Institute of Automatics
  (VNIIA), Moscow, RU), Ryzhikov above block 3 (Institute for Theoretical and Applied Electromagnetics Russia Academy
  of Science, as printed, Moscow, RU). The G markers agree exactly with the printed numeric markers (1 = G1, 2 = G2,
  3 = G3). Grouped (D368, grade A) is the correct basis; names in the group form match the list. BZ1 (Ryzhikov
  without G3) 1 error, BZ2 (Sergeev on G2) 2 errors: positions verified. Note: page 1 prints no asterisk footnote; the
  asterisk after Rodionov points to nothing printed and the contact line is unmarked: "asterisk marks the corresponding
  author" is not supported (F3). ok.
- lin2007 (3; printed, slots from header): Caltech, Department of Applied Physics, Pasadena; University of Rochester,
  Institute of Optics, Rochester; both print a state and postal code, no country (country "" correct; LN1 with "US"
  2 errors). ok.
- moille2019 (10; printed): NIST Microsystems and Nanotechnology Division, Gaithersburg, US; University of Maryland +
  campus College Park, IREAP and Maryland Nanocenter, US; Carnegie Mellon University, Electrical and Computer
  Engineering, Pittsburgh, US; NIST Time and Frequency Division, Boulder, US (street not recorded); block 5 prints
  "Department of Physics, University of Colorado, Boulder, Colorado": recorded without campus, against D301 and the
  committed form for the identical printing (hickstein2017, lu2019b, about 40 campus-Boulder blocks). MO1 (campus
  Boulder) 0 errors and maps the 4 rows to the registry's University of Colorado Boulder id (unmapped otherwise): F1.
  Block 6 Joint Quantum Institute + NIST + University of Maryland, College Park, US, no campus on the joint block (six
  committed blocks; MO2 with campus also passes, review-only). One dagger contact line carries both contacts. Gregory
  Moille / Gregory T. Moille auto-matched. Wrong field (F1).
- singh2023 (11; printed): DESY with the CFEL center as unit, country only (locality empty); University of Twente,
  Integrated Optical Systems, MESA+ Institute for Nanotechnology, Enschede, NL; LIGENTEC SA, Ecublens, CH (business
  park, street and postal code skipped; country printed before and after the city). Kärtner / Kaertner explicit slot
  11 required (SG1 2 errors) and allowed (D287 transliteration). Asterisk = contact line, as the note says. ok.
- zimmerman2004 (2; prose, slots from header, partial): statement 1 (Zimmerman, is-with) names Light Systems
  Associates (article not copied), locality Farmingdale, then a state, a postal code and the country USA; so `country: ""` is wrong and the note's "a state but no country" is false (ZM1 with
  "US" 0 errors): F2. Statement 2 for Spiekman prints only a street address with a city and country and no
  organization: no is-with statement, no block; `unreadable: true` with no rows is the only passing form (ZM2 2
  errors). The note's "private" is not printed (F2 note part). Correct handling for #2.
- zhang2023j (11; printed): Shanghai Jiao Tong University with the state key laboratory and school as unit, Shanghai,
  CN; Shanghai University of Engineering Science, School of Electronic and Electrical Engineering, Shanghai, CN
  (unmapped); Shanghai Research Center for Quantum Sciences, Shanghai, CN; Shandong Normal University, Collaborative
  Innovation Center of Light Manipulations and Applications, Jinan, CN. Chen 1,3,4 + dropped 5 (contact line
  confirmed; ZH1 2 errors). The asterisk line (Zheng) is a contact line without a corresponding-author cue (F4). ok.
- surya2018 (4; single): Yale University, Department of Electrical Engineering, New Haven, US. Asterisk = corresponding
  author line (confirmed). Chang-Ling Zou matches the list form with a non-ASCII hyphen. ok.
- li2024c (8; printed): City University of Hong Kong, Department of Electrical Engineering, Kowloon, HK; Sun Yat-sen
  University, School of Physics, Guanzhou (as printed), CN; City University of Hong Kong (Dongguan), Dongguan, CN;
  City University of Hong Kong Shenzhen Research Institute, Center of Information and Communication Technology,
  Shenzhen, CN; City University of Hong Kong, State Key Laboratory of Terahertz and Millimeter Waves, Kowloon, HK.
  All forms match committed blocks. Dagger equal contribution and asterisk corresponding author confirmed. ok.
- lamont2007 (3; single, slots from header): University of Sydney with the CUDOS centre and School of Physics as unit,
  no separate city (locality empty, committed majority 16 of 20; LM1 Sydney passes, review-only), AU. ok.
- lihachev2021 (11; printed): Swiss Federal Institute of Technology Lausanne (EPFL), Institute of Physics, Lausanne, CH
  (41 committed blocks with this org string); Purdue University, OxideMEMS Lab, West Lafayette, US. Asterisks
  (equal contribution) and dagger (contact) footnotes printed at the end of the paper, as the note says. The note's
  "EPFL followed by Lausanne inside the org name" inverts the printed order (Lausanne is printed inside the name
  before "(EPFL)"): F7. ok.
- fukui2020 (5; prose): "The authors are with" The University of Tokyo, Department of Electrical Engineering and
  Information Systems, School of Engineering, Tokyo, JP. Membership designations in the author line. ok.
- yu2023c (10; printed): SIOM, Chinese Academy of Sciences (CAS) as org with the state key laboratory and CAS center as
  unit, Shanghai, CN; University of Chinese Academy of Sciences, Beijing; ECNU XXL unit, Shanghai; Shanxi University,
  Taiyuan; Shandong Normal University, Jinan (People's Republic of China, CN); Hefei National Laboratory, Hefei. Cheng
  1,3,4,5,6 + dropped 7, 8 and Fang 3 + dropped 7 (contact lines confirmed; YC1 2 errors). QINFEN HUANG list form
  matched. ok.
- henry1986 (1; single, slots from header): "The author is with" AT&T Laboratories, Murray Hill, state and postal code,
  no country: `single` + `p.1 footnote` as moller2001 (lit_h104). HE1 (prose P1) 2 errors: the prose check does not
  read "The author" as naming the author, so the extractor's form is the only passing one. ok.
- li2022d (8; printed): Caltech, T. J. Watson Laboratory of Applied Physics, Pasadena, US; blocks 2 (hQphotonics Inc.,
  Pasadena, US) and 3 (Tsinghua University, State Key Laboratory of Precision Measurement Technology and Instruments,
  Department of Precision Instruments, Beijing, CN) carry the "Current address" cue: `present_address` (D442; LI1 as
  affiliation 2 errors); Jet Propulsion Laboratory, Pasadena, US (no parent printed). Streets not recorded. Dagger
  footnote (equal contribution) printed later in the paper; asterisk corresponding author confirmed. ok.
- yu2018a (5; prose): "The authors are with" Tsinghua University with the department and BNRist as one unit chain
  printed before the university, Beijing, CN (lit precedent; YU1 BNRist as `more_orgs` 2 errors: not one segment).
  "Yu Li" printed, list "Li Yu": swapped order, slot 1 set; YL1 shows the slot is not required (auto-match), harmless
  and consistent with the "slot set" precedents. ok.
- wan2017a (15; printed): UCSB without comma recorded as org + campus Santa Barbara (blocks 1, 3); Hong Kong University
  of Science & Technology, Department of Electronic and Computer Engineering, locality Hong Kong (district Clear Water
  Bay in the note), HK; Hewlett Packard Enterprise + unit Hewlett Packard Labs, Palo Alto, US (street skipped); Harvard
  University, School of Engineering and Applied Sciences, Cambridge, US. Lau 2 + dropped 6, Bowers 1,3 + dropped 7
  (contact lines confirmed; WA1 2 errors). John E. Bowers / John Edward Bowers auto-matched. ok.
- suh2018b (2; single): Caltech, T. J. Watson Laboratory of Applied Physics, Pasadena, US. Asterisk = corresponding
  author line (confirmed). ok.
- fukui2021 (7; printed, single block with marker 1): The University of Tokyo, School of Engineering, Tokyo, JP (ward
  Bunkyo in the note, street and postal code not recorded). Tanemura 1 + dropped 2 (contact line confirmed; FK1 2
  errors). The asterisk line (Fukui) is a contact line, not a corresponding-author line (F5). ok.
- loi2018 (10; prose): P1 are-with statement: org Tyndall National Institute (parent University College Cork printed after it) (article and parent not copied, 30 of 31 committed blocks), Cork, IE; P2 X-Celeprint Limited, Cork, IE
  (Trindade, Bower). Postal code not recorded. O'Callaghan typographic apostrophe: slot 2 set; LO1 shows it is not
  required, harmless. António José Trindade / printed Antonio Jose Trindade folded. ok.
- sure2003 (6; single): The University of Delaware (article as printed, D288; SR1 without the article also passes),
  Department of Electrical and Computer Engineering, Newark, state and postal code, no country (country ""). Note
  says "a building", names none. ok.
- shang2021a (10; printed): UCSB without comma as org + campus (blocks 1 Materials Department, 2 Department of
  Electronic and Computer Engineering, as printed); Intel Corp., Santa Clara, US; Stanford University, Department of
  Material Science and Engineering, Stanford, US. Dagger (equal contribution) printed later in the paper; asterisk
  corresponding author confirmed. ok.
- tanzilli2011 (6; single, slots from header): Laboratoire de Physique de la Matière Condensée with CNRS and Université
  de Nice - Sophia Antipolis in `more_orgs` (UMR number not copied, D285 joint unit printed as a separate organization
  of both), Nice, FR; campus name, postal code and Cedex not recorded. TZ1 (Université de Nice dropped from
  `more_orgs`) passes: review-only gap. The asterisk on Tanzilli points to a contact line, not a corresponding-author
  line (F6). ok.
- mathlouthi2008 (3; single, slots from header): Intel Corporation, Santa Clara, no country; street and site code
  not recorded. ok.
- piels2014 (2; prose, slots from header): P1 was-with statement for Piels: University of California + campus
  Santa Barbara, locality Santa Barbara (the only place printed, as committed campus-only prose blocks), no
  country; primary (the affiliation of the work, D354). P2 pronoun now-with statement: Technical University
  of Denmark, Department of Photonic Engineering, Lyngby, DK, `present_address` (PI1 as affiliation 2 errors; PI2
  Piels without P1 4 errors). P3 Bowers, University of California + campus Santa Barbara, Department of Electrical and
  Computer Engineering, Santa Barbara, US. ok.
- bulgan2008 (3; single): Tohoku University, Department of Nanomechanics, Sendai, JP; ward in the note, street and
  postal code not recorded. Letter a after Bulgan = contact footnote (confirmed; BU1 2 errors). ok.

## Fixes

Each replaced string occurs once in `headers.yaml` (asserted by the probe runner).

- F1 moille2019 block 5 (line 45) and note (line 39): campus Boulder (D301; identical printing recorded with campus in
  hickstein2017 and lu2019b). Replace
  `{marker: "5", basis: printed, org: "University of Colorado", unit: "Department of Physics", locality: "Boulder", country: "US"}`
  with
  `{marker: "5", basis: printed, org: "University of Colorado", campus: "Boulder", unit: "Department of Physics", locality: "Boulder", country: "US"}`
  and replace
  `followed by College Park (block 2: org + campus, D301);`
  with
  `followed by College Park (block 2: org + campus, D301); block 5 prints University of Colorado, Boulder (org + campus, D301; lit_h102 hickstein2017 form);`
- F2 zimmerman2004 P1 (line 84) and note (line 82): the statement prints USA after the postal code; "private" is not
  printed. Replace
  `org: "Light Systems Associates", locality: "Farmingdale", country: ""`
  with
  `org: "Light Systems Associates", locality: "Farmingdale", country: "US"`
  and replace
  `statement 1 prints the Light Systems Associates (article not copied) and a state but no country; the statement for author 2 gives only a private postal address`
  with
  `statement 1 prints the Light Systems Associates (article not copied), a state and the country; the statement for author 2 gives only a postal address`
- F3 buzaverov2024 note (line 6): no asterisk footnote is printed. Replace
  `asterisk marks the corresponding author; contact line not recorded`
  with
  `asterisk after author 12 points to no printed footnote; the unmarked contact line not recorded`
- F4 zhang2023j note (line 91): the asterisk line is a contact line. Replace
  `daggers mark equal contribution, asterisk the corresponding author; marker 5`
  with
  `daggers mark equal contribution, asterisk a contact line; marker 5`
- F5 fukui2021 note (line 280): same. Replace
  `author line printed in capitals; asterisk marks the corresponding author; marker 2 (author 7)`
  with
  `author line printed in capitals; asterisk marks a contact line; marker 2 (author 7)`
- F6 tanzilli2011 note (line 346): same. Replace
  `asterisk marks the corresponding author; street, postal code and Cedex`
  with
  `asterisk marks the contact line; street, postal code and Cedex`
- F7 lihachev2021 note (line 153): printed order. Replace
  `block 1 prints EPFL followed by Lausanne inside the org name`
  with
  `block 1 prints Lausanne inside the org name before (EPFL), then the city Lausanne`

## Observations (no YAML change)

- O1 zimmerman2004 #2 (Spiekman): the footnote prints only a street address, city and country; no organization, so no
  block and no rows. Not inferred.
- O2 Checker gap: a prose block's country is accepted when it is printed only in a following unrecorded statement
  (ZM3: zimmerman2004 P1 with "NL" 0 errors, "The Netherlands" belongs to Spiekman's statement). The F2 value US is
  printed in Zimmerman's own statement.
- O3 Known review-only checker gaps reconfirmed: a dropped `more_orgs` member passes (TZ1); campus on a joint block
  passes (MO2); locality from an org name passes (LM1 Sydney); article omission passes (SR1). Redundant explicit slots
  pass silently (YL1, LO1).
- O4 Org round: "Laboratoire de Physique de la Matière Condensée" is a homonym (Nice here, Palaiseau in the lit_h88 /
  lit_h91 block): the alias must be keyed by city or partner.

## Lists for the coordinator

- Re-record list: none.
- D426 review list: none beyond the D287 cases (singh2023 #11 Kärtner / Kaertner; yu2018a #1 swapped order; loi2018
  #2 apostrophe).
- Org round (after F1: 8 unmapped strings, 20 rows): AT&T Laboratories, no country (1); Dukhov Research Institute of
  Automatics (VNIIA), RU (3); Institute for Theoretical and Applied Electromagnetics Russia Academy of Science, RU (1);
  Laboratoire de Physique de la Matière Condensée, FR (6; O4); Light Systems Associates, US after F2 (1); Shanghai
  University of Engineering Science + unit School of Electronic and Electrical Engineering, CN (1); University of
  Maryland in the JQI block, US (1; committed form); Université de Nice - Sophia Antipolis, FR (6).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 1 warning; derived files byte-identical | batch as written |
| MO1 | moille2019 block 5 with campus Boulder | 0 errors; 4 rows map to the University of Colorado Boulder id | F1 safe |
| MO2 | moille2019 block 6 with campus College Park | 0 errors | review-only; committed joint-block form kept |
| ZM1 / ZM3 | zimmerman2004 P1 country US / NL | 0 / 0 errors | F2 safe; O2 gap (NL from the next statement) |
| ZM2 | zimmerman2004 Spiekman readable with no markers | 2 errors | unreadable required |
| BZ1 / BZ2 | buzaverov2024 Ryzhikov without G3 / Sergeev on G2 | 1 / 2 errors | grouped positions verified |
| SG1 / YL1 / LO1 | singh2023 / yu2018a / loi2018 without explicit slot | 2 / 0 / 0 errors | singh2023 slot required; the other two redundant |
| PI1 / PI2 | piels2014 P2 as affiliation / Piels without P1 | 2 / 4 errors | present address and was-with statement verified |
| HE1 | henry1986 as prose P1 | 2 errors | single + footnote locator is the only passing form |
| LI1 | li2022d block 2 as affiliation | 2 errors | Current address cue verified (D442) |
| ZH1 / WA1 / YC1 / FK1 / BU1 | last-author or first-author contact marker removed from dropped_markers | 2 errors each | dropped markers required |
| YU1 | yu2018a BNRist as more_orgs | 2 errors | unit chain is the only passing form |
| LN1 | lin2007 block 2 country US | 2 errors | no country printed |
| TZ1 / LM1 / SR1 | tanzilli2011 without Université de Nice / lamont2007 Sydney / sure2003 without article | 0 errors each | review-only alternatives; extractor forms follow the rules |
| FIX | F1-F7 applied (scratch copy) | 0 errors, 1 warning; 9 YAML lines differ; derived diff only the 4 moille2019 rows (mapped), the zimmerman2004 row (US) and their compare / unmapped lines | fixes safe |

## Verdict

GO after F1-F7. F1 and F2 change fields (moille2019 block 5 campus Boulder, 4 rows now mapped; zimmerman2004 P1
country US); F3-F7 change note text only. Extractor calls in the brief confirmed: zimmerman2004 partial with
Spiekman unreadable and no rows; yu2018a swapped-order slot (redundant but harmless), loi2018 apostrophe slot
(redundant but harmless), singh2023 Kärtner slot (required); piels2014 was-with UCSB as the work affiliation and
now-with DTU as present address; henry1986 single block with footnote locator (moller2001 form); buzaverov2024
grouped (D368, G markers equal to the printed numerals); li2022d Current address blocks as present addresses (D442);
tanzilli2011 LPMC with CNRS and Université de Nice - Sophia Antipolis in `more_orgs`, UMR number not copied. No
street, building, postal code, P.O. box or e-mail text in any batch file, notes included.
