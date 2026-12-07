---
title: Fresh-context audit of the lit author-affiliation batch lit_h102 (25 papers)
date: 2026-12-06
mode: read-only on the batch (wrote only this record and scratchpad show dumps / page renders / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on a scratch copy of lit_headers with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h102/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D380, D412, D416, D426, D442, D882); D285, D286f, D287, D288, D301, D302 from DevLog-008; format from the lit_h96 / lit_h97 audits
verdict: GO with one field fix F1 (ma2017a JPL block); 167 slots audited, 156 recorded + 11 no_header (tanzilli2005 7, ochiai1995 3, kemal2019 1; all correct handling under the current checker); 0 wrong slots; 1 block with a non-standard org / unit split (2 rows); 0 missed rows; 0 privacy findings
---

# Lit header batch audit: lit_h102 (2026-12-06)

## Scope

Batch lit_h102: 25 papers. Numbered blocks for 12 (delhaye2012, magden2017, hickstein2017, yamaguchi2018, ma2017a,
mishra2022, kovach2020, huang2015a, kemal2019, rieker2014; debregeas2014 mixed; tanzilli2005 unreadable); IEEE prose
footnote statements for 4 (pasquariello2002, durhuus1996, derickson1992, ochiai1995); single unmarked blocks for 8
(bruske2017, nagy2019, kurczveil2018, huang2006b, coddington2008, liang2011a, kruckel2017, javerzacgaly2016); one
grouped layout (liu2004b); one unmarked layout block next to an asterisk-marked block (debregeas2014). 167 slots in
compare.csv, 9 papers `slots_from_header` (exactly the papers.csv rows with `n_authors_meta` 0), 184 rows.
Restricted corpus: this record names only authors, orgs, units, cities and countries; no paper text is quoted, and no
contact, street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h102 --corpus lit --codes <id> --pdf`
  (all 25), plus `--pages 2-12` for delhaye2012 (what the asterisk and dagger point to); page 1 rendered with
  `pdftoppm` for tanzilli2005, ochiai1995 (author line and footnote), durhuus1996 and 11 others; output in the session
  scratchpad `h102_audit/` only.
- Per slot: printed name vs the `show` author list (or the header order for the 9 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, skip_between, city,
  country); role; locator; notes; prose statements (subjects, coverage of every statement that names an author).
- Committed batches grepped for each form question: University of Colorado + campus Boulder (36 earlier blocks, one
  without campus); University of California + campus San Diego / Los Angeles / Santa Barbara (La Jolla 17, Los
  Angeles 6, Santa Barbara 178 earlier blocks; Riverside has no earlier block); Centre de Nanosciences et de
  Nanotechnologies with CNRS / Univ. Paris-Sud / Universite Paris-Saclay in `more_orgs` (19 earlier blocks, same
  split); NTT Research, Inc. + unit Physics & Informatics Laboratories (5 earlier); University at Albany + unit College
  of Nanoscale Science and Engineering (9 earlier); Lockheed Martin Corporation + unit Missiles and Fire Control (1
  earlier); Alcatel-Lucent Bell Labs as one org (1 earlier, maps by name); `skip_between` building names (lit_h03,
  h08, h18, h31 "The Technological Institute", h57); units copied with a leading article (6 earlier, lit_h67 notes the
  rule); Jet Propulsion Laboratory printed before Caltech: every earlier block (11 blocks, 25 rows, all
  `org_jet_propulsion_laboratory`) records org Jet Propulsion Laboratory with the parent not copied (D416, D882
  nehra2022): ma2017a is the only block with Caltech as org (F1).
- All 184 rows of `header_rows.csv` read by paper: roles primary 165, additional 19, present address 0 (kemal2019
  block 3 has no readable author); basis printed 120, single 37, prose 14, layout 8, grouped 5; grade A 176, B 8
  (debregeas2014 Murray Hill layout block); locators `p.1 header` 170, `p.1 footnote` 14; org match name 147, alias
  16, ror / no_parenthetical 8, no_article 1 (ochiai1995), unmapped 9 (3 strings). `compare.csv`: 156 `recorded`, 11
  `no_header`.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, tel, street,
  road, rd, avenue, ave, blvd, drive, dr, rue, suite, room, hall, box, P.O., cedex, parc, campus, site, building, every
  street / district / site token printed in this batch's blocks searched by its printed spelling and not repeated here,
  every 3+-digit token). Hits: type words in notes ("street addresses", "room code", "site name", "campus address",
  "building name"), the field name `campus`, "Broadband" (durhuus1996 unit), org ids containing "paris_saclay", years,
  D-numbers, the sha256 in `check_stamp.txt`. The building name in pasquariello2002 `skip_between` is in
  `headers.yaml` only (D380; not in any derived file). No street, building number, postal code, P.O. box or e-mail
  text anywhere, notes included.
- Probes on scratch copies (`h102_audit/probes/probe.py` + one edit file per variant, scratch `LIT_BASE` = copy of
  `lit_headers`, `RunLog` redirected to `h102_audit/logs/`). BASE_W: 0 errors, 3 warnings (the three explicit slots),
  derived files byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml` (sha256 f235e479...).
  Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41, unchanged during the audit. md5 of every repo batch
  file identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h102 | 25 / 25 | 167 | 154 | 11 (tanzilli2005 7, ochiai1995 #1 #2 #4, kemal2019 #7) | 0 | 0 | 2 slots (ma2017a #4, #5: org / unit split, F1) |

- Papers ok 22, partial 2 (ochiai1995, kemal2019), unreadable 1 (tanzilli2005). `slots_from_header` 9;
  `author_list_differs` 1 (kruckel2017, Torres-Company slot 0, no row by design: extra-authors list); explicit slots
  3 (pasquariello2002 #1, magden2017 #3, huang2006b #6; each required: PA1 / MG1 / HU1); dropped-marker entries 1
  (rieker2014 #13 marker 4, contact footnote); prose papers 4; unreadable authors 4 (ochiai1995 #1 #2 #4, kemal2019
  #7); 3 unmapped org strings (9 rows).
- Per paper (slots / rows): pasquariello2002 2 / 2; delhaye2012 3 / 3; magden2017 12 / 15; tanzilli2005 7 / 0;
  durhuus1996 5 / 5; hickstein2017 16 / 20; yamaguchi2018 3 / 5; bruske2017 4 / 4; ma2017a 6 / 6; nagy2019 2 / 2;
  liu2004b 5 / 5; mishra2022 11 / 14; kovach2020 8 / 10; huang2015a 9 / 12; ochiai1995 4 / 1; kurczveil2018 6 / 6;
  derickson1992 6 / 6; kemal2019 11 / 20; huang2006b 7 / 7; coddington2008 3 / 3; debregeas2014 9 / 9; liang2011a
  5 / 5; kruckel2017 4 / 4 (+ slot 0); rieker2014 13 / 14; javerzacgaly2016 6 / 6.
- Privacy findings: 0. Notes: 25 correct (ma2017a gets one clause with F1).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (167 + 1 slot 0) | 168 | 0 | 0 | 0 |
| markers (156 readable authors) | 156 | 11 unreadable / no rows | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (184 rows) | 182 | 0 | 0 | 2 (F1) |
| roles (primary / additional / present address) | 184 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (25) | 25 | 0 | 0 | 0 |

## Per-paper findings

- pasquariello2002 (2; prose): "The authors are with" Uppsala University, unit "the Department of Materials Science"
  (leading article copied as printed, D288; lit_h67 / h69 / h78 precedent; PA3 without the article also passes,
  review-only), building name between department and university in `skip_between` (D380, lit_h31 Technological
  Institute form; PA2 without it 2 errors: unit and org not contiguous), Uppsala, SE (postal code not recorded).
  Explicit slot 1 required (PA1 2 errors) and allowed (D369: list D. M. Pasquariello, printed Donato, only the middle
  initial missing, distinctive family name). Uppsala University unmapped (org round). ok.
- delhaye2012 (3; printed, slots from header): one block printed with marker 1 (D285): National Institute of Standards
  and Technology (NIST), Boulder, US. Asterisk and dagger point to two contact lines after the acknowledgements on
  page 7 (masked): symbols, no entry needed. ok.
- magden2017 (12; printed): MIT / Research Laboratory of Electronics, Cambridge, US; Harvard University / John A.
  Paulson School of Engineering and Applied Science, Cambridge, US; McMaster University / Department of Engineering
  Physics, Hamilton, CA (province not recorded); Lockheed Martin with unit "Missiles and Fire Control, Santa Barbara
  Focalplane", Goleta, US: Santa Barbara Focalplane is the name of the operating unit, not an address span, so the
  unit chain is correct (same form as the earlier Lockheed Martin Corporation + Missiles and Fire Control block; the
  note's "site name" wording is harmless); University at Albany / College of Nanoscale Science and Engineering, Albany,
  US (9 earlier blocks). PURNAWIRMAN printed as a single name: explicit slot 3 required (MG1 2 errors: a mononym
  matches no slot) and correct (list Purnawirman). G.S. Petrich / L. A. Kolodziejski / Michael Robert Watts
  auto-matched. ok.
- tanzilli2005 (7; unreadable): confirmed in both layers: the header font loses every letter c and splits words
  ("T anzilli", "P . Baldi", "Ni olas"; block 1 unit "Gr oup of Applie d Physi s"; block 2 university, city and
  country garbled). TZ1 (partial: block 1 University of Geneva / Group of Applied Physics, Tittel, Halder, Zbinden
  readable) fails (block 1 first field not found in either layer), so no partial form passes; barwicz2017 / zhao2016
  precedent applies. The page render matches the note's values (block 1 for authors 1-3, 6, 7; block 2 for authors 4,
  5); the note carries only names, orgs, units, cities and countries. ok as unreadable.
- durhuus1996 (5; prose, slots from header): "The authors are with" Technical University of Denmark, unit "the Center
  for Broadband Telecommunications, Electromagnetics Institute" (hyphenated across a line), Lyngby, DK; postal code
  not recorded. Names as the page render prints them (Joergensen, Soeren). ok.
- hickstein2017 (16; printed): NIST / Time and Frequency Division, Boulder; Yale University / Department of Electrical
  Engineering, New Haven; University of Colorado + campus Boulder / Department of Physics, Boulder (D301, the
  committed majority form; HI2 without campus passes, review-only); NIST / Applied Physics Division, Boulder; NIST /
  Center for Nanoscale Science and Technology, Gaithersburg; all US ("U.S.A."). Markers verified (HI1 Lind without 3:
  2 errors). ok.
- yamaguchi2018 (3; printed): Tokyo Institute of Technology with Department of Electrical and Electronic Engineering
  (block 1) and Laboratory for Future Interdisciplinary Research of Science and Technology (block 2), Tokyo, JP;
  neighborhood, ward and postal codes not recorded. ok.
- bruske2017 (4; single): Helmut Schmidt University / Faculty of Electrical Engineering, Hamburg, DE. ok.
- ma2017a (6; printed): block 1 University of California + campus San Diego / Department of Electrical and Computer
  Engineering, La Jolla, US (16 earlier blocks with this form); block 2 Photon Spot Inc., Monrovia, US; block 3 prints
  Jet Propulsion Laboratory then California Institute of Technology, recorded as org Caltech + unit JPL. Every earlier
  JPL block records org Jet Propulsion Laboratory with the parent not copied (D416; D882 nehra2022 fix; 25 rows map to
  `org_jet_propulsion_laboratory`), so rows #4 Beyer and #5 Shaw map to `org_caltech` instead: F1 (MA1 / FIX_W2: 0
  errors). Otherwise ok.
- nagy2019 (2; single): The Ohio State University with unit "Electroscience Laboratory, Department of Electrical and
  Computer Engineering", Columbus, US. ok.
- liu2004b (5; grouped, slots from header): group 1 (Liu, Rong, Paniccia) above Intel Corporation, Santa Clara, state
  only printed, country "" (LI1 country US: 2 errors); group 2 (Cohen, Hak) above Intel Corporation, Jerusalem, IL
  (site name before the city not recorded). Position verified (LI2 Paniccia on G2: 4 errors). The room code in block 1
  is not recorded. ok.
- mishra2022 (11; printed): Stanford University / E. L. Ginzton Laboratory, Stanford, US; NTT Research, Inc. /
  Physics & Informatics Laboratories, Sunnyvale, US (5 earlier blocks, same form). Asterisk and dagger = two contact
  lines on page 1. Safavi-Naeini list form with U+2010 auto-matched. ok.
- kovach2020 (8; printed): three University of Southern California blocks (Mork Family Department of Chemical
  Engineering and Materials Science; Ming Hsieh Department of Electrical and Computer Engineering; Department of
  Chemistry), Los Angeles, US; block 4 "University of California Riverside" without a comma: org University of
  California + campus Riverside, locality Riverside (D301; first Riverside block, unmapped until the registry has the
  campus). Asterisk = equal contribution (symbol); dagger and double dagger = contact lines. KO1 (Armani without 3)
  passes with 0 errors: last author's later markers are not compared (known D442 / D557 gap, O3); the entry is right,
  3 is printed in both layers. ok.
- huang2015a (9; printed): Columbia University with the four-part unit chain as printed, New York, country ""; UCLA as
  University of California + campus Los Angeles / Mesoscopic Optics and Quantum Electronics, Los Angeles, country "";
  OEwaves Inc, Pasadena, country ""; Institute of Microelectronics, Singapore, SG (city and country both "Singapore").
  No country printed in blocks 1-3 (state and postal code only): "" correct. Author 6 "M. Yu" (IME) auto-matched to
  list "Mengjie Yu": O2. ok.
- ochiai1995 (4; prose, partial, slots from header): page render confirms the note: statement 1 (Ochiai, Temkin,
  Colorado State University) has the verb and the second subject lost and its place line displaced in both OCR layers;
  statement 3 (Logan) garbles the org (render: AT&T Bell Laboratories, Murray Hill); statement 2 (Forouhar) recorded
  as "the Jet Propulsion Laboratory" (article as printed, matches `org_jet_propulsion_laboratory` by no_article),
  locality "" (city OCR-garbled), country "" (OC1 country US: 2 errors, the "USA." line is extracted after the
  Colorado line; the render prints USA in the statement: re-record candidate, O1). OC2 (Logan on P1) 3 errors.
  Forouhar recorded with the rendered spelling (author line OCR "Fomuhar", D282 / D686). ok as partial.
- kurczveil2018 (6; single): Hewlett Packard Labs, Palo Alto, country "" (state only). List "Marco Fiorentino B"
  (D412 artefact) and Géza / Raymond G. forms auto-matched. ok.
- derickson1992 (6; prose, slots from header): University of California + campus Santa Barbara, unit "the Department
  of Electrical and Computer Engineering" (hyphenated across a line), Santa Barbara, country "" (state only).
  Membership designations ignored. ok.
- kemal2019 (11; printed, partial): KIT (Karlsruhe Institute of Technology (KIT)) with IPQ (block 1) and IMT (block 4),
  DE, no city; block 2 Centre de Nanosciences et de Nanotechnologies with more_orgs CNRS, Univ. Paris-Sud, Université
  Paris-Saclay, FR, no city (the "(CNRS)" printed after the centre name is the parent, not its acronym; same split as
  19 earlier C2N blocks; the C2N acronym before the last university not copied); block 3 Now with Almae Technologies,
  Marcoussis, FR, `present_address` (KE2 as affiliation: 2 errors). Lelarge carries only marker 3: KE1 (readable) 1
  error (no regular affiliation), so unreadable is the only passing form (D426 G4; earlier present-address-only cases
  handled the same). Koos's space before the markers is in the text layer only. ok as partial.
- huang2006b (7; single): Luxtera, Carlsbad, country "" (state only). Narasimha / list A. Narashimha: explicit slot 6
  required (HU1 2 errors) and allowed (D287 misspelling, same initial, distinctive family name). Guo-Liang Li /
  Guoliang Li auto-matched. ok.
- coddington2008 (3; single, slots from header): the block prints only "National Institute for Standards and
  Technology" (misprint "for" kept as printed; CO1 with "of" fails, 2 errors); locality and country "" correct. ok.
- debregeas2014 (9; layout + printed, slots from header): unmarked Alcatel-Lucent Bell Labs, Murray Hill, US for the
  eight unmarked authors (layout, grade B, D286f); asterisk-marked Alcatel-Lucent Bell Labs, Holmdel, US for C. Xie only
  (printed). DE1 (Xie without the asterisk) 3 errors, so the asterisk is the block marker, not a contact symbol.
  "R.Keller", "C.Bolle", "C.Xie", "M.P.  Earnshaw" written with normal spacing (checker folds). ok.
- liang2011a (5; single): Kyoto University / Department of Electronic Science and Engineering, Kyoto, JP; campus site
  name, ward and postal code not recorded. Asterisk and dagger = two contact lines. Yong Liang / list Yong Fang Liang
  auto-matched (dropped middle name). ok.
- kruckel2017 (4 + 1; single): Chalmers University of Technology with unit "Photonics Laboratory, Department of
  Microtechnology and Nanoscience", Gothenburg, SE. Torres-Company printed, absent from the 4-name list: slot 0 +
  `author_list_differs` required (KR1 1 error), no row by design (extra-authors list, D243); D412 list candidate. ok.
- rieker2014 (13; printed, slots from header): NIST, Boulder; University of Colorado-Boulder as org + campus Boulder,
  Boulder (D301; lit_h67 / h80 record "University of Colorado at Boulder" the same way; RI2 without campus passes,
  review-only); NOAA, Boulder; all US. Marker 4 on Newbury points to a contact line: `dropped_markers` required (RI1 2
  errors; the last-author check works here because 4 has no block). NOAA unmapped (org round). ok.
- javerzacgaly2016 (6; single, slots from header): École Polytechnique Fédérale de Lausanne (EPFL), Lausanne, CH
  (detached accents in both layers). Asterisk and dagger = corresponding authors. ok.

## Fixes

One field fix with a note clause. Each replaced string occurs once in `headers.yaml`; validated on a scratch copy
(FIX_W2: 0 errors, 3 warnings; `header_rows.csv` and `compare.csv` change only in ma2017a rows #4 / #5, org
`org_caltech` -> `org_jet_propulsion_laboratory`; `unmapped_orgs.csv` unchanged; rows stay 184).

- F1 ma2017a block 3 (line 118): Jet Propulsion Laboratory as org, parent not copied (D416, D882; 11 earlier blocks).
  Replace
  `{marker: "3", basis: printed, org: "California Institute of Technology", unit: "Jet Propulsion Laboratory", locality: "Pasadena", country: "US"}`
  with
  `{marker: "3", basis: printed, org: "Jet Propulsion Laboratory", locality: "Pasadena", country: "US"}`
  and in the ma2017a note (line 114) replace
  `block 1 prints University of California, San Diego before the department (campus, D301);`
  with
  `block 1 prints University of California, San Diego before the department (campus, D301); block 3 prints the Jet Propulsion Laboratory before California Institute of Technology (parent not copied, D416 / D882);`

## Observations (no YAML change)

- O1 Re-record candidate after a checker change for displaced OCR lines: ochiai1995 P1 country US (the render prints
  USA in Forouhar's statement; the text layers extract it after the Colorado line, OC1 fails). Authors 1, 2, 4 stay
  without rows (garbled verb / org in both layers); render values are in the note.
- O2 D412 / D426 review: huang2015a #6 header "M. Yu" (Institute of Microelectronics, Singapore, with D.-L. Kwong)
  auto-matched to list "Mengjie Yu". In the committed corpus the IME co-author is Mingbin Yu (zhang2010, fang2008
  "M. B. Yu", jia2014, song2013 rows map to `org_astar_ime`), while every Mengjie Yu row maps to Columbia / Cornell /
  Harvard / Berkeley / USC. The header prints only initials, so the row is correct as recorded, but the list given
  name is probably a metadata artefact; the people build would attach this IME row to Mengjie Yu. Not decidable from
  the header alone.
- O3 Known checker gaps reconfirmed, review-only: last author's later markers not compared when the block is used by
  another author (KO1, kovach2020 Armani without 3 passes); campus omission passes (HI2, RI2); leading article in a unit
  is optional (PA3).
- O4 D412 list: kruckel2017 #5 Torres-Company missing from the list; kurczveil2018 "Marco Fiorentino B" (already in
  the note).

## Lists for the coordinator

- Re-record list: ochiai1995 P1 country US (O1).
- D412 / D426 review list: huang2015a #6 M. Yu vs list Mengjie Yu (O2); kruckel2017 #5 (O4).
- Org round (3 unmapped strings, 9 rows): National Oceanic and Atmospheric Administration, US (4); University of
  California, Riverside + Department of Electrical and Computer Engineering, US (3; campus not in the registry);
  Uppsala University + the Department of Materials Science, SE (2).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE_W | none | 0 errors, 3 warnings; derived files byte-identical | batch as written |
| MG1 / HU1 / PA1 | magden2017 / huang2006b / pasquariello2002 without the explicit slot | 2 / 2 / 2 errors | explicit slots required |
| KR1 | kruckel2017 Torres-Company without slot 0 | 1 error | slot 0 required |
| PA2 / PA3 | pasquariello2002 without skip_between / unit without "the" | 2 / 0 errors | skip verified; article optional |
| MA1 | ma2017a block 3 org Jet Propulsion Laboratory, no unit | 0 errors | F1 safe |
| OC1 / OC2 | ochiai1995 P1 country US / Logan on P1 | 2 / 3 errors | country not verifiable (O1); Logan unreadable required |
| TZ1 | tanzilli2005 partial with a University of Geneva block | errors (block 1 not found in either layer) | unreadable required |
| RI1 / RI2 | rieker2014 Newbury without dropped 4 / block 2 without campus | 2 / 0 errors | contact marker required; campus review-only |
| DE1 | debregeas2014 C. Xie without the asterisk | 3 errors | asterisk block verified |
| LI1 / LI2 | liu2004b G1 country US / Paniccia in group 2 | 2 / 4 errors | empty country and grouping verified |
| KE1 / KE2 | kemal2019 Lelarge readable / block 3 as affiliation | 1 / 2 errors | G4 unreadable required; present address verified |
| HI1 / HI2 | hickstein2017 Lind without 3 / block 3 without campus | 2 / 0 errors | markers verified; campus review-only |
| KO1 | kovach2020 Armani without 3 | 0 errors | last-author gap (O3) |
| HC1 | huang2015a block 4 country "" | 0 errors | empty country always accepted; SG is printed, kept |
| DU1 | durhuus1996 "Jorgensen" for "Joergensen" | 0 errors | checker folds oe; render spelling kept |
| CO1 | coddington2008 "of" for the printed "for" | 2 errors | misprint as printed verified |
| FIX_W2 | F1 field + note applied (write run on the scratch copy) | 0 errors, 3 warnings; 2 rows change org id | fix safe |

## Verdict

GO after F1 (ma2017a block 3 org Jet Propulsion Laboratory, parent not copied; rows #4 / #5 move from `org_caltech`
to `org_jet_propulsion_laboratory`). All other calls confirmed: tanzilli2005 unreadable, ochiai1995 and kemal2019
partial, pasquariello2002 skip_between, the three explicit slots, kruckel2017 slot 0, debregeas2014 mixed layout,
liu2004b grouped, campus calls, empty countries, rieker2014 dropped contact marker, magden2017 Lockheed Martin unit
chain, coddington2008 org-only. ochiai1995 P1 country to the re-record list; huang2015a #6 to the D412 / D426 review.
