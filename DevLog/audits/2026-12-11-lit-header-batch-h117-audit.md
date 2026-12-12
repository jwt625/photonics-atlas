---
title: Fresh-context audit of the lit author-affiliation batch lit_h117 (26 papers)
date: 2026-12-11
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders and probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h117/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011 D285, D287, D301, D352, D354, D361, D366, D368, D369, D416, D882, D941, D1087; format from the lit_h114 audit
verdict: GO after F1 (one block, wrong org mapping on 1 row) and F2-F3 (note wording); 169 slots audited, 165 recorded, 4 no_header (correct); 201 rows; 1 wrong block (1 row); 2 imprecise notes; 0 privacy findings
---

# Lit header batch audit: lit_h117 (2026-12-11)

## Scope

Batch lit_h117: 26 papers (22 ok, 2 partial levy1996 and mcmanamon1996, 2 unreadable kihara1996 and adar1994a;
11 `slots_from_header`: levy1996, haus1998, kharel2016, yamada1998, karim2000, kihara1996, koch1990, harty2014,
behunin2018, adar1994a, martinelli1994; the other 15 papers have an author list). 169 slots in compare.csv, 201 rows in
header_rows.csv, 1 slot-0 author (mcmanamon1996 Huy Q. Nguyen), and 8 printed authors without slots (kihara1996 4,
adar1994a 4; unreadable papers, `authors: []`). Restricted corpus: this record names only authors, orgs, units,
cities and countries; no contact, street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h117 --corpus lit --codes <id>`
  with and without `--pdf` (52 dumps, scratchpad `h117_audit/show/`). Page 1 of levy1996, mcmanamon1996, kihara1996
  and adar1994a rendered with pdftoppm at 200 dpi (scratchpad `h117_audit/render/`) to settle the OCR calls.
- Per slot: printed name vs the author line and the `show` author list (or the header order for header-slot
  papers); markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role; locator;
  note.
- Contact markers confirmed by the first characters of the contact lines only (itoh2020 / itoh2022 marker 3; sia2020
  markers 5, 6; galiev2018 marker 5 = equal-contribution line; bao2016 asterisk and dagger lines on page 5 of the
  PDF; galiev2020 asterisk and dagger lines; xue2021a asterisk = equal contribution, dagger / double dagger / section
  = contact lines). No address text read into this record.
- Committed batches grepped for each form question: Jet Propulsion Laboratory blocks (14 earlier blocks record JPL as
  org, parent not copied; galiev2020 is now the only `unit: "Jet Propulsion Laboratory"` block in all batches);
  "ATkT" (lit_h50 adar1994 P2 kept as printed, the one author carrying it (Serbin) unreadable; lit_h104 heismann1994 unreadable,
  nothing recorded, render reading in the note); FEMTO-ST / bracketed CNRS UMR label (lit_h91 godey2014: CNRS in
  more_orgs, Optics Department after the bracket not recorded); UMBC (lit only this batch with campus form; one
  earlier grouped block prints the name joined); University of California at <campus> (lit_h59, h72, h76 campus
  form); Laboratoire Matériaux et Phénomènes Quantiques (earlier as org, as unit and now as more_orgs); single-author
  "The author is with" (lit_h64 dong2016 single + footnote locator); NTT Opto-electronics Laboratories with a
  district / village place (lit_h85, h93 Tokai-mura).
- Address / contact scan of headers.yaml and every derived file (3+-digit tokens, contact sign, mail, URL, street /
  road / avenue / drive / route / square / building / campus / box / P.O. / zip / tel / fax / room / suite / Cedex,
  and the printed street, building and site words of the 26 headers). Hits: years, decision ids, "Intel", and the
  type words "street address(es)", "postal box", "building number", "campus", "Cedex" in notes. No street,
  building, postal code, P.O. box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h117_audit/tools/probe.py` + `run.sh`, string replacements per variant, scratch
  `LIT_BASE`, `RunLog` to `h117_audit/logs/`). BASE: 0 errors, 1 warning (galiev2018 explicit slot); header_rows.csv,
  compare.csv, unmapped_orgs.csv and check_stamp.txt byte-identical to the batch; check_stamp matches headers.yaml
  (sha256 174960a2...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41. md5 of every batch file
  identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h117 | 26 / 26 | 169 (+1 slot 0, +8 unslotted) | 164 | 4 no_header (levy1996 #1, #5; mcmanamon1996 #1, #8) | 0 | 2 notes (F2, F3) | 1 slot / 1 block (galiev2020 #4, F1) |

- Papers ok 22, partial 2 (levy1996, mcmanamon1996), unreadable 2 (kihara1996, adar1994a).
- Rows: primary 166, additional 33, present address 2; basis printed 142, prose 36, single 15, grouped 5,
  per_author 3; grade A 201; locator `p.1 header` 164, `p.1 footnote` 37; org match name 160, alias 14, name without
  parenthetical 6, unmapped 21 (11 strings).
- compare.csv: 165 `recorded`, 4 `no_header`, `order_differs` false on all.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (169 + 1 slot 0) | 170 | 0 | 0 | 0 |
| markers (incl. dropped) | 170 | 0 | 0 | 0 |
| header position / order | 24 papers | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (61 blocks) | 60 | 0 | 0 | 1 (galiev2020 block 3) |
| roles (201 rows) | 201 | 0 | 0 | 0 |
| locators (61 blocks) | 61 | 0 | 0 | 0 |
| notes (26) | 23 | 0 | 2 (adar1994a F2, kihara1996 F3) | 1 (galiev2020, F1: JPL parent statement missing) |

## Findings per paper

- jankowski2021a (3): block 1 NTT Research Inc. + unit Physics and Informatics Labs (printed after the org, one
  segment), Sunnyvale, state only: country ""; block 2 Stanford University, Edward L. Ginzton Laboratory, Stanford,
  "CA" is the state: country "" (probe J1 "US": 2 errors). Jankowski 1, 2. ok.
- xue2021a (17): 17 names and markers match both layers (Ping Xu 3, 1 in printed order); three unit chains copied
  whole; footnote meanings in the note confirmed. ok.
- chembo2013 (2; per_author): each author above his own block. G1 FEMTO-ST Institute + more_orgs CNRS (bracketed
  UMR label, number not copied), Besançon (detached accent, Cedex dropped), FR. G2 University of Maryland + campus
  Baltimore County (D301), Baltimore, US. Units printed after the bracket / campus are not recordable: probes C1
  (Optics Department) and C2 (Department of Computer Science and Electrical Engineering) each 6 errors ("unit and org
  are not one contiguous printed segment"), same as godey2014 (lit_h91). Note accurate. ok.
- levy1996 (6; header slots; partial): render confirms the author line and three statements: M. Levy and R. M.
  Osgood, Jr. with Microelectronics Sciences Laboratories, Columbia University, New York; H. Hegde and F. J. Cadieu
  with Physics Department, Queens College of the City University of New York, Flushing; R. Wolfe and V. J. Fratello
  with Lucent Technologies, Bell Labs Innovations, Murray Hill. Both text layers read "R4. Levy" and "ti." / "Wolfe"
  (initial on its own line) and "Bell Labs Innlwations". Probes L1 / L2 (authors 1 / 5 readable): 2 errors each
  ("not named in the statement subject"), so `unreadable` is required; L3 (unit Bell Labs Innovations): 4 errors,
  so org only is the only verifiable form. Locality New York / Flushing / Murray Hill, US. ok.
- haus1998 (1; header slots): single footnote statement "The author is with" MIT, Department of Electrical
  Engineering and Computer Science, Research Laboratory of Electronics (one printed chain), Cambridge, US. Probe H1
  (prose P1): 2 errors (singular subject not read as naming the author), so `single` + `p.1 footnote` (dong2016
  form) is required. ok.
- kharel2016 (4; header slots): single unmarked block Yale University, Department of Applied Physics, New Haven,
  state only: country "". ok.
- puttnam2022 (6): capitals; single block NICT, unit Photonic Network Lab. (printed before the org), Koganei, JP.
  "BENJAMIN J. PUTTNAM" auto-matched to "Benjamin James Puttnam". ok.
- dutt2015 (6): blocks 1-5 as printed; block 2 unit chain Exploratory Integrated Circuits, Intel Components Research
  before Intel Corp; block 5 Universidade de São Paulo, Instituto de Física, São Paulo, BR. Markers per author
  verified. ok.
- yamada1998 (8; header slots; prose): "The authors are with" NTT Opto-electronics Laboratories, district Naka-gun +
  prefecture, no city: locality "" (probe Y1 locality Naka-gun: 0 errors, so empty is the extractor's correct reading
  of the first-printed-city rule, district in the note per D366). ok.
- karim2000 (7; header slots; prose): P1 statement (authors 1, 4-7) UCSB Department of Electrical and Computer
  Engineering, org + campus Santa Barbara; Black: P2 "was with" UCSB (affiliation of the work) + P3 "She is now with"
  Zaffire, Inc., San Jose (present address); Abraham: P4 "was with" UCSB + P5 "He is now with" Agility
  Communications, Inc., Santa Barbara (present address). Probe KA1 (P3 as affiliation): 2 errors (cue verified);
  KA2 (Black without P2): 4 errors. ok.
- mcmanamon1996 (11 + slot 0; partial): render confirms the page itself prints "... Dayton, OH. P." at the end of the
  funding line and "F. McManamon and E. A. Watson are with Wright Laboratory, Wright Patterson AFB" on the next, so
  the statement subject reads F. McManamon in both layers. Probe MC1 (author 1 readable): "not named in the statement
  subject" in both layers, `unreadable` required. Author 8 printed Huy Q. Nguyen (render confirms), list Hoang-Trung
  Nguyen: different given name, slot 0 + `author_list_differs` (D287 / D369); probe MC2 (no slot): 1 error. P1-P5 in
  printed order: Wright Laboratory, Wright Patterson AFB (locality as printed); Texas Instruments, Attleborough (as
  printed); Raytheon Company, Electronic Systems, Lexington; Kopin Corp., Taunton; SemiTest, Billerica; all US. ok.
- noriki2019 (7): AIST with Electronics and Photonics Research Institute as unit, Tsukuba; PETRA, Tsukuba; JP.
  ok.
- kihara1996 (header slots; unreadable): render gives a clean reading: M. Kihara, M. Matsumoto and S. Tomita with NTT
  Access Network Systems Laboratories, Tokai (prefecture, Japan); T. Haibara with the same laboratories, Tsukuba
  (prefecture, Japan). Both text layers print "N l T", and statement 1 breaks after "Access Network" and resumes after
  statement 2 and the publisher line. Probe K1 (true org, `continued: "Systems Laboratories"`, status ok): 7 errors
  ("is / are with + first field not printed"); K2 (OCR org "N l T ..."): 11 errors (subject names not resolved, P2
  first field). So no block is verifiable in either form; unreadable with nothing recorded is required. The note
  does not carry the render reading that heismann1994 (lit_h104) records: imprecise, F3.
- koch1990 (2; header slots; prose): author line interleaved with title lines in both layers (checker finds the
  names); "The authors are with" AT&T Bell Laboratories, Holmdel, state only: country "". ok.
- bao2016 (6): blocks 1-4 as printed; block 2 Universidad Tecnológica de Pereira, Facultad de Ingenierías, Pereira,
  CO. "Jose A." auto-matched to "José A.". ok.
- harty2014 (8; header slots): block 1 University of Oxford, Department of Physics, Oxford, GB (laboratory site
  name after the org not recorded, note); block 2 University of Paris Diderot + more_orgs Laboratoire Matériaux et
  Phénomènes Quantiques and CNRS (UMR number not copied), Paris, FR. Probe MP1 (laboratory as unit): 0 errors; the
  laboratory is a joint UMR printed as a separate org after the university, so more_orgs follows D285. Guidoni 1, 2.
  ok.
- itoh2020 (13): capitals; blocks Sumitomo Electric Industries, Ltd., Transmission Devices Laboratory, Yokohama;
  Kyoto University, Department of Electronic Science and Engineering, Kyoto; JP. Noda marker 3 = contact line
  (confirmed), `dropped_markers`; probe IT1b (no dropped entry): 2 errors. ok.
- behunin2018 (5; header slots; grouped): three groups each above its block; G1 Northern Arizona University,
  Flagstaff, state only: country "" (probe B1 "US": 2 errors); G2 Yale University, New Haven, US; G3 University of
  California + campus Santa Barbara (printed "at Santa Barbara", D301 form as lit_h59 / h72 / h76), unit
  Department of Computer and Electrical Engineering as printed. ok.
- colucci2022 (12): Ghent University-imec (dash-joined, kept) with unit Photonics Research Group, Gent; imec,
  Heverlee; BE. Markers per author verified across the broken lines. ok.
- sia2020 (10): NTU blocks 1-3 (School of EEE, Nanyang Nanofabrication Centre, Temasek Laboratories), Singapore, SG;
  University of Southampton, Optoelectronics Research Centre, Southampton, GB. W. Wang 5 and H. Wang 6 = contact
  lines (confirmed); probe S1 (no dropped 5): 2 errors. ok.
- adar1994a (header slots; unreadable): render confirms the one statement "The authors are with" AT and T Bell
  Laboratories, Murray Hill, state only, no country; both layers read "ATkT". Probe AD1 (true org): 4 errors; AD2
  (OCR string "ATkT Bell Laboratories", 4 readable authors): 0 errors, i.e. the checker would publish the garbled
  org on 4 rows. Unreadable with nothing recorded is right. On the precedent: lit_h104 heismann1994 left the
  garble unrecorded (nothing recorded); lit_h50 adar1994 kept the "ATkT" block in the YAML but marked the one
  author unreadable, so no row carries it. Neither batch published the garble as a row, but the note's "lit
  precedent for the same garble" names no paper and lacks the render reading the heismann1994 note gives:
  imprecise, F2.
- martinelli1994 (4; header slots; prose): P1 David Sarnoff Research Center, Princeton (postal designation between
  org and city not recorded); P2 Sensors Unlimited, Inc., Princeton (street and building number not recorded); US.
  Leading "the" dropped as in committed prose orgs. ok.
- galiev2020 (5): blocks 1-2 ok (block 2 ends with "and"). Block 3 is printed "Jet Propulsion Laboratory, California
  Institute of Technology, Pasadena" and is recorded as org California Institute of Technology with unit Jet
  Propulsion Laboratory: wrong under D416 / D882 / D941 (JPL as org, parent not copied; lit_h102 F1, lit_h114 F1).
  Effect: Matsko (slot 4, primary) maps to org_caltech instead of org_jet_propulsion_laboratory. F1.
- galiev2018 (8): capitals; marker 5 = equal-contribution line (dropped on Galiev and Pavlov); blocks as printed
  (Samsung R&D Institute Russia with unit SAIT-Russia Laboratory printed after it). A. S. Voloshin explicit slot 6
  (list Andrey Voloshin, distinctive family name, missing middle initial, D369); probe GV1 (no slot): 2 errors.
  ok.
- inoue2019 (4): single block Toyota Central Research and Development Labs., Inc., Nagakute, JP (street and
  prefecture not recorded). ok.
- itoh2022 (14): as itoh2020; Noda marker 3 = contact line (confirmed), `dropped_markers`. ok.

## Fixes

- F1 galiev2020 block 3: JPL as org, parent not copied (D416 / D882 / D941, lit_h102 F1, lit_h114 F1). In
  headers.yaml replace

      - {marker: "3", basis: printed, org: "California Institute of Technology", unit: "Jet Propulsion Laboratory", locality: "Pasadena", country: "US"}

  with

      - {marker: "3", basis: printed, org: "Jet Propulsion Laboratory", locality: "Pasadena", country: "US"}

  and in the galiev2020 note replace

      block 2 ends with the word and before block 3; postal codes and state not recorded

  with

      block 2 ends with the word and before block 3; block 3 prints Jet Propulsion Laboratory with its parent California Institute of Technology (parent not copied, D416); postal codes and state not recorded

  Probe FIX: 0 errors; Matsko (slot 4) moves from org_caltech to org_jet_propulsion_laboratory (match name);
  unmapped_orgs.csv unchanged.
- F2 adar1994a note: name the precedent and give the render reading (heismann1994 form). Replace

      nothing recorded (lit precedent for the same garble)

  with

      nothing recorded (heismann1994 lit_h104 precedent). Printed on the page render (not recorded): the authors are with AT and T Bell Laboratories, Murray Hill (state only, no country)

- F3 kihara1996 note: give the render reading (heismann1994 form). Replace

      so no block can be verified as printed; nothing recorded"

  with

      so no block can be verified as printed; nothing recorded. Printed on the page render (not recorded): NTT Access Network Systems Laboratories, Tokai (authors 1, 2 and 4) and Tsukuba (author 3), prefecture and Japan"

Probe FIX2 (F1 + F2 + F3): 0 errors, 1 warning; only the galiev2020 Matsko row and compare line change.

## Observations (no YAML change)

- O1 The checker accepts an OCR-garbled org as printed (adar1994a probe AD2: "ATkT Bell Laboratories" with 4
  readable authors, 0 errors). Batches avoid it by `unreadable`; an OCR-fold or garble-word check would make this
  mechanical (lit_h50 A2 already listed it). Owner list.
- O2 lit_h50 adar1994 keeps the "ATkT Bell Laboratories" block in its YAML (its one author unreadable, no row). Not a row
  defect; a re-record with the heismann1994 form would make the two batches consistent.
- O3 kihara1996 and adar1994a are clean on the page render but unverifiable in both text layers; with no author list
  they contribute no slots. Candidates for a render-based re-record if the checker ever gains a render layer.
- O4 Unmapped strings for the org round (11): David Sarnoff Research Center, FEMTO-ST Institute, Laboratoire
  Matériaux et Phénomènes Quantiques, Queens College of the City University of New York, Raytheon Company,
  SemiTest, Toyota Central Research and Development Labs., Inc., Universidade de São Paulo, University of Paris
  Diderot, Wright Laboratory, Zaffire, Inc.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 1 warning; derived files byte-identical | batch as written |
| G1 | galiev2020 block 3 JPL as org | 0 errors | F1 form passes; maps to org_jet_propulsion_laboratory |
| FIX | F1 + F2 | 0 errors | only galiev2020 #4 changes |
| FIX2 | F1 + F2 + F3 | 0 errors | same |
| C1 | chembo2013 G1 unit Optics Department | 6 errors | unit after bracket not recordable |
| C2 | chembo2013 G2 unit after campus | 6 errors | same |
| L1 | levy1996 M. Levy readable | 2 errors | unreadable required |
| L2 | levy1996 R. Wolfe readable | 2 errors | unreadable required |
| L3 | levy1996 P3 unit Bell Labs Innovations | 4 errors | org only verifiable |
| MC1 | mcmanamon1996 author 1 readable | 3 errors | unreadable required |
| MC2 | mcmanamon1996 Nguyen without slot 0 | 1 error | slot 0 required |
| K1 | kihara1996 true org, continued, status ok | 7 errors | unreadable required |
| K2 | kihara1996 OCR org N l T | 11 errors | unreadable required |
| AD1 | adar1994a AT&T Bell Laboratories, 4 authors | 4 errors | true org unverifiable |
| AD2 | adar1994a OCR org ATkT, 4 authors | 0 errors | garble would publish (O1) |
| GV1 | galiev2018 Voloshin without slot | 2 errors | explicit slot required |
| IT1b | itoh2020 Noda without dropped 3 | 2 errors | dropped entry required |
| S1 | sia2020 W. Wang without dropped 5 | 2 errors | dropped entry required |
| KA1 | karim2000 P3 as affiliation | 2 errors | present-address cue verified |
| KA2 | karim2000 Black without P2 | 4 errors | was-with statement required |
| H1 | haus1998 as prose P1 | 2 errors | single required |
| Y1 | yamada1998 locality Naka-gun | 0 errors | empty kept (district, D366) |
| B1 | behunin2018 G1 country US | 2 errors | country empty forced |
| J1 | jankowski2021a block 2 country US | 2 errors | country empty forced |
| MP1 | harty2014 laboratory as unit | 0 errors | more_orgs is the D285 choice, kept |

## Verdict

GO after F1-F3. F1 (galiev2020 block 3 Jet Propulsion Laboratory as org, parent not copied, note line) corrects the
org mapping of 1 row; F2 and F3 are note wording. Every extractor call named in the brief holds: levy1996 partial
(render M. Levy / R. Wolfe, OCR "R4." / "ti.", Bell Labs Innovations garbled, org only); mcmanamon1996 partial (page
prints the initial P. at the end of the funding line) with Huy Q. Nguyen slot 0; kihara1996 and adar1994a
unreadable (clean renders, unverifiable text layers, nothing recorded); chembo2013 units after the UMR bracket /
campus not recordable; haus1998 single with footnote locator; galiev2018 Voloshin slot 6; itoh2020 / itoh2022 marker
3 and sia2020 markers 5 / 6 contact lines; karim2000 was-with / now-with blocks. No street, building, postal code,
P.O. box or e-mail text anywhere, notes included.
