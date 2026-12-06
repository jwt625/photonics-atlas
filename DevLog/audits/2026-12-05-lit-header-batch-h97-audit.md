---
title: Fresh-context audit of the lit author-affiliation batch lit_h97 (23 papers)
date: 2026-12-05
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on a scratch copy of lit_headers with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h97/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D412, D426, D442, D466, D546); D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h95 audit
verdict: GO with note-only fixes F1-F3; 124 slots audited, 123 recorded + 1 no_header (kachris2012 #2, correct handling under the current checker); 0 wrong slots; 0 wrong fields; 0 missed rows; 3 imprecise notes
---

# Lit header batch audit: lit_h97 (2026-12-05)

## Scope

Batch lit_h97: 23 papers. Numbered / lettered blocks for 10 (mahmudlu2023, tanaka2012a, parra2024, wan2020a,
alasaarela2011, yerolatsitis2014, engin2013, birks2012, tanabe2010, lin2023a); IEEE prose footnote statements for 8
(gu2007, kachris2012, bellegarde2018, grillot2004, jiang2010, prabhu2009, watts2010, solehmainen2006); single unmarked
blocks for 4 (ashtiani2022, winzer2011, nguyen2012, quan2011); one unmarked layout block next to a lettered present
address (alloatti2016). 124 slots in compare.csv, 11 papers `slots_from_header` (exactly the papers.csv rows with
`n_authors_meta` 0), 169 rows. Restricted corpus: this record names only authors, orgs, units, cities and countries;
no paper text is quoted, and no contact, street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h97 --corpus lit --codes <id> --pdf`
  (all 23), plus `--pages 2 3 4 5 6 7 8 9 10` for mahmudlu2023 (to find what the asterisk and dagger point to); output
  in the session scratchpad `h97_audit/show/` only.
- Per slot: printed name vs the `show` author list (or the header order for the 11 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subject names, "and also with" clauses, coverage of every statement that names an
  author).
- Committed batches grepped for each form question: University of Texas with campus Austin (2 earlier prose / printed
  blocks with the same `org` + `campus` form); Aalto University School of Electrical Engineering as org (1 earlier
  block); Alcatel-Lucent + unit Bell Labs (5 earlier blocks; Nokia + Bell Labs 4); Institut d'Electronique Fondamentale
  as org with Université Paris-Sud (and CNRS) in more_orgs (5 earlier blocks); the cited precedents lit_h92 park2005
  (present-address-only marker next to an unmarked layout block, University of California + campus) and thomson2010
  (SUPA unit chain; found in lit_h57, not lit_h58: F1); no committed precedent for an affiliation statement without a
  "with" verb (kachris2012).
- All 169 rows of `header_rows.csv` read by paper: roles primary 139, additional 28, present address 2 (alloatti2016
  a, wan2020a 2); basis printed 96, prose 60, single 11, layout 2; grade A 167, B 2 (alloatti2016 layout block);
  locators `p.1 header` 109, `p.1 footnote` 60; org match name 103, alias 42, unmapped 24 (10 strings).
  `compare.csv`: 123 `recorded`, 1 `no_header` (kachris2012 #2).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, tel, street,
  road, rd, avenue, blvd, rue, suite, room, hall, box, P.O., cedex, campus, building, each street / ward / site /
  prefecture token printed in this batch's blocks searched by its printed spelling and not repeated here, every 3+-digit
  token). Hits: the file comment, type words in notes ("street addresses", "postal boxes", "postal codes", "campus site
  name"), the field name `campus` and "D301" text, years, D-numbers, the sha256 in `check_stamp.txt`. No street,
  building number, postal code, P.O. box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h97_audit/probes/probe.py` + one edit file per variant, scratch `LIT_BASE` = copy of
  `lit_headers`, `RunLog` redirected to `h97_audit/logs/`). BASE_W: 0 errors, 2 warnings (mahmudlu2023 order differs;
  engin2013 explicit slot 7), derived files byte-identical to the stamped ones; `check_stamp.txt` matches
  `headers.yaml` (sha256 efa32518...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41, before the
  extractor's check (2026-12-05 19:55), unchanged during the audit. md5 of every repo batch file identical before and
  after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h97 | 23 / 23 | 124 | 123 | 1 (kachris2012 #2) | 0 | 0 slots; 3 notes (engin2013, watts2010, solehmainen2006) | 0 |

- Papers ok 22, partial 1 (kachris2012), unreadable 0. `slots_from_header` 11; `author_list_differs` 0; explicit
  slots 1 (engin2013 #7, required: EN1); dropped-marker entries 5 (wan2020a #1 a, #2 b, #12 c; tanabe2010 #1 a, #5 b;
  all contact footnotes); prose papers 8; unreadable authors 1 (kachris2012 #2); 10 unmapped org strings (24 rows).
- Per paper (slots / rows): mahmudlu2023 8 / 19; tanaka2012a 9 / 9; alloatti2016 2 / 3; gu2007 4 / 4; parra2024 3 / 4;
  kachris2012 2 / 1; wan2020a 12 / 13; alasaarela2011 9 / 10; ashtiani2022 3 / 3; yerolatsitis2014 3 / 3;
  bellegarde2018 8 / 25; grillot2004 5 / 10; jiang2010 6 / 6; winzer2011 2 / 2; nguyen2012 4 / 4; engin2013 15 / 15;
  prabhu2009 4 / 4; quan2011 2 / 2; birks2012 5 / 5; watts2010 5 / 6; solehmainen2006 4 / 4; tanabe2010 5 / 9;
  lin2023a 4 / 8.
- Privacy findings: 0. Notes: 20 correct, 3 imprecise (F1-F3).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (124) | 124 | 0 | 0 | 0 |
| markers (123 readable authors) | 123 | 1 unreadable (kachris2012 #2) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (169 rows) | 169 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 169 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (23) | 20 | 0 | 3 (F1-F3) | 0 |

## Per-paper findings

- mahmudlu2023 (8; printed): six numbered blocks, three of Leibniz University Hannover (Institute of Photonics;
  Hannover Centre for Optical Technologies; Cluster of Excellence PhoenixD with its parenthesized long name, all
  Hannover, DE); University of Twente with the laboratory / Mesa+ institute / department chain printed before it as one
  unit, Enschede, NL ("The Netherlands"); QuiX Quantum and Lionix Intl., Enschede, NL (the postal code is printed
  split around the city; only the city recorded). Markers in both layers match every author (Epping 5, 6: MA1 without
  6 3 errors; Young in lin2023a (LI1) and Honkanen in alasaarela2011 (AS1) probed the same way). Printed order puts Khodadad Kashi
  before van Rees, the list the reverse: D363 warning, slots by name. Klaus-J. Boller / list Klaus J. Boller and
  Jörn written for the detached umlaut (D282) auto-matched. The asterisk and dagger after authors 6 and 8 point to
  contact lines on page 6 (masked in `show`): symbols, no entry needed; the note's "corresponding authors" is right.
  ok.
- tanaka2012a (9; printed): Keio University Graduate School of Science and Technology, Yokohama-shi, JP; National
  Institute of Advanced Industrial Science and Technology, Tsukuba-shi, JP (city with -shi as printed, D366; ward /
  neighborhood and prefecture not recorded). ok.
- alloatti2016 (2; layout + printed): one unmarked MIT block (Cambridge, US) for the unmarked author R. J. Ram; marker
  a on Alloatti points to a "Current address" line (D442): ETH Zurich, Institute of Electromagnetic Fields (IEF),
  Zurich, CH as `present_address`. Alloatti carries only "a" and receives the unmarked MIT block as primary (row
  check: MIT primary + ETH present address), the lit_h92 park2005 form. AL1 (block a as affiliation) and AL2 (Alloatti
  without "a") 3 errors each. R. J. Ram / list Rajeev J. Ram auto-matched. Grade B correct for a single unmarked block
  next to a marked one (D286f). ok.
- gu2007 (4; prose, slots from header): statement 1 (Gu, X. Chen, R. T. Chen) Microelectronics Research Center,
  Department of Electrical and Computer Engineering, The University of Texas, campus Austin, Austin, US (D301; same
  form as two committed blocks; GU1 without the campus 0 errors, review-only); statement 2 (W. Jiang) Omega Optics Inc., Austin, US. GU2 (Jiang on P1) 5 errors.
  ok.
- parra2024 (3; printed): Universitat Politècnica de València, Nanophotonics Technology Center, Valencia, ES;
  Universidad de Valencia, Instituto de Ciencia de Materiales (ICMUV), Paterna, ES. Author 3's markers "a,*" printed
  on the next line in both layers; the asterisk is the correspondence line. ok.
- kachris2012 (2; prose, partial): statement 1 (C. Kachris) Athens Information Technology, Athens, GR recorded. The
  second sentence gives I. Tomkos's position at the same institute with "is a professor at", not a "with" verb. The
  checker's verb pattern (`VERB_RE`) accepts only is / are / was / were (also / now / currently / presently) with, so
  Tomkos on P1 (KA1) or on his own P2 block (KA2) fails (2 errors each); the coverage check (D361) does not see the
  sentence. Unreadable with no rows is the only passing form; no committed precedent for this sentence form. The data
  is clear in print (same org, city and country as P1), so the paper goes on the re-record list (O1). Correct handling.
- wan2020a (12; printed): MIT, Research Laboratory of Electronics, Cambridge, US (unit before org); block 2 "Present
  address" University of California printed with Berkeley and no comma: org University of California + campus
  Berkeley, locality Berkeley (D301, park2005 form), `present_address` (WA3 as affiliation 2 errors; WA4 without the
  campus 0 errors, review-only gap); Sandia National Laboratories, Albuquerque, US. Letter markers a, b, c on authors
  1, 2, 12 lead to three contact entries in the correspondence line at the end of the text (masked); asterisk =
  equal contribution (symbol). `dropped_markers` needed (WA5 without a on Wan 2 errors). WA6 (Englund without the c
  entry) passes with 0 errors: the last author's marker after "1," is not checked in this layout (known last-author
  gap, D442 / D557; O3); the entry is still right, c is printed in both layers. Author 4: printed Michael P. Walsh, list Michael E. Walsh. The checker matches by name;
  `slot: 0` is rejected (WA1, D302) and an explicit `slot: 4` passes (WA2) but adds nothing. The middle initials differ,
  so this is a D426 review-list case, as the note says (O2). Other list forms (Noel Wan, Isaac Harris, Sara
  Mouradian, Ian Christen, Tsung-Ju with U+2010) auto-matched. ok.
- alasaarela2011 (9; printed, slots from header): Aalto University School of Electrical Engineering with unit
  Department of Micro and Nanosciences, locality Aalto (the printed place; one committed block uses the same org);
  KIT, two institutes printed joined by "and" as one unit, Karlsruhe, DE; University of Eastern Finland, Department of
  Physics and Mathematics, Joensuu, FI. Honkanen 1, 3 (AS1 without 3: 1 error, only "block 3 used by no author"; the last author's second marker is not compared, known D442 / D557 gap, O3). ok.
- ashtiani2022 (3; single): University of Pennsylvania, Department of Electrical and Systems Engineering, Philadelphia,
  US. ok.
- yerolatsitis2014 (3; printed, slots from header): single block printed with marker 1 (D285): University of Bath,
  Department of Physics, Bath, GB ("UK"); the site name before the city not recorded. ok.
- bellegarde2018 (8; prose): statement 1 (Bellegarde, Pargon, Petit-Etienne): LTM as org with Centre National de la
  Recherche Scientifique and University Grenoble Alpes in `more_orgs` (the IEF / C2N / IMS / LTM joint-unit form,
  D466), Grenoble, FR (the CNRS / UGA words are extracted one per line in both layers; the checker joins them); "and
  also with" CEA, LETI, LTM: clause block P2 with CEA org, LETI unit (D546 form), LTM in `more_orgs`, Grenoble, FR.
  Statement 2 (five authors): the Commissariat à l'énergie atomique et aux énergies alternatives (full name as
  printed, unmapped) with unit LETI and University Grenoble Alpes in `more_orgs`, Grenoble, FR. Site name in both CEA
  blocks not recorded. BE1 (no clause block) 2 errors (D361), BE3 (Sciancalepore on P1) 4 errors; BE2 (P1 without
  more_orgs) and BE4 (P2 without LTM) pass (known review-only gap: dropped more_orgs not detected). E. Pargon /
  printed Erwine Pargon and Petit-Étienne auto-matched. ok.
- grillot2004 (5; prose, slots from header): "The authors are with" Institut d'Electronique Fondamentale with Université
  Paris-Sud in `more_orgs`, Orsay, FR (committed IEF form). ok.
- jiang2010 (6; prose): "The authors are with" Zhejiang University, Department of Information Science and Electronics
  Engineering (hyphenated across the line), Hangzhou, CN. ok.
- winzer2011 (2; single, slots from header): Bell Labs printed before Alcatel-Lucent: org Alcatel-Lucent + unit Bell
  Labs (5 committed blocks with this form; WZ1 Bell Labs org + Alcatel-Lucent more_orgs also passes, review-only),
  Holmdel, US. ok.
- nguyen2012 (4; single, slots from header): Yokohama National University, Department of Electrical and Computer
  Engineering, Yokohama, JP (ward before the city not recorded). ok.
- engin2013 (15; printed): University of Bristol with the centre / laboratory / department chain (Bristol, GB);
  Heriot-Watt University with the SUPA / school chain (Edinburgh, GB); TU Delft, Kavli Institute of Nanoscience, NL, and
  Toshiba Corporation, Corporate Research & Development Center, JP, both without a printed city (locality "" correct;
  EN2 locality Delft passes because the city is found inside the org name, the known D557 gap). Author 7 printed
  Sanders N. Dorenbos, list Sander N. Dorenbos: explicit `slot: 7` required (EN1 2 errors) and allowed (D287
  misspelling, distinctive family name, same initials). M. G. Tanner / Michael G. Tanner, R. H. Hadfield / Robert H.
  Hadfield auto-matched. Note cites the thomson2010 precedent in the wrong batch: F1. ok.
- prabhu2009 (4; prose, slots from header): "The authors are with" University of Alberta, Department of Electrical and
  Computer Engineering, Edmonton, CA. ok.
- quan2011 (2; single, slots from header): Harvard University, School of Engineering and Applied Sciences, Cambridge,
  US. ok.
- birks2012 (5; printed, slots from header): University of Bath, Department of Physics, Bath, GB; Universidad de
  Valencia, Departamento de Física Aplicada-ICMUV, Burjasot, ES; Waterford Institute of Technology, Waterford, IE.
  ok.
- watts2010 (5; prose): statement 1 (Watts, Trotter, Young, Lentine) Sandia National Laboratories, Albuquerque, US;
  statement 2 (Zortman) Sandia National Laboratories, Albuquerque, US (its first line extracted without word spaces in
  both layers) "and also with" the Center for High Technology Materials, University of New Mexico, Albuquerque, US
  (clause block P3). WT1 (no clause) 2 errors (D361); WT2 (Zortman on P1) 5 errors. Michael R. Watts / list Michael
  Robert Watts auto-matched. Note overstates the spacing artefact (only the first line lacks spaces): F2. ok.
- solehmainen2006 (4; prose, slots from header): "The authors are with" VTT Technical Research Centre of Finland
  (hyphenated across the line), Espoo, FI. The statement is extracted one word per line in both layers, not only in
  the text layer: F3. ok.
- tanabe2010 (5; printed, slots from header): markers printed with a closing parenthesis; NTT Corporation with unit
  NTT Basic Research Laboratories, Atsugi, JP; CREST-JST, Kawaguchi, JP (prefectures not recorded). Letter markers a
  (Tanabe) and b (Notomi) point to two contact lines: `dropped_markers` required (TB1 / TB2 2 errors each; TB2 shows
  the last-author marker check now works for this layout). ok.
- lin2023a (4; printed): author line in capitals as printed; The University of British Columbia, Department of
  Electrical and Computer Engineering, Vancouver, CA; Stewart Blusson Quantum Matter Institute, Vancouver, CA (printed
  without a parent; unmapped); The University of British Columbia, Department of Physics and Astronomy, Vancouver, CA.
  Donald Witt / list Donald M. Witt auto-matched. ok.

## Fixes

Note-only; no field, marker or slot changes. Each replacement string occurs once in `headers.yaml`.

- F1 engin2013 note (line 212): the thomson2010 precedent is in lit_h57 (lit_h58 has no thomson2010). Replace
  `(unit chain, lit_h58 thomson2010 form)` with `(unit chain, lit_h57 thomson2010 form)`
- F2 watts2010 note (line 274): only the first line of statement 2 lacks word spaces; the clause line is spaced.
  Replace
  `statement 2 (author 2) is printed without word spaces in both text layers and prints`
  with
  `the first line of statement 2 (author 2) is printed without word spaces in both text layers; the statement prints`
- F3 solehmainen2006 note (line 289): the one-word-per-line extraction is in both layers. Replace
  `extracted one word per line in the text layer;` with `extracted one word per line in both text layers;`

## Observations (no YAML change)

- O1 Re-record candidate once the checker accepts a statement without a "with" verb ("is a professor at <org>"):
  kachris2012 #2 Tomkos (Athens Information Technology, Athens, GR: the P1 values). Not worked around: KA1 / KA2 fail,
  and only `unreadable` passes.
- O2 D426 review list: wan2020a #4 (printed Michael P. Walsh, list Michael E. Walsh; middle initials differ, the
  checker matches both full given names and rejects `slot: 0`, D302; same initials-count gap as lai2025 / yeh2024,
  D546). D412 candidate only if the list form is shown to be wrong; not decidable offline.
- O3 Known checker gaps reconfirmed, review-only: last author's later markers not compared (WA6, wan2020a #12 "1,c"
  passes without the c entry; AS1, alasaarela2011 #9 without 3 is caught only because block 3 then has no author;
  tanabe2010 #5 b is checked, TB2); dropped `more_orgs` pass (BE2, BE4); campus omission passes (WA4, GU1);
  a city found only inside the org name passes as locality (EN2, D557); org / unit order for Bell Labs not enforced
  (WZ1).
- O4 alasaarela2011 locality "Aalto" is the printed place (a postal locality inside Espoo); kept as printed (D366),
  flag for the org round only if Aalto rows are normalized.

## Lists for the coordinator

- Re-record list: kachris2012 #2 (O1).
- D426 review list: wan2020a #4 (O2).
- Org round (10 unmapped entries, 9 org names, 24 rows): Aalto University School of Electrical Engineering, FI (4);
  Athens Information Technology, GR (1); CREST-JST, JP (4); Commissariat à l'énergie atomique et aux énergies
  alternatives + unit LETI, FR (5; alias candidate for `org_cea`, which the clause block's "CEA" already matches); Lionix Intl., NL (1); QuiX Quantum, NL (1);
  Stewart Blusson Quantum Matter Institute, CA (4); Universidad de Valencia, ES (3, two units); Waterford Institute of
  Technology, IE (1).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE_W | none | 0 errors, 2 warnings; derived files byte-identical | batch as written |
| KA1 / KA2 | kachris2012 Tomkos on P1 / on his own P2 block (status ok) | 2 / 2 errors | "is a professor at" not verifiable; unreadable required |
| EN1 / EN2 | engin2013 without slot 7 / block 3 locality Delft | 2 / 0 errors | explicit slot required; EN2 review-only gap (city inside the org name) |
| WA1 / WA2 | wan2020a Walsh `slot: 0` + differs / explicit `slot: 4` | 1 / 0 errors | name match forced (D302); D426 review |
| WA3 / WA4 | block 2 as affiliation / without campus | 2 / 0 errors | present address verified; campus review-only |
| WA5 / WA6 | Wan without dropped a / Englund without dropped c | 2 / 0 errors | WA6 = last-author gap (O3) |
| AL1 / AL2 | alloatti2016 block a as affiliation / Alloatti without a | 3 / 3 errors | present address and marker verified |
| BE1 / BE2 / BE3 / BE4 | bellegarde2018 no clause block / P1 without more_orgs / Sciancalepore on P1 / P2 without LTM | 2 / 0 / 4 / 0 errors | clause and subjects verified; more_orgs review-only |
| WT1 / WT2 | watts2010 no clause block / Zortman on P1 | 2 / 5 errors | clause and subject verified |
| TB1 / TB2 | tanabe2010 without dropped a / without dropped b | 2 / 2 errors | contact markers required |
| GU1 / GU2 | gu2007 without campus / Jiang on P1 | 0 / 5 errors | campus review-only; statements verified |
| WZ1 | winzer2011 Bell Labs org + Alcatel-Lucent more_orgs | 0 errors | review-only form; committed majority kept |
| MA1 / LI1 / AS1 | Epping without 6 / Young without 3 / Honkanen without 3 | 3 / 3 / 1 errors | markers verified; AS1 via the unused block only |
| FIX_W | F1-F3 applied (write run on a second scratch copy) | 0 errors, 2 warnings; derived files byte-identical; 3 note lines differ | fixes safe |

## Verdict

GO. Apply F1-F3 (note text only; no derived-file change). No slot, marker, field, role or locator change. Re-record
kachris2012 #2 after a checker change for statements without a "with" verb; wan2020a #4 to the D426 review list.
