---
title: Fresh-context audit of the lit author-affiliation batch lit_h77 (23 papers)
date: 2026-11-29
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h77/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts; DevLog-011 D352, D366, D368, D369, D412, D426, D461, D659 and earlier lit rulings; D249, D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h76 audit
verdict: GO with F1 (note wording only, no row change); 153 slots audited, 152 recorded + 1 no_header (mohanty2020 #4 not printed); 0 wrong rows; 0 imprecise rows; 1 imprecise note (fang2017)
---

# Lit header batch audit: lit_h77 (2026-11-29)

## Scope

Batch lit_h77: 23 papers (Optics Express style numbered or single blocks for 13, Optica / OSA capitals bylines for 3
(jin2018, coddington2016, kondratiev2017), arXiv preprints for 7 (fang2017, zhang2018a, lu2020a, bruzewicz2019,
shu2022, gyger2020, qiang2018)); 153 slots (compare.csv), 7 papers `slots_from_header`; 182 rows. Restricted corpus:
this record names only authors, orgs, units, cities and countries; no paper text is quoted and no contact, street,
building, postal or box text is copied (such spans are named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h77 --corpus lit --codes <id> --pdf`
  (all 23); output kept in the session scratchpad `h77_audit/show/` only. `show` wrote nothing under `logs/` (file
  count 16238 before and after the dumps; later additions are `merge_component_staging`, `patch_component_staging`,
  `lit_merge_*`, `supply_merge_*` and `build_supply_staging` logs of other streams). Footnote targets checked in
  `text.md` with contact tokens masked: wang2014d (the line with marker 2 is a contact line), coddington2016 (marker 2
  line is a contact line), zhang2018a / gyger2020 / shu2022 / mohanty2020 (equal-contribution footnotes; dagger /
  double-dagger lines are contact lines), bruzewicz2019 (all four symbols point to contact lines), qiang2018 (asterisk
  and dagger are contact lines). mohanty2020: "Roberts" occurs nowhere in `text.md`.
- Per slot: printed name vs the `show` author list (or the header order for the 7 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes. Committed lit batches grepped for each form question (Kowloon / Hong Kong localities, Washington
  for Howard University, UCSB campus forms with and without comma, the "campus between org and department" unit
  gap, marked single block with unmarked authors, Hoyt and Voloshin name forms).
- All 182 rows of `header_rows.csv` read by paper: roles primary 152, additional 30, present address 0; basis printed
  149, single 21, grouped 12; grade A 182; locators all `p.1 header`. `compare.csv`: 152 `recorded`, 1 `no_header`;
  `order_differs` false on all 153 rows.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, 3+-digit numbers, street, road,
  avenue, drive, boulevard, lane, suite, building, bau, room, hall, box, P.O., cedex, mail, phone, fax, postal, park,
  and every street, building and postal token printed in this batch's blocks, searched by its printed spelling and
  not repeated here). Hits: the file comment ("DevLog-011", "2026"); paper ids and decision ids; type words in notes
  ("street address(es)", "postal code(s)", "state(s)", "province(s)"); "Park" inside the city Research Triangle Park.
  No contact, URL, postal code, street, building, box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h77_audit/probes/probe.py` + `variants.py`, scratch `LIT_BASE`, `RunLog` redirected to
  the scratchpad; 48 runs: 45 variants, the base dry run, the base write run and the F1 write run; a 46th variant,
  AC1, was not run because its edit string was not unique). Run of the batch as written: 0 errors, 2 warnings (explicit slots chauhan2021 #10, kondratiev2017 #4);
  scratch write-run derived files byte-identical to the stamped `header_rows.csv`, `compare.csv`,
  `unmapped_orgs.csv`, `check_stamp.txt`. md5 of every repo batch file identical before and after the audit;
  `check_stamp.txt` matches `headers.yaml` (sha256 10ee2bcd...).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | imprecise | wrong |
|---|---|---|---|---|---|---|
| lit_h77 | 23 / 23 | 153 | 152 | 1 | 0 | 0 |

- Papers ok 23, partial 0, unreadable 0; `slots_from_header` 7 (fang2017, tien2011a, pintus2013, acoleyen2010,
  boyraz2004, dulkeith2006, gorin2008: exactly the papers.csv rows with `n_authors_meta` 0, each prints the D352 line
  in `show`); `author_list_differs` 1 (mohanty2020); explicit slots 2 (chauhan2021 #10, kondratiev2017 #4); order
  warnings 0; present addresses 0; dropped markers 2 (wang2014d #1, coddington2016 #2, contact footnotes); grouped
  papers 2 (turner2006, roelkens2006a); unreadable authors 0; 19 unmapped org strings (28 rows).
- Gap slot (1): mohanty2020 #4 (Samantha P. Roberts, not printed in the header or anywhere in the text).
- Per paper (slots / rows): fang2017 7 / 13; wang2014d 8 / 8; tien2011a 5 / 6; pintus2013 3 / 3; zhang2018a 7 / 11;
  turner2006 7 / 7; lu2020a 5 / 5; bruzewicz2019 4 / 4; chauhan2021 11 / 12; shu2022 15 / 18; acoleyen2010 3 / 3;
  jin2018 4 / 4; coddington2016 3 / 3; fang2008a 5 / 5; roelkens2006a 5 / 5; gyger2020 9 / 9; kondratiev2017 7 / 10;
  groote2016 8 / 13; boyraz2004 2 / 2; mohanty2020 11 / 13; dulkeith2006 5 / 5; gorin2008 5 / 5; qiang2018 14 / 18.
- Privacy findings: 0. Notes: 22 correct, 1 imprecise (fang2017, F1).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (153) | 152 | 1 (mohanty2020 #4) | 0 | 0 |
| markers (printed / single / grouped, 152 printed authors) | 152 | 0 | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (182 rows) | 182 | 0 | 0 | 0 |
| roles (primary / additional) | 182 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (23) | 22 | 0 | 1 (F1) | 0 |

## Per-paper findings

- fang2017 (7; printed, arXiv, slots from header): Caltech KNI, Pasadena; block 2 the IQIM + Watson Laboratory chain
  printed before Caltech (unit, FA4 shortened unit 2 errors), Pasadena; McGill Physics, Montréal (street between org
  and city not recorded), CA; Princeton EE, Princeton; Caltech Physics, Pasadena; US; Max Planck Institute for the
  Science of Light, Erlangen (street and building not recorded), DE; block 7 Universität Erlangen-Nürnberg with the
  institute + department chain, Erlangen, no country printed: country "" (FA2 DE: 2 errors). FA1 (no
  slots_from_header) 1 error; FA3 (Marquardt without 7) 3 errors. The note says the author names are printed with
  detached accents: no author name on the line carries an accent; the detached accents are in Montréal and in the
  block 7 org (and in a street name not recorded): F1. Rows ok.
- wang2014d (8; printed): Harvard SEAS, Cambridge, US (street, state, postal code not recorded). Cheng Wang 1,2:
  the marker 2 line is a contact line (checked with the contact masked), `dropped_markers` contact footnote (WA1
  without: 2 errors). Peter Stark vs list Peter R. H. Stark matched by name (WA2 slot 0: 2 errors, D302). I-Chun
  Huang split after the hyphen at a line end. ok.
- tien2011a (5; printed, slots from header): UCSB ECE (org + campus, D301), Santa Barbara, US; Tokyo Institute of
  Technology EEE, Tokyo, JP; Scuola Superiore Sant'Anna, Pisa, IT (postal code not recorded). TI1 (no flag) 1 error;
  TI2 (Pintus 3,1) 2 errors. ok.
- pintus2013 (3; printed, slots from header): Sant'Anna, Pisa (street and postal code not recorded), IT; UCSB ECE
  (org + campus), Santa Barbara, US. PI1 (authors 1 / 2 swapped) 2 errors: header order verified. ok.
- zhang2018a (7; printed, arXiv): Harvard SEAS (John A. Paulson), Cambridge; City University of Hong Kong EE,
  locality Kowloon, country HK (Hong Kong printed as the place before China, D249; Kowloon locality is the committed
  form for this org in lit_h05 / h06 / h12 / h16 / h24 / h31 / h43; ZH1 CN 0 errors, folded through the printed
  China, HK is the D249 value); Tsinghua Physics, Beijing, CN; Howard University EECS, locality Washington (printed
  "Washington DC"; lit_h14 / h24 / h34 form for the same block), US; UESTC, Chengdu, CN; Stanford Ginzton Laboratory
  and EE (unit), Palo Alto as printed, US. Asterisks = equal contribution, dagger line = contact (checked). Marko
  Loncar vs list Lončar folded. ZH2 (Hu without 3) 3 errors. ok.
- turner2006 (7; grouped, D368): authors 1-4 printed above Cornell ECE, authors 5-7 above Cornell Applied and
  Engineering Physics; both Ithaca, a state but no country: country "" (TU2 US: 2 errors). TU1 (Lipson to G2) 4
  errors, TU3 (Foster to G1) 2 errors: grouping verified by position. The contact line after block 1 is not a block.
  Michal Lipson vs Michal F. Lipson matched by name. ok.
- lu2020a (5; printed, arXiv): Yale EE, New Haven, US; USTC Optics, Hefei, CN ("P. R. China"). Asterisk =
  corresponding. LU1 (Zou on 1) 2 errors. ok.
- bruzewicz2019 (4; single, arXiv): MIT Lincoln Laboratory (unit printed before the org), Lexington; state and
  postal code, no country: country "" (BR1 US: 2 errors). The four symbols after the names point to contact lines
  (checked, contacts masked). Colin D. / Jeremy M. vs list forms without middle initials matched by name. ok.
- chauhan2021 (11; printed): blocks 1 and 5 print "University of California Santa Barbara" without a comma -> org +
  campus Santa Barbara (lit_h76 belt2017 form), ECE / "Department Physics" (as printed; CH3 "Department of Physics":
  2 errors), Santa Barbara; Northern Arizona University with two units, Flagstaff; Yale Applied Physics, New Haven;
  Honeywell International, Plymouth; US. C. Fertig vs Chad Fertig matched by name. C. W. Hoyt vs Chad Hoyt: the
  middle initial W is unexplained by the list form; Hoyt is not a common family name, the only difference is the
  missing middle initial: explicit slot 10 (D369 / D287; CH1 without: 2 errors, 0 matching slots; CH2 slot 0 + flag
  passes too, so the call is review-only). Precedent: lit_h50 records "C. W. HOYT" with an explicit slot (same
  Honeywell author). Accepted. ok.
- shu2022 (15; printed, arXiv): Peking University with the state key laboratory + department + school chain,
  Beijing; UCSB ECE (org + campus), Santa Barbara, US; Peng Cheng Laboratory, Shenzhen; PKU Frontiers Science Center,
  Beijing; CN. Daggers = equal contribution, asterisks = corresponding. Andrew Netherton / John E. Bowers vs list
  forms matched by name. SH1 (Xingjun Wang without 4) 3 errors. ok.
- acoleyen2010 (3; printed, slots from header): block 1 "Department of Information Technology (INTEC) - Photonics
  Research Group" + "Ghent University - imec" (dash-joined, D426), block 2 the same department with the
  Electromagnetics Group + Ghent University; Ghent, BE (street and postal code not recorded). AC2 (no flag) 1 error.
  ok.
- jin2018 (4; printed, capitals): UCSB ECE Department (org + campus), Santa Barbara; U.S. Army Research Laboratory,
  Adelphi; Morton Photonics, West Friendship; US. Paul A. / John E. vs list full middle names matched by name. ok.
- coddington2016 (3; printed, capitals): NIST, Boulder, US (street, state, postal code not recorded). Newbury 1,2:
  the marker 2 line is a contact line, `dropped_markers` contact footnote (CO1 without: 2 errors). List forms with
  middle initials matched by name. ok.
- fang2008a (5; single): the author line carries no marker, the single block is printed with a 1: `single` with
  `markers: []` (lit_h30 form; FG1 printed "1" on the authors: 8 errors). The block prints the campus Santa Barbara
  between University of California and the ECE department: campus form without unit (lit_h12 and lit_h73 form; FG2
  unit added to the campus form: 4 errors, contiguity; FG3 whole org "University of California, Santa Barbara" + unit
  passes, 0 errors, but drops the D301 campus split that the committed comma form uses), Santa Barbara, US. "John. E.
  Bowers" copied as printed (FG4 without the period: 0 errors, neutral). ok.
- roelkens2006a (5; grouped, D368): authors 1-3 above Ghent University with the group + department chain printed
  before it, Ghent, BE; authors 4-5 above Technical University Eindhoven with "OED group" printed after it (unit),
  Eindhoven (street and postal code not recorded), NL ("The Netherlands"). RL1 (Baets to G2) 4 errors. RL2 (block 2
  country "") 0 errors: the known O2 gap of lit_h73 (a printed country recorded empty passes); the batch value NL is
  correct. Initial forms vs list full names matched by name. ok.
- gyger2020 (9; printed, arXiv): EPFL ("Swiss Federal Institute of Technology Lausanne (EPFL)" as printed) Group for
  Fibre Optics and Laboratory of Photonics and Quantum Measurements, Lausanne, CH; Purdue OxideMEMS Lab, West
  Lafayette, US. Asterisks = equal contribution; dagger and double dagger lines are contact lines (checked). Rui Ning
  Wang split across lines. List slot 9 "Luc Thévenaz A" is a D412 list artefact (matched by name). GY1 (Wang on 1) 2
  errors. ok.
- kondratiev2017 (7; printed, capitals): Russian Quantum Center, Skolkovo; Lomonosov MSU Faculty of Physics, Moscow;
  MIPT, Dolgoprudny; Samsung R&D Institute Russia with the SAIT-Russia Laboratory printed after it (unit), Moscow;
  RU (postal codes not recorded). A. S. VOLOSHIN vs list Andrey Voloshin: initial S unexplained, distinctive family
  name, missing middle initial only: explicit slot 4 (D369; KO1 without: 2 errors). The same person is printed as
  "Andrey S. Voloshin" in lit_h32 and lit_h51, which confirms the S. KO2 (Cherenkov without 2) 2 errors. ok.
- groote2016 (8; printed): "Ghent University - imec" Photonics Research Group + department (block 1), Ghent
  University NB-Photonics centre, "Ghent University - IMEC" CMST (block 3; case as printed, D426; GR2 lower-case
  imec 0 errors, case-folded, neutral), all Ghent, BE; X-Celeprint Limited, Cork, IE; X-Celeprint Inc., Research
  Triangle Park, US. Günther with a detached accent in the text layer (D282). GR1 (Cardile on 1) 3 errors. Alin M.
  Fecioru / Christopher Bower / Danae vs list forms matched by name. ok.
- boyraz2004 (2; single, slots from header): the block is printed on three lines: OCSL unit, "University of
  California, Los Angeles" (org + campus Los Angeles, D301), Los Angeles with state and postal code, no country:
  country "" (BO1 US: 2 errors). A web address line follows the block (not recorded). BO2 (no flag) 1 error. ok.
- mohanty2020 (11; printed): Columbia EE, New York; Cornell ECE, Ithaca; Cold Spring Harbor Laboratory, Cold Spring
  Harbor; Rochester Institute of Optics, Rochester; US. The header prints 10 names; list slot 4 Samantha P. Roberts
  is not printed (and does not occur in the text): `author_list_differs`, no_header (MO1 without the flag: 1 error).
  Gaurang Bhatt vs list Gaurang R. Bhatt matched to slot 5 by name. MO2 (Bhatt forced to slot 4) passes with a
  warning: the known explicit-slot gap (lit_h76 O1). Asterisks = equal contribution. ok (#4 gap).
- dulkeith2006 (5; single, slots from header): IBM T.J. Watson Research Center, Yorktown Heights; state and postal
  code, no country: country "" (DU1 US: 2 errors). DU2 (no flag) 1 error. ok.
- gorin2008 (5; single, slots from header): Université de Sherbrooke, Sherbrooke, CA (province and postal code not
  recorded). Asterisk = corresponding. GO1 (no flag) 1 error; GO2 (authors 1 / 2 swapped) 2 errors. ok.
- qiang2018 (14; printed, arXiv): block 1 University of Bristol with the QET Labs + H. H. Wills + EEE chain, a
  postal code and UK but no city: locality "" (roeloffzen2013 / singh2015 form; QI1 Bristol 0 errors, the known
  city-inside-org gap), GB; NUDT with the state key laboratory printed before it (unit), Changsha; block 3 National
  Innovation Institute of Defense Technology with its parent AMS after it (not copied, parent rule; QI3 AMS in
  more_orgs 0 errors, neutral but barred by the parent rule), Beijing; SYSU state key laboratory + school chain,
  Guangzhou; PKU state key laboratory + centre + school chain, Beijing; CN; UWA School of Physics, Crawley (state and
  postal code not recorded), AU; University of Queensland centre + school chain, Brisbane, AU. Xiaoqi Zhou 4,1 in
  printed order (QI2 1,4: 2 errors). Thomas Loke vs list T. Loke matched by name (QI4 slot 0: 2 errors, D302).
  Asterisk and dagger lines are contact lines. ok.

## Extractor calls (verified)

1. `slots_from_header` on fang2017, tien2011a, pintus2013, acoleyen2010, boyraz2004, dulkeith2006, gorin2008: exactly
   the 7 papers with `n_authors_meta` 0; YAML in printed order (FA1 / TI1 / AC2 / BO2 / DU2 / GO1 each 1 error
   without the flag; PI1 / GO2 show the order is checked). Confirmed.
2. mohanty2020 `author_list_differs`: 10 printed, list slot 4 Samantha P. Roberts not printed -> no_header (MO1).
   Confirmed.
3. Explicit D369 slots chauhan2021 "C. W. Hoyt" -> 10 (CH1; lit_h50 precedent) and kondratiev2017 "A. S. VOLOSHIN"
   -> 4 (KO1; lit_h32 / lit_h51 print Andrey S. Voloshin): each required, distinctive family name, only the middle
   initial missing from the list form. Confirmed.
4. Grouped layouts (D368) turner2006 (G1 4 authors, G2 3 authors) and roelkens2006a (G1 3, G2 2): position checks
   verified (TU1 / TU3 / RL1). Confirmed.
5. Contact markers dropped: wang2014d author 1 marker 2 and coddington2016 author 2 marker 2 point to contact lines
   (checked in text.md, contacts masked; WA1 / CO1). Confirmed.
6. fang2008a single block printed with a 1 that no author carries -> `single`, authors `[]` (FG1; lit_h30 form);
   unit left out because the campus is printed between org and department (FG2; lit_h12 / lit_h73 form). Confirmed.
7. "Ghent University - imec" (acoleyen2010, groote2016) and "Ghent University - IMEC" (groote2016) kept as printed
   (D426). Confirmed.
8. qiang2018 block 3 parent AMS not copied (QI3 neutral; parent rule) and block 1 empty locality (QI1 known gap).
   Confirmed.
9. `country: ""` where no country is printed: fang2017 block 7, turner2006 G1 / G2, bruzewicz2019, boyraz2004,
   dulkeith2006 (FA2 / TU2 / BR1 / BO1 / DU1 each 2 errors with US / DE). Every other block prints its country and
   carries it. Confirmed.
10. Campus splits (D301): UCSB with comma (tien2011a, pintus2013, shu2022, jin2018, fang2008a) and without comma
    (chauhan2021 blocks 1 / 5), UCLA (boyraz2004). Confirmed.
11. No street, building, postal code, P.O. box or e-mail text anywhere in the batch, notes included. Confirmed.

## Fixes (exact YAML edits)

F1 (fang2017 note, imprecise: no author name carries a detached accent; the detached accents are in Montréal and in
the block 7 org). In `data/_staging/people/lit_headers/lit_h77/headers.yaml`, line 7 (note of `lit:fang2017`),
replace

```
block 7 prints no country (country empty); author names and Montreal printed with detached accents in the extraction;
```

with

```
block 7 prints no country (country empty); Montréal and the block 7 org printed with detached accents in the extraction;
```

Probe of the batch with F1 applied (write run on a scratch copy): 0 errors, 2 warnings (unchanged); `header_rows.csv`,
`compare.csv`, `unmapped_orgs.csv` byte-identical to the stamped files (182 rows, 19 unmapped strings); only
`check_stamp.txt` changes. After applying, re-run `uv run python scripts/ofc_headers.py check lit_h77 --corpus lit`.

No other fix: no slot, marker, block field, role, locator or other note is wrong.

## Observations (no YAML change)

- O1 Known checker gaps reconfirmed: an explicit slot onto an unprinted list slot passes with a warning (MO2,
  Bhatt -> Roberts' slot 4; D287 / D369 enforced by review only); slot 0 + flag also passes where D369 allows an
  explicit slot (CH2); a printed country recorded empty passes (RL2, lit_h73 O2); a city inside the org name passes as
  locality (QI1); HK -> CN passes through the printed China (ZH1).
- O2 gyger2020 list slot 9 "Luc Thévenaz A" is a list artefact of the D412 kind.

## Lists for the coordinator

- D412 list: gyger2020 #9 ("Luc Thévenaz A"); mohanty2020 #4 (list Samantha P. Roberts not printed in the paper).
- D426 review list: chauhan2021 #10 (C. W. Hoyt / Chad Hoyt) and kondratiev2017 #4 (A. S. Voloshin / Andrey
  Voloshin) explicit slots.
- Org round (19 unmapped strings, 28 rows): Cold Spring Harbor Laboratory; Honeywell International; Howard University
  (EECS unit); Morton Photonics; Moscow Institute of Physics and Technology; NUDT (state key laboratory unit); National
  Innovation Institute of Defense Technology; Northern Arizona University (two unit forms); Princeton University (EE
  unit); Russian Quantum Center; Samsung R&D Institute Russia (SAIT-Russia Laboratory unit); Technical University
  Eindhoven (OED group unit); The University of Western Australia; U.S. Army Research Laboratory; University of
  Queensland; Universität Erlangen-Nürnberg; X-Celeprint Inc.; X-Celeprint Limited.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE / BASE_W | none | 0 errors, 2 warnings, 182 rows, 19 unmapped; derived files identical | batch as written |
| FA1 / FA2 / FA3 / FA4 | fang2017 no flag / block 7 country DE / Marquardt without 7 / block 2 unit shortened | 1 / 2 / 3 / 2 errors | flag, empty country, markers, unit chain verified |
| WA1 / WA2 | wang2014d no dropped marker / Stark slot 0 | 2 / 2 errors | contact marker and name match verified |
| TI1 / TI2 / PI1 | tien2011a no flag / Pintus 3,1 / pintus2013 authors 1-2 swapped | 1 / 2 / 2 errors | verified |
| ZH1 / ZH2 | zhang2018a block 2 CN / Hu without 3 | 0 / 3 errors | CN folded through printed China (HK per D249) / verified |
| TU1 / TU2 / TU3 | turner2006 Lipson to G2 / G1 country US / Foster to G1 | 4 / 2 / 2 errors | grouping and empty country verified |
| LU1 / BR1 | lu2020a Zou on 1 / bruzewicz2019 country US | 2 / 2 errors | verified |
| CH1 / CH2 / CH3 | chauhan2021 no slot 10 / slot 0 + flag / "Department of Physics" | 2 / 0 / 2 errors | slot required; slot 0 also passes (review-only call) / as-printed unit verified |
| SH1 / AC2 / CO1 | shu2022 X. Wang without 4 / acoleyen2010 no flag / coddington2016 no dropped marker | 3 / 1 / 2 errors | verified |
| FG1 / FG2 / FG3 / FG4 | fang2008a printed "1" on authors / unit in campus form / whole org + unit / "John E." | 8 / 4 / 0 / 0 errors | single required / unit not recordable with campus / neutral but no D301 split / neutral |
| RL1 / RL2 | roelkens2006a Baets to G2 / block 2 country "" | 4 / 0 errors | grouping verified / known O2 gap |
| GY1 / KO1 / KO2 | gyger2020 Wang on 1 / kondratiev2017 no slot 4 / Cherenkov without 2 | 2 / 2 / 2 errors | verified; slot required |
| GR1 / GR2 | groote2016 Cardile on 1 / block 3 lower-case imec | 3 / 0 errors | verified / case-folded, neutral |
| BO1 / BO2 / DU1 / DU2 / GO1 / GO2 | country US / no flag / swapped order on the single-block papers | 2 / 1 / 2 / 1 / 1 / 2 errors | verified |
| MO1 / MO2 | mohanty2020 no flag / Bhatt slot 4 | 1 / 0 errors (+1 warning) | flag required / known explicit-slot gap |
| QI1 / QI2 / QI3 / QI4 | qiang2018 block 1 Bristol / Zhou 1,4 / AMS more_orgs / Loke slot 0 | 0 / 2 / 0 / 2 errors | known gap / order verified / parent rule (neutral) / name match verified |
| FIX_W | F1 note rewording | 0 errors, 2 warnings, derived CSVs identical | F1 safe |
