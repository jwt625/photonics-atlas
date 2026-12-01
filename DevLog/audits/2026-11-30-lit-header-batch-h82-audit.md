---
title: Fresh-context audit of the lit author-affiliation batch lit_h82 (25 papers)
date: 2026-11-30
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes / a page render; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h82/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts; DevLog-011 D352-D369, D426, D572, D686, D727, D809 (lit_h73 O1) and earlier lit rulings; D249, D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h79 audit
verdict: GO with F1 (kues2017 note and four dropped-marker reasons reworded, no row change); 176 slots audited, 169 recorded + 7 no_header (kues2017 6 unreadable, wang2011 slot 1 not printed); 186 rows; 0 wrong rows; 1 imprecise note (kues2017)
---

# Lit header batch audit: lit_h82 (2026-11-30)

## Scope

Batch lit_h82: 25 papers (Optics Express / OSA numbered or single blocks for 13, IEEE first-page footnote statements
(prose) for 8 (rumley2014, taubenblatt2011, soraceagaskar2019, chen2014b, tsuchizawa2010, wang2011, simard2012,
capmany2006, ryf2011; taubenblatt2011 recorded `single` with `p.1 footnote`), an IEEE Photonics Journal cover page
(krishnamoorthy2011, `p.2 header`), preprints for 4 (novoselov2004, obrien2007, kues2017, mckenna2020), a Frontiers
review (doerr2015)); 176 slots (compare.csv), 12 papers `slots_from_header`; 186 rows. Restricted corpus: this record
names only authors, orgs, units, cities and countries; no paper text is quoted and no contact, street, building,
postal or box text is copied (such spans are named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h82 --corpus lit --codes <id> --pdf`
  (all 25; krishnamoorthy2011 also with `--pages 2`); output kept in the session scratchpad `h82_audit/show/` only.
  `show` writes no log; the repo `logs/` count rose during the audit only through other streams' files
  (`patch_component_staging`, `merge_component_staging`, lit_h83 checks). The last repo `lit_h82` check log
  (23:35:41) predates this audit; md5 of every batch file identical before and after.
- kues2017 page 1 rendered from `source.pdf` (pdftoppm, scratchpad `h82_audit/render/`) to see what the garbled
  block 1 prints. Footnote targets checked in `text.md` with contact tokens masked: kues2017 (asterisk = equal
  contribution, plus sign = contact line), obrien2007 (the asterisk legend is a contact line at the end of the paper,
  not on page 1), mckenna2020 (asterisk = equal contribution, same line carries the contacts).
- Per slot: printed name vs the `show` author list (or the header order for the 12 header-slot papers, all 12 YAML
  author orders read against the printed line) and `compare.csv`; markers in both layers; block fields (org, unit
  chain, campus, city, country); role; locator; notes. Every `compare.csv` row whose header and list names differ
  read by hand (54 rows): all are initials / middle-name / accent / capitals / hyphen-glyph variants matched by name,
  except gan2007 #9 (explicit slot) and wang2011 #1 (slot 0).
- Committed lit batches grepped for each form question: Oracle Labs + Oracle (lit_h80 li2012a), Bell Laboratories +
  Alcatel-Lucent (lit_h50), Kärtner / Käertner explicit slot (lit_h18, lit_h47, lit_h63 ahn2007), "The author"
  single-author footnote (lit_h46 / lit_h64 xu2025b / dong2016), "Jr." without the printed comma (Holmes, Osgood,
  Delfyett forms), statement-verb article "the" not copied (1177 of 1196 committed prose blocks; the 19 with a
  leading article are names such as "The University of Tokyo"), lookalike / garbled block-1 marker in
  `dropped_markers` (lit_h26 Iadanza).
- All 186 rows of `header_rows.csv` read by paper: roles primary 169, additional 16, present address 1; basis printed
  89, single 38, prose 59; grade A 186; locators `p.1 header` 115, `p.1 footnote` 60, `p.2 header` 11; countries US 89,
  CA 19, BE 18, JP 32, GB 9, CN 8, RU 3, ES 3, IT 2, NL 1, HK 1, AU 1. `compare.csv`: 169 `recorded`, 7 `no_header`;
  `order_differs` false on all 176 rows. The slot-0 author (wang2011 Xu Wang) has no row (extra-author list at
  aggregate), as D369 intends.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail / phone / fax words,
  3+-digit numbers, street, road, avenue, ave, drive, boulevard, lane, suite, building, room, hall, box, P.O., cedex,
  postal, mall, route, US / CA / AU state and province abbreviations and names, and every street, building, site,
  box and postal token printed in this batch's blocks, searched by its printed spelling and not repeated here). Hits:
  the file comments; decision and batch ids; type words in notes ("street address(es)", "postal code(s)", "postal
  box", "building name(s)", "site name", "state(s)", "province(s)", "prefecture", "correspondence box");
  "California" / "Georgia" / "Telephone" only inside org names; "New York" and "Québec" as recorded cities; "Hall"
  as a surname. No contact, URL, postal code, street, building, box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h82_audit/tools/probe.py` with `v1.json` / `vfix.json`, scratch `LIT_BASE`, `RunLog`
  redirected to `h82_audit/logs/`; 39 runs: base dry run, base write run, 36 variants, one fix write run). Batch as
  written: 0 errors, 1 warning (explicit slot gan2007 #9); scratch write-run derived files byte-identical to the
  stamped `header_rows.csv`, `compare.csv`, `unmapped_orgs.csv`, `check_stamp.txt` (sha256 ed726eca...).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | imprecise | wrong |
|---|---|---|---|---|---|---|
| lit_h82 | 25 / 25 | 176 | 169 | 7 (kues2017 6, wang2011 1) | 0 | 0 |

- Papers ok 24, partial 1 (kues2017), unreadable 0; `slots_from_header` 12 (sherwooddroz2011, geng2009, belt2013,
  novoselov2004, rumley2014, krishnamoorthy2011, taubenblatt2011, borselli2005, fukuda2005, tsuchizawa2010, baba2013,
  capmany2006: exactly the papers.csv rows with `n_authors_meta` 0); `author_list_differs` 1 (wang2011); explicit
  slots 2 (gan2007 #9, wang2011 slot 0); order warnings 0; present addresses 1 row (tsuchizawa2010 P3); dropped
  markers 4 (kues2017 marker 1 on Kues, Sciara, Wetzel, Morandotti); unreadable authors 6 (kues2017); 6 unmapped org
  strings (11 rows).
- Per paper (slots / rows): sherwooddroz2011 2 / 3; li2012b 12 / 12; doerr2015 1 / 1; geng2009 7 / 7; belt2013 8 / 8;
  novoselov2004 8 / 8; rumley2014 6 / 6; krishnamoorthy2011 11 / 11; taubenblatt2011 1 / 1; gan2007 9 / 9;
  borselli2005 3 / 3; keyvaninia2012a 6 / 11; bock2010a 10 / 11; obrien2007 1 / 1; soraceagaskar2019 11 / 11;
  mckenna2020 9 / 9; fukuda2005 8 / 8; chen2014b 8 / 8; kues2017 14 / 8; tsuchizawa2010 8 / 9; baba2013 8 / 16;
  wang2011 5 / 4; simard2012 4 / 4; capmany2006 3 / 3; ryf2011 13 / 14.
- Privacy findings: 0. Notes: 24 correct, 1 imprecise (F1 kues2017).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (176) | 176 | 0 | 0 | 0 |
| markers (170 readable authors) | 170 | 6 (kues2017 unreadable) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / campus / locality / country) (186 rows) | 186 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 186 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (25) | 24 | 0 | 1 (F1) | 0 |

## Per-paper findings

- sherwooddroz2011 (2; printed, slots from header): Cornell ECE, Ithaca, US; Kavli Institute at Cornell for Nanoscale
  Science, Ithaca, US (state and postal codes not recorded). SD1 (Lipson without 2) 1 error. ok.
- li2012b (12; printed): block 1 prints Oracle Labs, then Oracle: unit + org (lit_h80 li2012a form; LI1 org "Oracle
  Labs" alone 0 errors, neutral), San Diego, US; Luxtera Inc., Carlsbad, US. List forms G. Masini, Hiren D.
  Thacker, Ivan N. Shubin, J. E. Cunningham matched by name. ok.
- doerr2015 (1; single): Acacia Communications, Hazlet, US, from the block under the author line (page 1 lower part
  of the text); the margin correspondence box repeats the org with a street address and is correctly not recorded.
  List form Christopher Richard Doerr matched. ok.
- geng2009 (7; single, slots from header): Institute of Semiconductors, Chinese Academy of Sciences (one printed name)
  with Optoelectronic System Laboratory as unit, Beijing, CN; postal box and postal code not recorded. ok.
- belt2013 (8; single, slots from header): UCSB ECE Department printed before the org; org University of California
  + campus Santa Barbara (D301), locality Santa Barbara (printed once, lit_h53 / lit_h79 belt2014 form), US. ok.
- novoselov2004 (8; printed, preprint, slots from header): University of Manchester Physics, Manchester, GB;
  Institute for Microelectronics Technology, Chernogolovka, RU. Names with unspaced initials as printed, including
  "I.V.Grigorieva". NO1 (Morozov on 1) 2 errors. ok.
- rumley2014 (6; prose, slots from header): "The authors are with" = every author; Columbia EE, New York, US. Detached
  accent in Sébastien (D282). Institutional download stamp ignored. RU1 (Bergman without P1) 3 errors. ok.
- krishnamoorthy2011 (11; printed, slots from header): page 1 is the cover with names only; page 2 prints the marked
  author line and blocks: Oracle Labs, San Diego, US; Luxtera Inc., Carlsbad, US; locator `p.2 header` (D366).
  Here Oracle Labs is printed without Oracle (org alone, correct). KR1 (locators removed) 26 errors; KR2 (Pinguet on
  1) 2 errors. ok.
- taubenblatt2011 (1; single, `p.1 footnote`, slots from header): the footnote statement has the singular subject
  "The author"; TA1 (as prose P1) 2 errors (author not named in the subject), so `single` with the footnote locator
  is the only passing record (xu2025b / dong2016 precedent). IBM T. J. Watson Research Center, Yorktown Heights, US.
  TA2 (locator removed) 0 errors: neutral; the block is printed in the footnote, so the locator is right. ok.
- gan2007 (9; single): MIT RLE, Cambridge, US (street, state, postal code and the contact line not recorded). Author 9
  printed F. X. Kärtner, list Franz X. Käertner: GA1 (no slot) 2 errors; explicit slot 9 is a transliteration
  variant within D287 (lit_h18 / lit_h47 / lit_h63 precedent). Other list forms matched by name. ok.
- borselli2005 (3; single, slots from header): Caltech Applied Physics, Pasadena, US. ok.
- keyvaninia2012a (6; printed): "Ghent University-imec" kept dash-joined as printed (D426) with Photonics Research
  Group, Ghent, BE (street and postal code not recorded); Ghent University NB-Photonics, Ghent, BE; Eindhoven
  University of Technology (TU/e) COBRA Research Institute, Eindhoven, NL ("The Netherlands" printed). KE1 (Van
  Veldhoven on 1,2) 3 errors. ok.
- bock2010a (10; printed): NRC Canada Institute for Microstructural Sciences, Ottawa, CA; University of Ottawa Centre
  for Research in Photonics, Ottawa, CA. List forms J. Lapointe, Andre Delage, G. C. Aers, Unicode-hyphen Dan-Xia Xu,
  Adam S. Densmore matched. BO1 (Hall on 1) 2 errors. ok.
- obrien2007 (1; single, preprint): University of Bristol with the Centre / H. H. Wills Physics Laboratory /
  Department chain as unit, Bristol, GB; a building name and street between org and city not recorded. The asterisk
  legend is a contact line at the end of the paper (not page 1): note accurate. Curly apostrophe matches the list
  form. ok.
- soraceagaskar2019 (11; prose): statement 1 MIT Lincoln Laboratory, Lexington, US (9 authors); statement 2
  Massachusetts Institute of Technology, Cambridge, US (West, Ram). Membership designations ignored; download stamp
  ignored. SO1 (West on P1) 4 errors. ok.
- mckenna2020 (9; printed single block with marker 1, D285): author line in capitals recorded as printed; Stanford
  University Ginzton Laboratory, Stanford, US (street, state, postal code not recorded). Asterisk = equal
  contribution (symbol, no entry needed). MC1 (mixed-case name) 0 errors: case is folded, capitals kept as printed
  (komljenovic2017 form). ok.
- fukuda2005 (8; single, slots from header): NTT Microsystem Integration Laboratories, locality "Atsugi-Shi" as
  printed (D366; FU1 lowercase 0 errors, case folded), JP; street and prefecture not recorded. ok.
- chen2014b (8; prose): statement 1 Interuniversity Microelectronics Center, Department of Photonics, Leuven, BE (7
  authors); statement 2 "Ghent University—IMEC" (em dash as printed, D426) with PRG + Department of Information
  Technology, Ghent, BE (Roelkens; list Günther folded). CH1 (Roelkens on P1) 5 errors. ok.
- kues2017 (14; partial): see the extractor calls below and F1. Blocks 2-10 verified: Glasgow Engineering, Glasgow, GB
  (building and street not recorded); Palermo DEIM, Palermo, IT; Sussex SMPS, locality Falmer (first printed place,
  Brighton second, D288; KU5 Brighton 0 errors, review-only); City University of Hong Kong Physics and Material
  Science, Hong Kong, HK ("Hong Kong, China" -> HK, D249; KU4 CN 0 errors, review-only; street not recorded); XIOPM,
  "Chinese Academy of Science" as printed, with the state key laboratory as unit, Xi'an, CN; Swinburne CMP, Hawthorn,
  AU (state and postal code not recorded); Strathclyde Institute of Photonics + Physics, Glasgow, GB; UESTC IFFS,
  Chengdu, CN; ITMO full name, St. Petersburg, RU. KU2 (Kues without dropped 1) 2 errors; KU3 (Sciara on 4) 2
  errors; KU8 (Cino on 4) 2 errors. List forms Yanbing Young Zhang, Alfonso Carmelo Cino, David Moss matched. Gap
  slots 6. Rows ok; note imprecise (F1).
- tsuchizawa2010 (8; prose, slots from header): statement 1 (7 authors) NTT Microsystem Integration Laboratories +
  Nippon Telegraph and Telephone Corporation, Atsugi-shi (hyphenated across a line in both layers), JP; statement 2
  "S. Park was with" the same unit / org (affiliation of the work); statement 3 "He is now with" PhotonIC Corporation
  as `present_address`, which prints a state and postal code but no city: locality "", country US ("USA" printed).
  TS1 (P3 as affiliation) 2 errors; TS2 (Park without P3) 3 errors; TS3 (Park on P1) 5 errors. ok.
- baba2013 (8; printed, slots from header): blocks 1 PETRA and 2 AIST print only the country (locality "", JP); block 3
  PECST, Tsukuba, JP: the site name and street printed before the city are not recorded; prefecture and postal code
  not recorded. BA1 (Hirayama on 1,3) 2 errors; BA2 (block 3 locality "") 0 errors (empty locality not enforced;
  Tsukuba is the printed city, correct). ok.
- wang2011 (5; prose): "The authors are with" = every author; UBC ECE, Vancouver, CA. Printed Xu Wang vs list
  Xiaoyang Wang: WA1 (no slot, no flag) 2 errors; WA2 (explicit slot 1) 0 errors with a warning, i.e. the checker
  would accept it, but the full given names differ (D287 / D369: slot 0 + `author_list_differs`). Extractor's slot 0
  is the rule-conforming call; list slot 1 is a D412 correction candidate. ok.
- simard2012 (4; prose): statement 1 Université Laval with the Centre d'Optique, Photonique et Laser (curly apostrophe
  as printed) + Department chain, city printed Montreal (recorded as printed; SI1 Québec 2 errors), CA; statement 2
  TeraXion, Québec, CA. SI2 (Painchaud on P1) 5 errors. ok.
- capmany2006 (3; prose, slots from header): "The authors are with" = every author; Universidad Politecnica de Valencia
  ITEAM, Valencia, ES. CA1 (Pastor without P1) 3 errors. ok.
- ryf2011 (13; prose): P1 Bell Laboratories, Alcatel-Lucent printed as unit then org (lit_h50 form), Holmdel, US (7
  authors); P2 Microsystems and Nanotechnology Research Department, Bell Laboratories + Alcatel-Lucent, Murray Hill,
  US (Bolle); P3 Rochester Institute of Optics, Rochester, US; P4 Lehigh Physics, Bethlehem (hyphenated across a
  line), US; P5 OFS, Norcross, US (Peckham, McCurdy: statement prints A. McCurdy); P6 OFS, Norcross, US (Lingle,
  second statement naming the same org = second block, contract); P7 clause Georgia Tech ECE, city printed
  "Altanta" (recorded as printed; RY1 Atlanta 2 errors), US. "Robert Lingle, Jr." recorded without the comma
  (committed Jr. form). RY2 (Lingle without P7) 3 errors; RY3 (McCurdy on P6) 4 errors; RY4 (Bolle on P1) 5 errors.
  ok.

## Extractor calls (verified)

1. kues2017 `partial`: block 1 is garbled in both text layers (only the marker and dash runs survive); the page render
   shows it is printed normally (INRS-EMT, Varennes, Canada; street and postal code not copied), so it cannot be
   recorded against a text layer. Authors 2, 3, 4, 7, 13 carry only marker 1: `unreadable` (KU7, Reimer readable with
   only a dropped 1: 1 error, "no markers and no unmarked block"). Kues, Sciara, Wetzel keep their other markers with
   marker 1 in `dropped_markers` (lit_h26 Iadanza form). Morandotti (last author, printed 1,9,10 plus a symbol): KU1
   (readable with 9, 10 + dropped 1) 2 errors, "printed markers differ", because the last author's run is checked as
   a prefix and the prefix check ignores `dropped_markers` (lit_h73 O1); `unreadable` with markers 9, 10 kept is the
   only passing record and keeps blocks 9 and 10 verified (KU6, block 1 recorded with authors carrying 1: 5 errors).
   Confirmed; note wording imprecise (F1).
2. gan2007 explicit slot 9 for F. X. Kärtner / Franz X. Käertner (GA1). Confirmed.
3. wang2011 Xu Wang slot 0 + `author_list_differs` (WA1 / WA2). Confirmed.
4. taubenblatt2011 `single` with `p.1 footnote` (TA1 / TA2). Confirmed.
5. krishnamoorthy2011 `p.2 header` on both blocks (KR1 / KR2). Confirmed.
6. "Bell Laboratories, Alcatel-Lucent" as unit + org (ryf2011 P1, P2); "Oracle Labs, Oracle" as unit + org (li2012b).
   Confirmed.
7. "Ghent University-imec" (keyvaninia2012a) and "Ghent University—IMEC" (chen2014b) kept as printed (D426). Confirmed.
8. simard2012 Montreal printed for Université Laval, recorded as printed (SI1). Confirmed.
9. tsuchizawa2010 Park: P2 former NTT (`was with`, affiliation), P3 PhotonIC Corporation present address with a state
   but no city: locality "", country US (TS1 / TS2 / TS3). Confirmed.
10. ryf2011 "Altanta" recorded as printed (RY1); P7 clause carried by Lingle (RY2). Confirmed.
11. Institutional download stamps (10 papers: capmany2006, chen2014b, gan2007, rumley2014, ryf2011,
    simard2012, soraceagaskar2019, taubenblatt2011, tsuchizawa2010, wang2011) are not recorded anywhere. Confirmed.
12. No street, building, postal code, P.O. box or e-mail text anywhere in the batch, notes included. Confirmed.

## Fixes (exact YAML edits)

All in `data/_staging/people/lit_headers/lit_h82/headers.yaml`.

F1 (kues2017 note and dropped-marker reasons, imprecise: block 1 is printed normally on the page; only the two text
layers are garbled. The page-render values are added to the note for re-recording, as foster2011 keeps its block
values). Line 271 (note), replace

```
block 1 is printed garbled in both text layers (only the marker and dashes survive): not recorded;
```

with

```
block 1 is garbled in both text layers (only the marker and dashes survive; the page render prints INRS-EMT, Varennes, Canada): not recorded;
```

and on lines 283, 287, 288 and 296 (Kues, Sciara, Wetzel, Morandotti; 4 occurrences, replace all), replace

```
reason: "block 1 printed garbled in both text layers (block not recordable)"
```

with

```
reason: "block 1 garbled in both text layers (block not recordable)"
```

Probe of the batch with F1 applied (FIX1_W, write run on a scratch copy): 0 errors, 1 warning; `header_rows.csv`,
`compare.csv`, `unmapped_orgs.csv` byte-identical to the stamped files (the reasons are not carried into derived
files). After applying, re-run `uv run python scripts/ofc_headers.py check lit_h82 --corpus lit` (the stamp changes
with the YAML hash).

No other fix: no slot, marker, block field, role, locator or other note is wrong.

## Observations (no YAML change)

- O1 lit_h73 O1 reconfirmed with a new consequence: the last author's prefix check ignores `dropped_markers`, so a
  last author whose run starts with a dropped marker can never pass (KU1). Checker item: strip the author's dropped
  markers from the printed run before the prefix comparison. kues2017 Morandotti (blocks 9, 10, 2 rows) is lost
  until then.
- O2 Known review-only gaps reconfirmed: second printed place accepted as locality (KU5 Brighton), "China" accepted
  where D249 asks HK (KU4), empty locality not enforced (BA2), explicit slot accepted for a different given name
  (WA2; same class as lit_h79 KO2), org without the printed parent accepted (LI1).
- O3 `show` contact masking: in chen2014b, soraceagaskar2019, tsuchizawa2010 and ryf2011, address fragments broken
  across lines (domain-only remainders and, in chen2014b, a partial local part) survive the mask in the `show`
  output. Nothing reaches the batch; candidate fix for the mask (join hyphen / line breaks inside a contact
  parenthesis before masking).

## Lists for the coordinator

- Re-record list: kues2017 #14 Morandotti (blocks 9, 10) after the O1 checker fix; kues2017 block 1 (#1-#7, #13, #14)
  only from a usable text layer or OCR (render values in the note after F1).
- D412 correction candidate: wang2011 list slot 1 Xiaoyang Wang (printed Xu Wang).
- D426 review list: explicit slot gan2007 #9 (Kärtner / Käertner).
- Org round (6 unmapped strings, 11 rows): Institute for Microelectronics Technology (RU); Lehigh University
  (Department of Physics); OFS (US, 3 rows); University of Palermo (DEIM); University of Sussex (SMPS); Xi'an
  Institute of Optics and Precision Mechanics, Chinese Academy of Science (state key laboratory).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE / BASE_W | none | 0 errors, 1 warning, 186 rows, 6 unmapped; derived files identical | batch as written |
| KU1 / KU2 / KU3 | Morandotti readable 9,10 + dropped 1 / Kues without dropped 1 / Sciara on 4 | 2 / 2 / 2 errors | last-author prefix gap (O1); runs verified |
| KU4 / KU5 | block 5 CN / block 4 Brighton | 0 / 0 errors | review-only (O2) |
| KU6 / KU7 / KU8 | block 1 recorded (INRS-EMT) with marker 1 kept / Reimer readable, dropped 1 / Cino on 4 | 5 / 1 / 2 errors | block 1 unverifiable; unreadable forced; verified |
| GA1 | gan2007 no slot | 2 errors | slot required |
| WA1 / WA2 | wang2011 no slot, no flag / slot 1 | 2 / 0 errors | slot 0 is the D287 call; WA2 review-only |
| TA1 / TA2 | taubenblatt2011 as prose / no locator | 2 / 0 errors | single forced; locator neutral |
| KR1 / KR2 | krishnamoorthy2011 locators removed / Pinguet on 1 | 26 / 2 errors | p.2 header required; verified |
| TS1 / TS2 / TS3 | P3 as affiliation / Park without P3 / Park on P1 | 2 / 3 / 5 errors | roles and statements verified |
| RY1 / RY2 / RY3 / RY4 | Atlanta / Lingle without P7 / McCurdy on P6 / Bolle on P1 | 2 / 3 / 4 / 5 errors | as printed; clause and statements verified |
| SI1 / SI2 | Québec for Laval / Painchaud on P1 | 2 / 5 errors | Montreal as printed; verified |
| SO1 / CH1 / RU1 / CA1 | West on P1 / Roelkens on P1 / Bergman `[]` / Pastor `[]` | 4 / 5 / 3 / 3 errors | verified |
| NO1 / BA1 / BO1 / KE1 / SD1 | Morozov on 1 / Hirayama on 1,3 / Hall on 1 / Van Veldhoven on 1,2 / Lipson without 2 | 2 / 2 / 2 / 3 / 1 errors | verified |
| BA2 / LI1 / MC1 / FU1 | baba2013 block 3 locality "" / li2012b org Oracle Labs alone / mixed-case name / Atsugi-shi | 0 / 0 / 0 / 0 errors | review-only or case-folded; batch values as printed |
| FIX1_W | F1 | 0 errors, 1 warning; derived CSVs identical | fix safe |
