---
title: Fresh-context audit of the lit author-affiliation batch lit_h79 (27 papers)
date: 2026-11-29
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h79/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts; DevLog-011 D352, D366, D368, D369, D426 (G6), D572, D779 (lit_h70 levy2011), D809, D826 (lit_h76 miller2015), D843 and earlier lit rulings; D249, D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h77 audit
verdict: GO with F1-F3 (two note rewordings, one name-form edit on 3 slots; no affiliation row changes); 204 slots audited, 198 recorded + 6 no_header (foster2011, correct partial handling); 0 wrong rows; 3 imprecise name strings (ferrera2021); 2 imprecise notes (foster2011, zaske2012)
---

# Lit header batch audit: lit_h79 (2026-11-29)

## Scope

Batch lit_h79: 27 papers (Optics Express / OSA style numbered or single blocks for 13, Nature-family page-1 footnote
blocks for 5 (dong2015, kittlaus2017, zhou2015, song2015, koeber2015), arXiv preprints for 7 (papp2011, furst2010,
zaske2012, liu2018c, savchenkov2008, xue2015a, abdollahramezani2020), grouped conference layouts for 2 (ferrera2021,
jones2005), end-of-paper author details for 1 (quack2023)); 204 slots (compare.csv), 11 papers `slots_from_header`;
239 rows. Restricted corpus: this record names only authors, orgs, units, cities and countries; no paper text is quoted
and no contact, street, building, postal or box text is copied (such spans are named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h79 --corpus lit --codes <id> --pdf`
  (all 27; quack2023 also with `--pages 21`); output kept in the session scratchpad `h79_audit/show/` only. The repo
  `logs/` count rose during the dumps only through other streams' files (`patch_component_staging`, `lit_merge_*`,
  `merge_component_staging`, `validate_db`); `show` writes no log. Footnote targets checked in `text.md` with contact
  tokens masked: xue2015a (asterisk and dagger lines are contact lines, p.6 of the text), liu2018c (asterisks =
  equal contribution, dagger = contact line), abdollahramezani2020 / zaske2012 / schlieer2012 (asterisk = corresponding
  or contact line), koeber2015 (asterisk = equal contribution), quack2023 (envelope + correspondence line).
- Per slot: printed name vs the `show` author list (or the header order for the 11 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes. A scripted verbatim test of every name and field against the flattened text layer flagged only
  detached-accent / ligature / line-break artefacts (D282) and the three ferrera2021 names (F2).
- Committed lit batches grepped for each form question: levy2011 / miller2015 (G6 precedents), Camperdown (lit_h53),
  end-of-paper author details (lit_h04 / lit_h05), UCSB printed once (lit_h53), Nanjing University national
  laboratory unit chains, INTEC with imec forms, unspaced initials in names ("S.M.C. Abdulla", "L.J. Kauppinen",
  "X.Steve Yao" recorded as printed; lit_h67 tsuchizawa2003 recorded spaced with a note).
- All 239 rows of `header_rows.csv` read by paper: roles primary 198, additional 35, present address 6; basis printed
  200, single 22, grouped 17; grade A 239; locators `p.1 header` 165, `p.1 footnote` 53, `p.21 affiliations` 21.
  `compare.csv`: 198 `recorded`, 6 `no_header` (foster2011); `order_differs` false on all 204 rows.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, 3+-digit numbers, street, road,
  avenue, drive, boulevard, lane, suite, building, batiment, room, hall, box, P.O., cedex, mail, phone, fax, postal,
  park, US / AU / CA state and province names, and every street, building, site, box and postal token printed in this
  batch's blocks, searched by its printed spelling and not repeated here). Hits: the file comments; paper and decision
  ids; type words in notes ("street address(es)", "postal code(s)", "state(s)", "province(s)", "building number",
  "park name", "site name", "site code", "address detail(s)"); "California" / "Florida" / "Georgia" only inside org
  names; "Evans" only inside the city Evanston. No contact, URL, postal code, street, building, box or e-mail text
  anywhere, notes included.
- Probes on scratch copies (`h79_audit/probes/probe.py` + `variants.py` / `variants2.py`, scratch `LIT_BASE`,
  `RunLog` redirected to `h79_audit/logs/`; 51 runs: 47 variants (FE5 in the second round), the base dry run, the
  base write run and two fix write runs; F3 not probed, note-only). Batch as written: 0 errors, 6 warnings (explicit slots bradley2014 #3, komljenovic2017 #3, zhang2018 #3,
  xue2015a #5 / #6, quack2023 #18); scratch write-run derived files byte-identical to the stamped `header_rows.csv`,
  `compare.csv`, `unmapped_orgs.csv`, `check_stamp.txt`. md5 of every repo batch file identical before and after the
  audit; `check_stamp.txt` matches `headers.yaml` (sha256 189ba185...).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | imprecise | wrong |
|---|---|---|---|---|---|---|
| lit_h79 | 27 / 27 | 204 | 195 | 6 (foster2011) | 3 (ferrera2021 names) | 0 |

- Papers ok 26, partial 1 (foster2011), unreadable 0; `slots_from_header` 11 (li2013c, dong2015, ferrera2021,
  papp2011, furst2010, jones2005, foster2011, song2015, belt2014, koeber2015, chen2015d: exactly the papers.csv rows
  with `n_authors_meta` 0); `author_list_differs` 0; explicit slots 6; order warnings 0; present addresses 6 rows
  (koeber2015 blocks 2, 4, 5, 7); dropped markers 0; grouped papers 2; unreadable authors 6 (foster2011); 7 unmapped
  org strings (22 rows).
- Per paper (slots / rows): schlieer2012 3 / 9; li2013c 6 / 6; dong2015 6 / 12; ferrera2021 10 / 10; kittlaus2017
  3 / 3; papp2011 2 / 2; furst2010 7 / 14; bradley2014 8 / 8; zaske2012 11 / 11; jones2005 7 / 7; sharping2006 8 / 8;
  komljenovic2017 4 / 4; zhang2018 9 / 13; foster2011 6 / 0; liu2018c 8 / 10; savchenkov2008 6 / 6; zhou2015 3 / 3;
  xiang2020 8 / 8; song2015 10 / 13; belt2014 2 / 2; xue2015a 7 / 10; abdollahramezani2020 8 / 9; quack2023 19 / 21;
  koeber2015 16 / 22; chen2015d 11 / 12; baehrjones2012a 14 / 14; chen2009 2 / 2.
- Privacy findings: 0. Notes: 25 correct, 2 imprecise (F1 foster2011, F3 zaske2012).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (204) | 201 | 0 | 3 (ferrera2021 #5, #7, #9 name form, F2) | 0 |
| markers (198 readable authors) | 198 | 6 (foster2011 unreadable) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (239 rows) | 239 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 239 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (27) | 25 | 0 | 2 (F1, F3) | 0 |

## Per-paper findings

- schlieer2012 (3; printed): MPQ Garching, DE; EPFL Lausanne, CH; LMU München with the faculty after it (unit),
  München, DE; block 4 Institut des Sciences Moléculaires d'Orsay (curly apostrophe as printed) with CNRS and
  Université Paris-Sud in `more_orgs` (a building detail between the two is not recorded), Orsay, FR. Schliesser vs
  list Schließer and Nathalie vs N. Picqué matched by name. SC1 (Paris-Sud dropped) 0 errors: more_orgs completeness
  is review-only; the batch value is complete. ok.
- li2013c (6; single, slots from header): ORC, University of Southampton, Southampton, GB. LI1 (no flag) 1 error. ok.
- dong2015 (6; printed, page-1 footnote): two USTC blocks (Key Laboratory of Quantum Information; Synergetic
  Innovation Center), Hefei, CN. DO1 (locator `p.1 header`) 0 errors (neutral); the blocks are printed after the
  abstract, so `p.1 footnote` is right. ok.
- ferrera2021 (10; grouped, D368, slots from header): authors 1-4 above INRS-EMT, Varennes, CA; 5-7 above Toronto
  Physics + Institute for Optical Sciences (one unit), Toronto, CA; 8-9 above Infinera Corp, Annapolis, US; 10 above
  University of Sydney with unit "CUDOS, School of Physics", a state but no city: locality "" (FE3 Sydney 0 errors:
  the known city-inside-org gap; "" is the D288 value). The (1) also-with Pavia block follows the INRS-EMT block but
  no author name carries (1) in either layer: not recorded (FE4 adding "1" to Ferrera: 3 errors). FE1 / FE2 (Moss to
  G3, Chu to G2): 3 / 2 errors, grouping verified. Names: printed "Z.Yang", "J.E. Sipe", "B.E. Little" (both
  layers), recorded spaced as "Z. Yang", "J. E. Sipe", "B. E. Little"; the checker folds punctuation (FE5 as printed:
  0 errors), so both pass, but the row names are not as printed: F2. Rows otherwise ok.
- kittlaus2017 (3; printed single footnote block with marker 1, D285): Yale Applied Physics, New Haven, US. ok.
- papp2011 (2; single, arXiv, slots from header): NIST, Boulder, US. ok.
- furst2010 (7; printed, arXiv, slots from header): MPL Erlangen, DE; University of Erlangen-Nuremberg Physics, no
  city: locality "" (FU2 Erlangen 0 errors, city-inside-org gap; "" correct); JPL with the Caltech parent not copied
  (FU1 Caltech in more_orgs 0 errors, neutral but barred by the parent rule), Pasadena, US; DTU Physics, Kongens
  Lyngby, DK. Fürst with a detached umlaut (D282). FU3 (no flag) 1 error. ok.
- bradley2014 (8; printed): MIT Photonic Microsystems Group + RLE, Cambridge, US; University at Albany CNSE with
  SUNY after it (parent, not copied; BRA2 SUNY in more_orgs 0 errors, neutral), Albany, US. Purnawirman: single name
  in both header and list, yet 0 matching slots without the explicit slot (BR1: 2 errors): slot 3 required.
  Coolbaugh / Watts / Adam list forms matched by name. ok.
- zaske2012 (11; printed, arXiv): Universität des Saarlandes with "Fachrichtung 7.2 (Experimentalphysik)" (a
  department designation, not an address; a campus site code between org and city not recorded), Saarbrücken, DE;
  Universität Stuttgart with the institute + SCoPE chain, Stuttgart, DE. Keßler vs list Kessler and Wolfgang-Michael vs
  W.-M. Schulz matched by name. ZA1 (Keßler on 1) 2 errors. The note says names and blocks are printed with detached
  umlauts: no author name on the line has an umlaut (Keßler has an intact eszett); the detached umlauts are in the
  block orgs, units and Saarbrücken only: F3. Rows ok.
- jones2005 (7; grouped, slots from header): G1 Intel Corporation, Santa Clara, state but no country: country "" (JO1
  US 2 errors; JO2 "CA" 2 errors, the state abbreviation is not taken as Canada); G2 Intel Corporation, Jerusalem, IL
  (park name and postal code not recorded). JO3 (Hak to G1) 2 errors. ok.
- sharping2006 (8; printed): Northwestern CPCC, Evanston; Cornell ECE and Cornell AEP, Ithaca; states only: country ""
  on all three (SH1 US 2 errors). Printed order 3,1,3,2,2,2,3,1 verified (SH2 2 errors). ok.
- komljenovic2017 (4; single, capitals): UCSB ECE (org + campus, D301), Santa Barbara, US. LARRY COLDREN vs list
  L.A. Coldren: KO1 without the slot 2 errors; distinctive family name, only the middle initial missing in the printed
  form: explicit slot 3 (D369 / D287; lit_h77 Hoyt / Voloshin form). KO2 (slot 0 + flag) also passes: review-only call.
  Accepted. ok.
- zhang2018 (9; printed): "Ghent University–imec" (en dash as printed, D426) PRG, Gent, BE (street and postal code not
  recorded); Ghent University Center for Nano- and Biophotonics, no city: locality "" (ZG2 Gent 2 errors); Tyndall
  with the UCC parent not copied (ZG1 UCC in more_orgs 0 errors, neutral) and the site name before Cork not recorded,
  Cork, IE; X-Celeprint Limited, Cork, IE. James O'Callaghan with the typographic apostrophe as printed: ZH1 without
  the slot 2 errors; ZH2 (straight apostrophe, no slot) 0 errors, so the curly form alone blocks the auto-match:
  explicit slot 3 accepted (lit_h72 apostrophe precedent). Gunther vs Günther folded. ok.
- foster2011 (6; partial, slots from header): blocks 1 (Cornell AEP) and 2 (Cornell ECE) print a building number
  between the school and Cornell University. FO1 (both blocks with unit + org, all markers, status ok): 4 errors (unit
  and org not one contiguous segment); FO2 (org only): 4 errors (block not found from its marker): the D426 G6 gap is
  real, and the only passing record would store the building number in `skip_between`, which D779 rules out. Block 3
  (Kavli Institute, Cornell, Ithaca, US) recorded and verified through Lipson's kept marker 3 (FO3 Lipson `[]`: block
  3 unused, 1 error). All six authors `unreadable`, no rows, values of blocks 1-2 kept in the note for re-recording:
  correct, same handling as lit_h70 levy2011 (same Cornell header form) and lit_h76 miller2015. The note cites "lit_h76
  levy2011 precedent": levy2011 is in lit_h70 (D779); lit_h76 holds miller2015: F1. Gap slots 6.
- liu2018c (8; printed, arXiv): EPFL Lausanne, CH; LIGENTEC SA, Lausanne, CH. Asterisks = equal contribution, dagger
  = contact line. Kippenberg list form matched. ok.
- savchenkov2008 (6; single, arXiv): OEwaves Inc., Pasadena, state only: country "" (SA1 US 2 errors). ok.
- zhou2015 (3; printed, page-1 footnote): PKU state key laboratory + school chain, Beijing, CN; MIT DMSE, Cambridge,
  US. Jurgen vs Jürgen folded. ok.
- xiang2020 (8; printed, capitals): UCSB ECE (org + campus), Santa Barbara, US; Morton Photonics, West Friendship,
  US. XI1 (Morton on 1) 3 errors. ok.
- song2015 (10; printed, page-1 footnote, slots from header): Rutgers ECE and Rutgers IAMDN, Piscataway; BNL CFN,
  Upton; Stanford EE, Stanford; UCF School of Optics/CREOL, Orlando; US; Nanjing University with the national
  laboratory + innovation center + college chain (committed Nanjing form), Nanjing, CN. SO1 (Wei Jiang, last author,
  without 6) 1 error (block 6 unused), SO2 (Lai without 3) 2 errors. ok.
- belt2014 (2; single, slots from header): UCSB ECE Department printed before the org, Santa Barbara printed once
  (campus and locality both, lit_h53 form; BE1 whole org 0 errors, neutral but no D301 split), US. ok.
- xue2015a (7; printed, arXiv): Purdue ECE and Purdue Birck Nanotechnology Center, West Lafayette, US (streets not
  recorded). Dan E. Leaird vs Daniel E. Leaird (XU1 2 errors; nickname with agreeing initials, lit_h73 xue2015
  precedent) and "Minghhao Qi" misprint vs Minghao Qi (XU2 2 errors; XU3 corrected spelling 4 errors, the misprint is
  what is printed): explicit slots 5 and 6 required and within D287. Symbols are contact lines. ok.
- abdollahramezani2020 (8; printed, arXiv): Georgia Tech ECE, Atlanta, US ("United States" printed); CUNY ASRC
  Photonics Initiative and CUNY Graduate Center Physics Program, New York, US. Alù with a detached accent. AB1 (Alù
  without 3) 3 errors. ok.
- quack2023 (19; printed, p.21 author details, D572): page 1 prints blocks 1-2 and refers to the end of the article;
  all seven blocks from page 21 (lit_h04 / lit_h05 form): EPFL Lausanne, CH; The University of Sydney AMME, locality
  Camperdown as printed (lit_h53 form; QU2 Sydney 0 errors, city-inside-org gap), AU; CSEM, Neuchâtel, CH; KTH
  Division of Micro and Nanosystems, Stockholm, SE; "Ghent University - IMEC" with the department + group chain, Gent,
  BE; imec vzw with "3DSIP Department, Si Photonics Group" after it, Leuven, BE; Tyndall National Institute, Cork, IE
  (site name and street not recorded). QU3 / QU4 (locator variants) 0 errors (neutral; page 21 is the complete
  list). QU5 (Zand on 7) 2 errors. Peter O'Brien with the typographic apostrophe vs list Peter A. O'Brien: QU1 without
  the slot 2 errors: explicit slot 18 accepted. Jezzini / Morrissey list forms matched by name. ok.
- koeber2015 (16; printed, page-1 footnote, slots from header): KIT IPQ + IMT chain, Karlsruhe, DE; present addresses
  block 2 ETH Institute of Electromagnetic Fields, Zurich, CH; block 4 MIT RLE, Cambridge, US; block 5 Infinera
  Corporation, Sunnyvale, US; block 7 Zhejiang University ISEE, Hangzhou, CN; affiliations block 3 University of
  Washington Chemistry, Seattle, US and block 6 "Ghent University – IMEC" PRG + department, Gent, BE. KB1 (block 2 as
  affiliation) 2 errors, KB2 (block 3 as present address) 4 errors, KB3 (Hui Yu without 7) 3 errors. Names as printed
  without middle-initial periods. The correspondence line repeats the KIT block (not a block). ok.
- chen2015d (11; printed, slots from header): IMEC, Leuven, BE; "Ghent University - imec" PRG + department, Ghent;
  Ghent University with "INTEC/IMEC" (one printed token, unit), Gent; BE. CD1 (unit dropped) 0 errors (neutral). P.
  Absil split across lines. ok.
- baehrjones2012a (14; printed): UW EE, Seattle, US (a campus box number not recorded); IME with the A*STAR parent
  not copied (BJ1 in more_orgs 0 errors, neutral), Singapore, SG; University of Delaware ECE (period printed between
  unit and org), Newark, US (building and postal code not recorded). Poshen vs Po-Shen Lee and the Unicode hyphen in
  the list form of Guo-Qiang Lo matched by name. ok.
- chen2009 (2; single): Cornell ECE, Ithaca, state only: country "". Lipson list form matched. ok.

## Extractor calls (verified)

1. foster2011 `partial`, blocks 1-2 unrecorded for the D426 G6 building-number gap, all six authors unreadable,
   Lipson keeps marker 3 so block 3 stays verified (FO1 / FO2 / FO3). Confirmed; the precedent batch in the note is
   wrong (F1).
2. Explicit slots: Purnawirman #3 (BR1), LARRY COLDREN #3 (KO1), James O'Callaghan curly apostrophe #3 (ZH1 / ZH2),
   Dan E. Leaird #5 (XU1), Minghhao Qi misspelling #6 (XU2 / XU3), Peter O'Brien curly apostrophe #18 (QU1): each
   required (2 errors without), each a D287 case. Confirmed.
3. ferrera2021 unmarked (1) Pavia block not recorded: no author carries (1) in either layer (FE4). Confirmed.
4. quack2023 blocks from the page-21 author details with `p.21 affiliations` (lit_h04 / lit_h05 form). Confirmed.
5. koeber2015 "Now with" blocks 2, 4, 5, 7 as `present_address` (KB1 / KB2 / KB3). Confirmed.
6. Parents not copied: Caltech after JPL (FU1), SUNY after Albany (BRA2), UCC after Tyndall (ZG1), A*STAR after IME
   (BJ1); each probe passes, so the parent rule is enforced by review only. Confirmed.
7. Locality as printed: Camperdown (QU2), "" for furst2010 block 2, zhang2018 block 2 and ferrera2021 G4 (FU2 / ZG2 /
   FE3), Kongens Lyngby, Gent / Ghent as printed per block. Confirmed.
8. `country: ""` where only a state is printed: jones2005 G1, sharping2006 (3 blocks), savchenkov2008, chen2009
   (JO1 / JO2 / SH1 / SA1). Confirmed.
9. Grouped layouts ferrera2021 (4 groups) and jones2005 (2 groups): position checks verified (FE1 / FE2 / JO3).
   Confirmed.
10. No street, building, postal code, P.O. box or e-mail text anywhere in the batch, notes included. Confirmed.

## Fixes (exact YAML edits)

All in `data/_staging/people/lit_headers/lit_h79/headers.yaml`.

F1 (foster2011 note, imprecise precedent: levy2011 is in lit_h70, D779; lit_h76 holds miller2015, D826). Line 206,
replace

```
(checker gap D426 G6, lit_h76 levy2011 precedent)
```

with

```
(checker gap D426 G6, lit_h70 levy2011 and lit_h76 miller2015 precedent)
```

F2 (ferrera2021 names as printed, 3 slots; both text layers print the initials without spaces; committed batches
record such forms as printed, e.g. "S.M.C. Abdulla", "L.J. Kauppinen"). Lines 60, 62, 64, replace

```
    - {name: "Z. Yang", markers: ["G2"]}
    - {name: "J. E. Sipe", markers: ["G2"]}
    - {name: "B. E. Little", markers: ["G3"]}
```

with

```
    - {name: "Z.Yang", markers: ["G2"]}
    - {name: "J.E. Sipe", markers: ["G2"]}
    - {name: "B.E. Little", markers: ["G3"]}
```

(each line replaced in place; the lines between them are unchanged).

F3 (zaske2012 note, imprecise: no author name carries a detached umlaut; the detached umlauts are in the blocks).
Line 123, replace

```
names and blocks printed with detached umlauts in the extraction;
```

with

```
the blocks printed with detached umlauts in the extraction;
```

Probes of the batch with the fixes applied (write runs on scratch copies): F1 alone (FIX1_W) 0 errors, 6 warnings,
`header_rows.csv`, `compare.csv`, `unmapped_orgs.csv` byte-identical to the stamped files; F1 + F2 (FIX12_W) 0 errors,
6 warnings, 239 rows, 7 unmapped strings, the only CSV changes are the `printed_name` / `header_name` / `meta_name`
strings of ferrera2021 #5, #7, #9 (3 lines each in `header_rows.csv` and `compare.csv`). F3 is a note-only change of
the same kind as F1 (no row effect). After applying, re-run `uv run python scripts/ofc_headers.py check lit_h79 --corpus
lit`.

No other fix: no slot, marker, block field, role, locator or other note is wrong.

## Observations (no YAML change)

- O1 Known checker gaps reconfirmed: a city inside the org name passes as locality (FE3 Sydney, FU2 Erlangen, QU2
  Sydney); parents in `more_orgs` pass (FU1, BRA2, ZG1, BJ1); a dropped `more_orgs` member passes (SC1); slot 0 + flag
  passes where D369 allows an explicit slot (KO2); punctuation inside names is folded (FE5), so name spacing is
  review-only.
- O2 Name matching does not fold the typographic apostrophe: ZH2 (straight apostrophe) auto-matches "James R.
  O'Callaghan" while the printed curly form needs the explicit slot (zhang2018 #3, quack2023 #18). A fold in the
  slot matcher would retire these two warnings; candidate checker item.
- O3 foster2011 and lit_h70 levy2011 share the same Cornell AEP / ECE header form with building numbers; both wait for
  the G6 skip span (re-record list: foster2011 #1-#6 with the block values in the note).

## Lists for the coordinator

- Re-record list (D426 G6): foster2011 #1-#6.
- D426 review list: explicit slots bradley2014 #3 (Purnawirman), komljenovic2017 #3 (LARRY COLDREN / L.A. Coldren),
  zhang2018 #3 and quack2023 #18 (typographic apostrophes), xue2015a #5 (Dan / Daniel) and #6 (Minghhao misprint).
- Org round (7 unmapped strings, 22 rows): Institut des Sciences Moléculaires d'Orsay; Ludwig-Maximilians-Universität
  München (Fakultät für Physik); Rutgers University (ECE; IAMDN); Swiss Federal Institute of Technology (ETH) (Institute
  of Electromagnetic Fields); University of Erlangen-Nuremberg (Physics); Universität des Saarlandes (Fachrichtung 7.2).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE / BASE_W | none | 0 errors, 6 warnings, 239 rows, 7 unmapped; derived files identical | batch as written |
| FO1 / FO2 / FO3 | foster2011 blocks 1-2 unit + org / org only / Lipson `[]` | 4 / 4 / 1 errors | G6 gap real; marker 3 needed |
| BR1 / KO1 / KO2 | Purnawirman no slot / Coldren no slot / Coldren slot 0 + flag | 2 / 2 / 0 errors | slots required; KO2 review-only |
| ZH1 / ZH2 | O'Callaghan no slot / straight apostrophe, no slot | 2 / 0 errors | curly apostrophe blocks auto-match (O2) |
| XU1 / XU2 / XU3 | Leaird no slot / Qi no slot / "Minghao" | 2 / 2 / 4 errors | slots required; misprint is printed |
| QU1 / QU2 / QU3 / QU4 / QU5 | O'Brien no slot / Sydney / blocks 1-2 p.1 footnote / block 7 no locator / Zand on 7 | 2 / 0 / 0 / 0 / 2 errors | slot required; city-in-org gap; locators neutral; markers verified |
| FE1 / FE2 / FE3 / FE4 / FE5 | Moss to G3 / Chu to G2 / G4 Sydney / Ferrera + "1" / names unspaced | 3 / 2 / 0 / 3 / 0 errors | grouping verified; gap; Pavia block unused; F2 passes |
| JO1 / JO2 / JO3 | jones2005 G1 US / G1 CA / Hak to G1 | 2 / 2 / 2 errors | empty country and grouping verified |
| SH1 / SH2 / SA1 | sharping2006 US / Sharping on 2 / savchenkov2008 US | 2 / 2 / 2 errors | verified |
| KB1 / KB2 / KB3 | koeber2015 block 2 affiliation / block 3 present address / Hui Yu without 7 | 2 / 4 / 3 errors | roles and markers verified |
| FU1 / FU2 / FU3 | Caltech more_orgs / block 2 Erlangen / no flag | 0 / 0 / 1 errors | parent rule review-only; city-in-org gap; flag required |
| BJ1 / ZG1 / BRA2 | A*STAR / UCC / SUNY in more_orgs | 0 / 0 / 0 errors | parent rule review-only |
| ZG2 | zhang2018 block 2 Gent | 2 errors | empty locality verified |
| SO1 / SO2 / AB1 | Wei Jiang without 6 / Lai without 3 / Alù without 3 | 1 / 2 / 3 errors | verified |
| DO1 / LI1 / ZA1 | dong2015 locator header / li2013c no flag / Keßler on 1 | 0 / 1 / 2 errors | locator neutral; verified |
| CD1 / BE1 / XI1 / SC1 | INTEC/IMEC dropped / belt2014 whole org / Morton on 1 / Paris-Sud dropped | 0 / 0 / 3 / 0 errors | neutral / neutral / verified / review-only |
| FIX1_W / FIX12_W | F1 / F1 + F2 | 0 errors, 6 warnings each | F1 derived CSVs identical; F1 + F2 changes only the 3 name strings |
