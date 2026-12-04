---
title: Fresh-context audit of the lit author-affiliation batch lit_h91 (25 papers)
date: 2026-12-04
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes / one page render; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h91/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 through D941 (D352-D369, D412, D416, D426, D442, D466, D882, D916); D249, D285, D287, D288, D301 from DevLog-008; format from the lit_h90 audit
verdict: GO; 187 slots audited, 187 recorded, 0 wrong fields, 0 gaps to record; 1 imprecise note (feuchter1994, F1 wording only, no row change); all eight extractor calls confirmed
---

# Lit header batch audit: lit_h91 (2026-12-04)

## Scope

Batch lit_h91: 25 papers. Numbered blocks for 16 (park2024, luo2019, guha2017, liang2022a, lin2016a, ledezma2023,
ronn2020, yin2021, guo2022a, liu2022i, yuan2022, jost2015, godey2014, winkler2024a, olsson2018a; plus the present-address
symbol block of winkler2024a), IEEE prose footnote statements for 5 (zaman2008, feuchter1994, hjelme1991,
pezeshki2014, camatel2008), grouped layout for 2 (espinola2005, espinola2004), single unmarked block for 3
(kurczveil2016, park2020; yoo1996 as a "The author is with" single-author footnote). 187 slots (compare.csv), 8 papers
`slots_from_header`; 259 rows. Restricted corpus: this record names only authors, orgs, units, cities and countries;
no paper text is quoted and no contact, street, building, mail-code, P.O. box or postal text is copied (such spans
are named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h91 --corpus lit --codes <id> --pdf`
  (all 25); output in the session scratchpad `h91_audit/show/` only.
- Per slot: printed name vs the `show` author list (or the header order for the 8 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subject names, was / is now / pronoun statements, coverage).
- Masked contact lines: the leading marker of each contact line in `text.md` read without keeping the line (ronn2020
  lines start with 8, 9, 10; yin2021 with 6, 7, 8; luo2019 and guo2022a with the dagger / double dagger; liu2022i,
  winkler2024a, olsson2018a, ledezma2023, yuan2022 with the asterisk). Equal-contribution footnotes read on the page
  (ronn2020 7, liu2022i 7, luo2019 asterisk, yuan2022 dagger, jost2015 dagger printed at the end of the paper text).
- feuchter1994: page 1 of `source.pdf` rendered at 200 dpi to the scratchpad and the footnote looked at: the print
  reads "Technical University of Denmark" (correct spelling); the log-number line is printed after the statement, not
  inside it. "Denmak" and the interleaving exist only in both text layers (OCR).
- Committed lit batches grepped for each form question: C2N blocks (21 committed, all org + CNRS / Paris-Sud /
  Paris-Saclay in more_orgs, English and French names, as printed), French joint units as org (D285 / D466: IMS, LKB,
  IEMN precedents), MPQ (one committed record as a unit of Université de Paris, printed differently), FEMTO-ST (one
  committed record as Institut FEMTO-ST + CNRS + UFC in more_orgs), University of Colorado + campus Boulder (11
  committed, 1 without campus), University of California + campus Santa Barbara (171 committed vs 2 one-string),
  Time and Frequency Division (13 committed without a number; this is the first printed with one), Aalto (3 committed
  as "Aalto University" + unit, where printed so; no committed "Aalto University School of ..." string), adar1994
  (lit_h50) and kitoh1995 (lit_h85) OCR-garble precedents. Registry: `org_aalto_university` and
  `org_technical_university_of_denmark` exist; no Mikroelektronik Centret org or alias.
- All 259 rows of `header_rows.csv` read by paper: roles primary 223, additional 32, present address 4; basis printed
  217, prose 23, grouped 10, single 9; grade A 259; locators `p.1 header` 235, `p.1 footnote` 24; org match name 194,
  alias 7, alias:no_parenthetical 12, ror:no_parenthetical 6, name:no_parenthetical 2, unmapped 38. `compare.csv`: 187
  `recorded`, 0 `order_differs`.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, building,
  street, road, route, rue, avenue, ave, suite, ste, room, hall, box, P.O., cedex, mail-code token, each street /
  site / postal token printed in this batch's blocks searched by its printed spelling and not repeated here, every
  2+-digit token). Hits: the file comments; type words in notes ("street addresses", "postal codes", "P.O. boxes",
  "suite", "Cedex", "campus mail code", "building", "site name", "log-number line"); author indices and marker numbers;
  "Division 688" (NIST division number inside the printed unit, see call 5); the yoo1996 note names the state
  abbreviation printed with Red Bank (as committed notes do). No street, building number, postal code, P.O. box, mail
  code or e-mail text anywhere, notes included.
- Download stamps: page 1 of the IEEE papers carries a licensed-use stamp naming a university. Not recorded anywhere.
- Probes on scratch copies (`h91_audit/probes/probe.py` + `v0.py` / `v1.py`, scratch `LIT_BASE`, `RunLog` redirected
  to `h91_audit/logs/`; 56 runs: one base write run, 55 variants including the F1 note edit, which checks 0 errors /
  1 warning). BASE_W: 0 errors, 1 warning (winkler2024a explicit
  slot 8, D287), derived files byte-identical to the stamped ones. Checker `scripts/ofc_headers.py` last modified
  2026-12-02 01:41, before the extractor's stamped check (2026-12-04 01:08), unchanged during the audit. md5 of every
  repo batch file identical before and after the audit; `check_stamp.txt` matches `headers.yaml` (sha256
  16dbe1893e55...).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h91 | 25 / 25 | 187 | 187 | 0 | 0 | 0 (1 imprecise paper note, F1) | 0 |

- Papers ok 25, partial 0, unreadable 0; `slots_from_header` 8 (espinola2005, yoo1996, espinola2004, zaman2008,
  feuchter1994, pezeshki2014, jost2015, godey2014: exactly the papers.csv rows with `n_authors_meta` 0);
  `author_list_differs` 0; explicit slots 1 (winkler2024a #8); present addresses 4 rows (hjelme1991 P3, camatel2008
  P2, jost2015 block 2, winkler2024a dagger block); additional rows 32; dropped-marker entries 10 (contact lines
  ronn2020 #1 / #13 / #14, yin2021 #6 / #7 / #12; equal contribution ronn2020 #1 / #2, liu2022i #1 / #2); prose papers
  5; unreadable authors 0; 19 unmapped org strings (38 rows).
- Per paper (slots / rows): park2024 12 / 14; espinola2005 5 / 5; luo2019 6 / 7; guha2017 13 / 37; yoo1996 1 / 1;
  liang2022a 12 / 20; espinola2004 5 / 5; lin2016a 5 / 5; zaman2008 3 / 3; ledezma2023 9 / 10; ronn2020 14 / 24;
  feuchter1994 2 / 2; yin2021 12 / 20; hjelme1991 3 / 4; guo2022a 17 / 23; kurczveil2016 4 / 4; pezeshki2014 11 / 11;
  liu2022i 9 / 11; yuan2022 12 / 13; camatel2008 2 / 3; jost2015 6 / 7; park2020 4 / 4; godey2014 4 / 8; winkler2024a
  10 / 12; olsson2018a 6 / 6.
- Privacy findings: 0. Notes: 24 correct, 1 imprecise (feuchter1994, F1).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (187) | 187 | 0 | 0 | 0 |
| markers (187 readable authors) | 187 | 0 | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (259 rows) | 259 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 259 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (25) | 24 | 0 | 1 (feuchter1994) | 0 |

## Per-paper findings

- park2024 (12; printed, arXiv): Stanford Applied Physics and Ginzton Laboratory / Electrical Engineering, Stanford,
  US; NTT Research, Inc. + unit Physics & Informatics Laboratories, Sunnyvale, US. Star = contact line. Printed Taewon
  Park vs list "Tae-Won Park" (non-ASCII hyphen) matched automatically; Kevin K. S. Multani / Kevin Multani and Martin
  M. Fejer / M. M. Fejer matched. PK1 (Park without 2) 2 errors. ok.
- espinola2005 (5; grouped, slots from header): Columbia University + unit Microelectronics Sciences Laboratories, New
  York; IBM T.J. Watson Research Center, Yorktown Heights; no country printed in either block (country "" correct).
  "Richard M. Osgood Jr." (comma before Jr. not copied). ES1 (McNab on G1) 2 errors. ok.
- luo2019 (6; printed, preprint): Rochester Institute of Optics / ECE, Rochester; no country printed (LU1 country US 2
  errors). Asterisks equal contribution, dagger contact line (symbol marks, no entries needed). ok.
- guha2017 (13; printed, capitals): block 1 MPQ as org, more_orgs Université Paris Diderot, CNRS, Sorbonne Paris Cité,
  Paris, FR; block 2 C2N as org, more_orgs CNRS, Université Paris Sud, Université Paris-Saclay, Marcoussis, FR (site
  name and street not recorded); block 3 LPMC + Ecole Polytechnique, CNRS, Palaiseau; block 4 IEMN + CNRS, Villeneuve
  d'Ascq; block 5 A. F. Ioffe Physico-Technical Institute, Saint Petersburg, RU; blocks 6 / 7 Thales Research and
  Technology, III-V Lab, Palaiseau, FR. UMR numbers not recorded. All 13 marker runs checked in both layers. GU4
  (Berkovitz on 2) 2 errors; GU1 / GU2 / GU3 0 errors (review-only, see call 3). ok.
- yoo1996 (1; single, slots from header): "The author is with" Bell Communications Research, Red Bank, US, locator
  `p.1 footnote`. YO1 (prose P1) 2 errors: the singular subject is not read as naming the author, so single is the only
  passing form (lit_h87 brackett1990 / lit_h90 dai2018 precedent). ok.
- liang2022a (12; printed): ECNU SKL Precision Spectroscopy / XXL + School of Physics and Electronic Sciences,
  Shanghai; SIOM, CAS (org string as printed, SKL + CAS center as unit, pilot gao2021 form); Shanghai Research Center
  for Quantum Sciences; Shanxi University CIC Extreme Optics, Taiyuan; Shandong Normal University CIC, Jinan; all CN.
  Ya Cheng 1-6 (LG1 without 6: 1 error). ok.
- espinola2004 (5; grouped, slots from header): same layout and blocks as espinola2005; contact lines masked under each
  group. ok.
- lin2016a (5; printed, capitals): Harvard + unit SEAS, Cambridge; MIT Mathematics, Cambridge; Princeton EE,
  Princeton; all US. ok.
- zaman2008 (3; prose, slots from header): statement 1 (Zaman, Guo) MIT (full name with acronym) + RLE, Cambridge, US;
  statement 2 (Ram) "MIT" + EECS, Cambridge, US (ZA2 full name on P2: 4 errors, abbreviation as printed required). ZA1
  (Ram on P1) 5 errors. ok.
- ledezma2023 (9; printed, arXiv): Caltech EE, Pasadena, US; Jet Propulsion Laboratory alone, Pasadena, US (Caltech
  parent printed, not copied, D416 / D882 nehra2022 / D941 kudelin2024; LE1 with Caltech in more_orgs 0 errors,
  review-only). Luis Ledezma / Luis M., Robert Gray / Robert M., Luis Costa / Luís matched. ok.
- ronn2020 (14; printed, capitals): blocks 1 / 6 "Aalto University School of Science", block 4 "Aalto University
  School of Electrical Engineering" (printed without a comma, kept as one org string), Espoo, FI; block 2 Centre for
  Nanoscience and Nanotechnologies + more_orgs Université Paris-Sud, Paris, FR (city as printed; RO8 Orsay 2 errors);
  block 3 Southampton ORC, Southampton, GB; block 5 STMicroelectronics + unit Silicon Technology Development, Crolles,
  FR. Markers: 7 equal contribution (dropped on #1, #2), 8 / 9 / 10 contact lines (line starts confirmed). RO3 / RO4 /
  RO5 (contact entries removed) 2 errors each; RO7 (W. Zhang without 3) 3 errors. XAVIER LEROUX vs list "Xavier Le
  Roux" matched automatically (RO6 explicit slot 6 also 0 errors). ok.
- feuchter1994 (2; prose, slots from header, 1994 scan): "The authors are with" Mikroelektronik Centret, then the parent
  DTU name, then a building designation and postal code, Lyngby, Denmark. Recorded org Mikroelektronik Centret, Lyngby,
  DK. See call 1. Note imprecise (F1). ok.
- yin2021 (12; printed, capitals): SIOM, CAS (SKL + CAS center unit, Ultra-intense lower-case as printed), Shanghai;
  ECNU "XXL—The Extreme Optoelectromechanics Laboratory, School of Physics and Electronic Science" (em dash as
  printed), Shanghai; UCAS Center of Materials Science and Optoelectronics Engineering, Beijing; Shanxi, Taiyuan;
  Shandong Normal, Jinan ("People's Republic of China" -> CN). Markers 6 / 7 / 8 contact lines (line starts confirmed);
  YI1-YI3 2 errors each. DiFeng / DIFENG matched. ok.
- hjelme1991 (3; prose): P1 (Hjelme, Mickelson) University of Colorado + campus Boulder + ECE, locality Boulder,
  country "" (state + ZIP only; HJ3 US 2 errors); Beausoleil "was with" Boeing High Technology Center, Seattle (P2,
  primary) and "He is now with" Solidite Corporation, Redmond (P3 present address); countries empty (none printed).
  HJ1 (P3 as affiliation) 2 errors; HJ2 (Beausoleil without P3) 3 errors. "Raymond G . Beausoleil" (stray space) as
  "Raymond G. Beausoleil". ok.
- guo2022a (17; printed, arXiv): UC + campus Santa Barbara ECE; NIST, Boulder (street not recorded); University of
  Colorado + campus Boulder Physics / ECEE (campus mail codes not recorded); Caltech T. J. Watson Laboratory of Applied
  Physics, Pasadena; Yale Applied Physics, New Haven; Anello Photonics, Santa Clara; all US. Asterisks equal
  contribution, dagger / double dagger contact lines. GZ1 (Diddams without 7) 3 errors. John E. Bowers / John Edward,
  Mario Paniccia / Mario J. matched. ok.
- kurczveil2016 (4; single, capitals): Hewlett-Packard Labs, Palo Alto, US (street, state, postal not recorded). List
  "Marco Fiorentino B" is the D412 artefact, matched automatically (KU1 explicit slot 3 also 0 errors). ok.
- pezeshki2014 (11; prose, slots from header): "The authors are with" Kaiam Corporation, Newark, US. PZ1 (unprinted
  unit) 4 errors (negative control). ok.
- liu2022i (9; printed, capitals): UC + campus Santa Barbara ECE (printed without a comma; LI2 one-string form 0
  errors, review-only; campus form is the committed majority and the D916 h84 F1 form); Morton Photonics, West
  Friendship; NAU Applied Physics and Materials Science / Center for Materials Interfaces in Research and Applications
  (¡MIRA!), Flagstaff; University of Colorado + campus Boulder Physics; NIST + unit "Time and Frequency Division 688",
  Boulder; all US. Marker 7 equal contribution (LI3 without the entry 2 errors). ok.
- yuan2022 (12; printed, preprint): Caltech T. J. Watson Laboratory, Pasadena, US; Peking University EECS, Beijing, CN;
  UC + campus Santa Barbara + unit ECE Department, US; Anello Photonics, Santa Clara, US. Daggers equal contribution,
  asterisk contact. YU1 (Peng Liu without 2) 3 errors. ok.
- camatel2008 (2; prose): Camatel "was with" PhotonLab, Istituto Superiore Mario Boella, Torino, IT (P1, primary) and
  "He is now with" Nokia Siemens Networks (P2 present address, no place printed; CA2 Torino / IT 4 errors); Ferrero
  "is with" PhotonLab, Dipartimento di Elettronica, Politecnico di Torino, Torino, IT (P3). CA1 (P2 as affiliation) 2
  errors. Stefano / S. Camatel matched. ok.
- jost2015 (6; printed, capitals, slots from header): EPFL (full name with acronym), Lausanne, CH; block 2 "Currently
  at" CSEM (full name with acronym), Neuchâtel, CH, present address on T. Herr. JO1 (block 2 as affiliation) 2 errors.
  Daggers equal contribution (footnote printed at the end of the paper text), asterisk corresponding author. ok.
- park2020 (4; single): Nexus Photonics, Goleta, US (street, suite, state, postal not recorded). NEG (unprinted unit) 2
  errors. Tin Komljenovic / Komljenović matched. ok.
- godey2014 (4; printed, slots from header, arXiv): block 1 University of Franche-Comté + Department of Mathematics +
  CNRS (bracketed UMR label), Besançon, FR; block 2 FEMTO-ST Institute + CNRS, Besançon, FR; Optics Department not
  recorded (see call 4). Cedex dropped. ok.
- winkler2024a (10; printed, arXiv): Twente group / faculty / MESA+ chain, Enschede, NL; TOPTICA Photonics AG,
  Gräfelfing, DE; LioniX International BV, Enschede, NL; PHIX B.V., Enschede, NL (first printed place); dagger block
  "currently at" Chilas B.V. (present address, no place printed) on van Rees. See calls 7 and 8. Ronald Dekker / Ronald
  Haentjens Dekker, Adriano R. do Nascimento Jr. / A. R. do Nascimento, Klaus-J. / Klaus J. Boller matched. ok.
- olsson2018a (6; printed, capitals): Nokia Bell Labs, Holmdel, US; Corning Optical Communications, Ewloe, GB (OL1 US 2
  errors). Asterisk contact line. Samuel L.I. Olsson and Sethumadhavan / S. Chandrasekhar matched. ok.

## Extractor calls (verified)

1. feuchter1994 org Mikroelektronik Centret only: confirmed as the best passing record. The page render prints the
   parent correctly ("Technical University of Denmark"); both text layers read "Denmak" and interleave the log-number
   line, so the parent is an OCR garble, not a printed misspelling. Probes: DTU spelled correctly as org (FE1) 4
   errors; "Denmak" as org without `continued` (FE2) 4 errors, as more_orgs (FE3) 2 errors; the adar1994 / kitoh1995
   form with authors unreadable (FE4) 4 errors without `continued`; with `continued: "Denmak"` (FE6) 0 errors even with
   the authors readable, i.e. the checker would publish the garbled parent as a row. The extractor's form yields a true
   row without copying OCR text and follows the parent rule (named centre followed by its parent; D416). The
   unrecordable parent is a loss for org matching only: org round O2 (Mikroelektronik Centret as a child of / alias
   toward `org_technical_university_of_denmark`). The kitoh form is a valid alternative only with both authors
   unreadable (no rows); not preferred.
2. ronn2020 Aalto school names as one org string: confirmed as printed (no comma between university and school). RO1
   (org Aalto University + the same unit) 0 errors, review-only; the as-printed form follows D416 (5) (one-string
   printed names kept, aliases in the org round). C2N block as org + more_orgs Université Paris-Sud: confirmed (21
   committed C2N blocks use the same split; RO2 without more_orgs 0 errors, review-only).
3. guha2017 French joint units as orgs with CNRS / universities in more_orgs: confirmed (D285 / D466). Sorbonne Paris
   Cité is printed as its own segment between the UMR label and the street: more_orgs correct (GU1 without it 0
   errors, review-only). UMR numbers not recorded: correct (a number, not an org). "C2N-Marcoussis" is a site
   designation printed after the partner orgs and before the street: not an org, not recorded (GU3 with it in
   more_orgs 0 errors: the checker does not stop it; not recording it is right).
4. godey2014 block 2 Optics Department dropped: confirmed. GO1 (unit Optics Department) 2 errors (the block must start
   with its unit or org and the unit must be contiguous with the org; the bracketed label sits between them). GO4
   (Optics Department as a more_orgs member) passes with 0 errors but would record a department as an organization:
   wrong form, not a fix. Note says so.
5. liu2022i unit "Time and Frequency Division 688": confirmed. The number is NIST's division number printed inside the
   unit, not an address (the block prints no street); LI1 (unit without 688) 2 errors (unit / org not contiguous), so
   the as-printed unit is the only passing form. The address scan accepts it.
6. Campus forms: liu2022i / yuan2022 / guo2022a block 1 UC + campus Santa Barbara, guo2022a blocks 3 / 7, liu2022i block
   5 and hjelme1991 P1 University of Colorado + campus Boulder (D301; LI2 one-string 0 errors, review-only, committed
   majority is the campus form); ledezma2023 JPL without Caltech (D416; LE1 0 errors, review-only). Confirmed.
7. Markers: winkler2024a dagger as a present-address marker confirmed (WI1 dropping the block 2 errors: the cue then
   falls into the PHIX block; WI3 role affiliation 2 errors). ronn2020 8 / 9 / 10 and yin2021 6 / 7 / 8 as contact
   footnotes confirmed from the contact-line starts and RO3-RO5 / YI1-YI3 (2 errors each).
8. Slot matches: park2024 Taewon / Tae-Won, ronn2020 LEROUX / Le Roux and kurczveil2016 "Marco Fiorentino B" match
   automatically (no explicit slot needed or set). winkler2024a Peter / Petrus J. M. van der Slot: WI2 (no slot) 0
   matches, 2 errors; WI4 (slot 0) 1 error. Peter is the everyday form of the Dutch baptismal name Petrus, same
   initials P. J. M. and the same affiliation (Twente): a D287 alternate-name case, slot 8 correct (1 warning).

## Fixes (exact YAML edits)

- F1 (imprecise note, no row change) feuchter1994, line 198: the note says the log-number line is interleaved in the
  statement and that a district is printed; the page render prints the log-number line after the statement, and the
  word after the building number is part of the building designation. Replace

      then an interleaved log-number line and a building address; building, district and postal code not recorded

  with

      then a building designation; the page render prints Denmark and the log-number line after the statement, both text layers read Denmak and interleave the log-number line; building designation and postal code not recorded

  (and in the same note, "(OCR-garbled in both layers; parent not copied, D416)" may stay). Re-run
  `uv run python scripts/ofc_headers.py check lit_h91 --corpus lit` afterwards (stamp changes; rows unchanged at 259).

No other fix. No slot, marker, role, locator or block field is wrong.

## Observations (no YAML change)

- O1 feuchter1994: the checker accepts the OCR-garbled parent as a readable org row once `continued: "Denmak"` is set
  (FE6, 0 errors), the same gap as lit_h50 adar1994 A1. An OCR fold or a garble flag in the checker would let the
  block be recorded as unit Mikroelektronik Centret + org Technical University of Denmark; until then the current
  record is the right one. Re-record candidate.
- O2 Org round (19 unmapped strings, 38 rows): A. F. Ioffe Physico-Technical Institute (RU); Aalto University School of
  Science (2 rows) and Aalto University School of Electrical Engineering (3 rows) -> alias toward
  `org_aalto_university`; Bell Communications Research; Boeing High Technology Center; CSEM (full name with acronym);
  Centre for Nanoscience and Nanotechnologies (8 rows; English plural form of C2N, alias toward
  `org_centre_de_nanosciences_et_de_nanotechnologies`); Ecole Polytechnique; FEMTO-ST Institute (3 rows); Laboratoire
  de Physique de la Matière Condensée; Matériaux et Phénomènes Quantiques (3 rows); Mikroelektronik Centret (2 rows;
  DTU centre, see call 1); Istituto Superiore Mario Boella; Nokia Siemens Networks; Solidite Corporation; Sorbonne
  Paris Cité (3 rows); University of Franche-Comté; Université Paris Diderot (3 rows).
- O3 Known checker gaps reconfirmed, all review-only: one-string vs org + unit / campus splits pass (RO1, LI2); a
  dropped more_orgs member passes (RO2, GU1, GO2, LE1); a site designation or a department accepted as more_orgs (GU3,
  GO4); a joint-unit-as-unit form passes (GU2); an empty campus key passes (WI5); explicit slots on automatic matches
  pass (RO6, KU1).
- O4 D412 author-list correction candidate: kurczveil2016 #3 "Marco Fiorentino B".
- O5 `show` contact masking leaves a wrapped address fragment in its terminal output (camatel2008). Scratchpad only;
  nothing reaches the batch.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE_W | none | 0 errors, 1 warning; derived files byte-identical | batch as written |
| FE1 / FE2 / FE3 / FE4 / FE6 | DTU org correct spelling / "Denmak" org / "Denmak" more_orgs / kitoh form unreadable / "Denmak" org + continued | 4 / 4 / 2 / 4 / 0 errors | call 1; O1 garble gap |
| FE5 / FE7 | locality Copenhagen / Feuchter without P1 | 2 / 3 errors | city and statement coverage verified |
| RO1 / RO2 / RO6 | Aalto University + unit / C2N without more_orgs / explicit slot 6 | 0 / 0 / 0 errors | review-only (O3) |
| RO3 / RO4 / RO5 / RO7 / RO8 | contact entries removed / W. Zhang without 3 / Orsay | 2 / 2 / 2 / 3 / 2 errors | markers and city verified |
| YI1 / YI2 / YI3 | contact entries removed | 2 each | contact markers verified |
| GU1 / GU2 / GU3 / GU4 | without Sorbonne / MPQ as unit / C2N-Marcoussis in more_orgs / Berkovitz on 2 | 0 / 0 / 0 / 2 errors | call 3; O3 |
| GO1 / GO2 / GO3 / GO4 | Optics Department unit / without CNRS / without unit / Optics Department in more_orgs | 2 / 0 / 0 / 0 errors | call 4; O3 |
| LI1 / LI2 / LI3 | unit without 688 / UCSB one string / Liu without dropped 7 | 2 / 0 / 2 errors | call 5; call 6 |
| WI1 / WI2 / WI3 / WI4 / WI5 | dagger block removed / no slot / role affiliation / slot 0 / empty campus | 2 / 2 / 2 / 1 / 0 errors | calls 7, 8 |
| HJ1 / HJ2 / HJ3 | P3 affiliation / no P3 / P1 country US | 2 / 3 / 2 errors | present address and empty country verified |
| CA1 / CA2 | P2 affiliation / P2 Torino IT | 2 / 4 errors | present address with no place verified |
| JO1 | block 2 affiliation | 2 errors | Currently-at cue verified |
| YO1 | yoo1996 prose P1 | 2 errors | single required |
| ZA1 / ZA2 | Ram on P1 / P2 full MIT name | 5 / 4 errors | statements verified |
| ES1 / PK1 / LG1 / GZ1 / YU1 | one marker moved or removed | 2 / 2 / 1 / 3 / 3 errors | markers verified |
| LU1 / OL1 | country US unprinted / US for UK | 2 / 2 errors | countries verified |
| KU1 / LE1 | explicit slot 3 / JPL + Caltech more_orgs | 0 / 0 errors | review-only (O3) |
| PZ1 / NEG | unprinted unit (pezeshki2014 / park2020) | 4 / 2 errors | negative controls |
