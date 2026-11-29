---
title: Fresh-context audit of the lit author-affiliation batch lit_h78 (22 papers)
date: 2026-11-29
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h78/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts; DevLog-011 D352, D366, D368, D369, D412, D426 and the lit_h16 sun2022 duplicate-marker precedent; D249, D285, D286d, D287, D288, D301 from DevLog-008; format from the lit_h76 audit
verdict: GO, no fixes; 144 slots audited, 142 recorded + 2 no_header (guo2018 #7 not printed in the header, wu2018b #8 unreadable); 0 wrong rows; 0 imprecise rows; 0 imprecise notes
---

# Lit header batch audit: lit_h78 (2026-11-29)

## Scope

Batch lit_h78: 22 papers (Optics Express / OSA single or numbered blocks 11, Optica / OSA capitals bylines 6
(harris2018, jiang2018b, chen2014a, wu2018b, li2017b, cheng2018a), arXiv preprints 3 (lu2019b, guo2018, obrien2009),
grouped layouts 3 (chu2005, bogaerts2004, liao2005), overlapping the counts above); 144 slots (compare.csv), 4 papers
`slots_from_header` (chen2012b, hosseini2009, dahlem2010, vos2007); 168 rows. Restricted corpus: this record names
only authors, orgs, units, cities and countries; no paper text is quoted and no contact, street, building, park, box,
campus-site or postal text is copied (such spans are named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h78 --corpus lit --codes <id> --pdf`
  (all 22); output kept in the session scratchpad `h78_audit/show/` only. `show` wrote nothing under `logs/`. The
  four `lit_headers_check_lit_h78_*` logs in `logs/` are the extractor's (01:10, before this audit); no audit run
  wrote there (probe logs in the scratchpad). Footnote targets checked in `text.md` without copying contact text:
  guo2018 (equal-contribution and two contact footnotes on a later page), lu2019b (two contact footnotes on a later
  page), wu2018b marker 7 and li2017b marker 5 (each starts a contact line on page 1).
- Per slot: printed name vs the `show` author list (or the header order for the 4 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, campus, city, country); role; locator; notes.
  Committed lit batches grepped for each form question (University of Colorado / Maryland campus forms, City
  University of Hong Kong countries, the Xi'an institute form and its registry alias, INRS forms, "Ghent University -
  IMEC" / en-dash form, "IMEC vzw", present-address units printed with a leading article, duplicate block markers).
- All 168 rows of `header_rows.csv` read by paper: roles primary 142, additional 25, present address 1 (dahlem2010
  Holzwarth); basis printed 115, single 31, grouped 22; grade A 168; locators all `p.1 header`. `compare.csv`: 142
  `recorded`, 2 `no_header`; `order_differs` true only on guo2018 (9 rows).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, 3+-digit numbers, street,
  road, avenue, drive, boulevard, lane, suite, building, bldg, room, floor, box, P.O., private bag, cedex, mail,
  phone, fax, postal, park, US state and Australian state abbreviations, provinces, and every street, building-code,
  park, ward and campus-site token printed in this batch's blocks, searched by its printed spelling and not repeated
  here). Hits: years inside paper ids; decision ids in notes and the file comment (D249, D352, D368, DevLog-011, 2026);
  type words in notes ("street address(es)", "postal code(s)", "postal box", "address codes", "state(s)",
  "province", "prefecture"); "Park" inside the campus / city College Park; "CA" only as the country code of Canada.
  No contact, URL, postal code, street, building, park name, box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h78_audit/probes/probe.py` + `variants.py`, scratch `LIT_BASE`, `RunLog` redirected to
  the scratchpad; 48 runs: 46 variants, the base dry run and the base write run). Run of the batch as written: 0
  errors, 1 warning (order guo2018); scratch write-run derived files byte-identical to the stamped `header_rows.csv`,
  `compare.csv`, `unmapped_orgs.csv`, `check_stamp.txt`. md5 of every repo batch file identical before and after the
  audit; `check_stamp.txt` matches `headers.yaml` (sha256 bfc0a1b8...).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | imprecise | wrong |
|---|---|---|---|---|---|---|
| lit_h78 | 22 / 22 | 144 | 142 | 2 | 0 | 0 |

- Papers ok 21, partial 1 (wu2018b, two blocks printed with marker 5 and none with 6), unreadable 0;
  `slots_from_header` 4 (exactly the papers.csv rows with `n_authors_meta` 0, each prints the D352 line in `show`);
  `author_list_differs` 1 (guo2018); explicit slots 0; order warnings 1 (guo2018); present addresses 1 (dahlem2010
  block 2); dropped markers 2 (wu2018b Lin 7, li2017b Li 5, both contact footnotes); unreadable authors 1 (wu2018b Ya
  Cheng); 12 unmapped org strings (23 rows).
- Gap slots (2): guo2018 #7 (Wenle Weng, list slot 7, not printed in the preprint header); wu2018b #8 (Ya Cheng,
  markers 1,2,4,5,6 unresolvable).
- Per paper (slots / rows): lu2019b 10 / 20; guo2018 9 / 10; chu2005 4 / 4; xu2021e 12 / 14; obrien2009 3 / 3;
  harris2018 11 / 11; xu2007a 5 / 5; chen2012b 4 / 4; jiang2018b 3 / 3; chen2014a 4 / 4; wu2018b 8 / 9; li2017b 9 / 13;
  hosseini2009 5 / 5; cheben2006 4 / 4; subbaraman2015 7 / 9; lu2013 2 / 2; liu2019d 11 / 14; cheng2018a 4 / 4;
  dahlem2010 6 / 7; bogaerts2004 10 / 10; liao2005 8 / 8; vos2007 5 / 5.
- Privacy findings: 0. Notes: 22 correct.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (144) | 142 | 2 (guo2018 #7, wu2018b #8) | 0 | 0 |
| markers (printed / single / grouped, 142 authors with rows) | 142 | 0 | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / campus / locality / country) (168 rows) | 168 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 168 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (22) | 22 | 0 | 0 | 0 |

## Per-paper findings

- lu2019b (10; printed, arXiv): NIST Microsystems and Nanotechnology Division + PML chain, Gaithersburg; University of
  Maryland + campus College Park (21 committed College Park blocks in other batches), Maryland NanoCenter; Carnegie Mellon ECE,
  Pittsburgh; NIST Time and Frequency Division + PML, Boulder; University of Colorado + campus Boulder (17 committed
  blocks), Physics; UMD Physics, College Park; all US. Asterisk and dagger point to contact footnotes on a later page
  (symbols, no block). Gregory Moille vs list Gregory T. Moille matched by name. LU1 (Qing Li without 3) / LU2
  (Srinivasan 1,2) 3 / 3 errors. ok.
- guo2018 (9; printed, arXiv): EPFL (accented, parenthesized acronym kept) LPQM and PHOSL, Lausanne, CH; TUM
  Physik-Department, München, DE; Tsinghua University, Beijing, CN (postal prefixes not recorded). The header prints 8
  names with Herkommer first; list slot 7 Wenle Weng is not printed anywhere in the header: `author_list_differs`,
  no_header (GU1 without the flag: 1 error). Order warning expected; GU3 (YAML reordered to list order) 4 errors, so
  printed order is verified. Asterisks = equal contribution, dagger / double dagger = contact lines (checked in
  text.md); no entry needed. Tobias J. vs Tobias Jan, Camille-Sophie hyphen forms matched by name. GU2 (Herkommer
  without 2) 3 errors. ok (#7 gap).
- chu2005 (4; grouped, D368): Chu above the OITDA block, Tsukuba; Yamada above the NEC block (laboratories printed
  before NEC Corporation: unit), Tsukuba; Ishida and Arakawa above The University of Tokyo block with the NCRC +
  "RCAST & IIS" unit, Tokyo (ward not recorded); JP. Street numbers, prefecture and postal codes not recorded. CU1
  (Yamada on G1) 3 errors: position verified. CU2 / CU3 (NEC unit dropped / Tokyo unit truncated) 0 errors (O2,
  neutral; the batch keeps the full printed units). ok.
- xu2021e (12; printed): Swinburne Optical Sciences Centre, Hawthorn; Monash ECSE, Clayton; RMIT Engineering,
  Melbourne; WEHI Bioinformatics Division, Parkville; AU. Block 4 City University of Hong Kong Physics, "Hong Kong,
  China" printed as the place -> HK (D249; 20 committed City University of Hong Kong blocks with HK in other batches). Block 5 prints
  the institute name with a repeated two-word segment and "of CAS": org recorded as the first contiguous segment
  "Xi’an Institute of Optics and Precision Mechanics" (registry name of org_xian_institute_of_optics_and_precision_mechanics;
  maps), Xi’an, CN; XU2 (whole printed string) also passes (neutral; the recorded form is the clean registry name).
  Block 7 "INRS-Énergie, Matériaux et Télécommunications" as printed, Varennes (province not recorded), CA; block 8
  UESTC Institute of Fundamental and Frontier Sciences, Chengdu, "PR China" -> CN. Streets / postal codes not
  recorded. XU3 (Morandotti without 8) 3 errors. Thach G. / Thach Giang, Sai T. / Sai Tak, David J. Moss / David Moss
  matched by name. ok.
- obrien2009 (3; printed, arXiv): Bristol Centre for Quantum Photonics + H. H. Wills Physics Laboratory & EEE unit
  chain, Bristol, "UK" -> GB (building, street, postal code not recorded); Tokyo Department of Applied Physics and
  Quantum Phase Electronics Center + School of Engineering chain, Tokyo (ward not recorded), JP; Stanford EE and
  Ginzton Laboratory, Stanford, country "" (state and postal code only; OB1 US: 2 errors). "Jelena Vuckovic A" list
  artefact (D412) matched by name. ok.
- harris2018 (11; printed, capitals): Lightmatter, Boston; MIT, Cambridge; Elenion Technologies, New York; AFRL with
  the Information Directorate printed after it (unit), Rome; US (streets, floor, states, postal codes not recorded).
  HA1 (Englund on 1) 2 errors. Tom W. vs TOM matched. ok.
- xu2007a (5; single): Cornell ECE, Ithaca, country "" (state only; XA1 US: 2 errors). Michal Lipson vs list Michal F.
  Lipson matched. ok.
- chen2012b (4; single, slots from header): Caltech T. J. Watson Laboratory of Applied Physics, Pasadena, US. CN1 (no
  slots_from_header) 1 error. ok.
- jiang2018b (3; single, capitals): Zhejiang University with the centre + two laboratories chain (JI1 chain
  truncated: 2 errors), Hangzhou, CN; the campus-site name printed before the city not recorded (lit_h74 xu2013 /
  lit_h76 dai2012c form). "Daoxin Dai A" list artefact (D412) matched. ok.
- chen2014a (4; single, capitals): The Ohio State University with the laboratory + department chain joined by a dash
  (CE1 laboratory only: 2 errors, contiguity), Columbus, US. ok.
- wu2018b (8; partial, capitals): blocks 1-4 verified in both layers (SIOM, Chinese Academy of Sciences with the
  State Key Laboratory of High Field Laser Physics as unit, Shanghai; ECNU Precision Spectroscopy key laboratory,
  Shanghai; Zhejiang University key laboratory + college chain, Hangzhou; UCAS, Beijing; CN). The two last blocks are
  both printed with marker 5 (ECNU XXL laboratory, Shanghai; Shanxi University CIC of Extreme Optics, Taiyuan) and no
  block is printed with 6, in text and PDF; Ya Cheng prints 1,2,4,5,6. Recording both blocks fails (WU1: marker 5
  defined twice, 6 without a block; WU2 with 6 dropped: 1 error); recording only one of them fails (WU6: block
  carried by no author). So Ya Cheng `unreadable` with no rows and neither "5" block recorded is the only valid form
  and matches the lit_h16 sun2022 precedent (two blocks with the same marker: authors unreadable, neither block
  recorded). Marker 7 on Lin starts the contact line: `dropped_markers` contact footnote (WU4 without: 2 errors).
  Dagger = equal contribution, asterisk = correspondence (symbols). WU5 (Wu without 4) 2 errors. ok (#8 gap).
- li2017b (9; printed, capitals): NIST CNST, Gaithersburg; UMD + campus College Park, Maryland NanoCenter; NIST Time
  and Frequency Division, Boulder; University of Colorado + campus Boulder, Physics; US. Marker 5 on Qing Li starts
  the contact line: dropped (LB1 without: 2 errors). LB2 (Drake without 4) 2 errors. ok.
- hosseini2009 (5; single, slots from header): Georgia Tech ECE, Atlanta, country "" (state only; HO2 US: 2 errors);
  street and postal code not recorded. HO1 (authors 1 / 2 swapped) 2 errors: header order verified. ok.
- cheben2006 (4; single): NRC Canada with the IMS unit, Ottawa, CA (street, building code, postal code, province not
  recorded). P. Cheben / D-X. Xu / S. Janz / A. Densmore matched to the list full names by initials. ok.
- subbaraman2015 (7; printed): "Omega Optics, Inc" as printed (no period; SU1 with period 0 errors, folded), Austin;
  UT Austin ECE, Austin; US (streets, building, suite, room codes, states, postal codes not recorded). SU2 (Hosseini
  without 1) 2 errors. David Kwong vs list David N. Kwong matched. ok.
- lu2013 (2; single): Stanford Ginzton Laboratory, Stanford, US. "Jelena Vuckovic A" (D412) matched. ok.
- liu2019d (11; printed, "1." style): HIT (Shenzhen) with the parenthesized campus kept in the org (D301 rule for
  parenthesized places) and the state key laboratory + MIIT key lab chain, Shenzhen; Shanxi University CIC of
  Extreme Optics, Taiyuan; SJTU state key laboratory, Shanghai; CN. Shuai Wang's 1 is printed inline in both layers
  (no superscript markup): recorded ["1"] (LZ2 with []: 3 errors). LZ1 (Xiao without 2) 2 errors. ok.
- cheng2018a (4; single, capitals): Columbia Lightwave Research Laboratory + EE chain, New York (split across two
  lines), US. K. Bergman list form vs KEREN BERGMAN matched. ok.
- dahlem2010 (6; printed, slots from header): MIT RLE, Cambridge, US; block 2 "Currently with" + the department +
  University of Canterbury, Christchurch, NZ, `role: present_address` (DA1 role affiliation: 2 errors). The unit keeps
  the printed article "the Department of Electrical and Computer Engineering": required by the checker (DA2 without
  the article: 4 errors, the block's first field must follow the cue) and committed in lit_h09, lit_h49, lit_h67 and
  lit_h69 present-address blocks. Postal bag and postal code not recorded. DA3 (Holzwarth without 2) 3 errors; DA4
  (no slots_from_header) 1 error. ok.
- bogaerts2004 (10; grouped, D368): authors 1-8 above "Ghent University - IMEC" with the INTEC unit, Gent; Wiaux and
  Beckx above "IMEC vzw." with the Silicon Process Technology Division, Leuven; "BELGIUM" -> BE. Both orgs kept as
  printed and both map (not in unmapped_orgs.csv; "IMEC vzw" committed 3 times without the period, BO2 0 errors,
  folded). BO1 (Wiaux on G1) 2 errors: position verified. BO3 (org "Ghent University") 0 errors (O2, neutral; the
  batch keeps the printed joint name, 7 committed blocks in other batches). V. Wiaux vs list Vincent I. Wiaux matched. ok.
- liao2005 (8; grouped, D368): authors 1-5 above Intel Corporation, Santa Clara, country "" (state and postal code
  only; LA1 US: 2 errors); Rubin above Intel Corporation, Jerusalem, IL (technology-park site name not recorded);
  Keil and Franck above "Intel Copenhagen", Skovlunde (printed city; LA3 Copenhagen 0 errors only through the
  city-inside-org gap), DK. LA2 (Keil on G2) 2 errors. Dean Samara-Rubio / Michael Morse / T. Franck list forms matched.
  ok.
- vos2007 (5; printed, slots from header): "Ghent University – IMEC" (en dash as printed; VO3 hyphen 0 errors,
  folded) with the Photonics Research Group + Dept. of Information Technology chain, Gent; Ghent University Polymer
  Chemistry and Biomaterials Research Group, Gent; BE (streets, building code, postal codes not recorded). VO1 (no
  slots_from_header) 1 error; VO2 (Bartolozzi on 1) 2 errors. ok.

## Extractor calls (verified)

1. wu2018b `partial`: two blocks printed with marker 5, none with 6, in text and PDF; Ya Cheng (1,2,4,5,6)
   `unreadable`, no rows; the two "5" blocks carried by no other author and not recorded; marker 7 on Lin dropped as a
   contact footnote. Confirmed (WU1, WU2, WU4, WU6; lit_h16 sun2022 precedent).
2. guo2018 `author_list_differs`: Wenle Weng (list slot 7) not printed in the header; printed order differs from the
   list (Herkommer first, Guo third). Confirmed (GU1, GU3; order warning expected).
3. `slots_from_header` on chen2012b, hosseini2009, dahlem2010, vos2007: exactly the 4 papers with `n_authors_meta` 0;
   YAML in printed order. Confirmed (CN1, DA4, VO1, HO1).
4. Grouped layout (D368) for chu2005, bogaerts2004, liao2005: every group printed directly above its own block, one
   block per printed org. Confirmed (CU1, BO1, LA2).
5. dahlem2010 block 2 present address ("Currently with" cue, University of Canterbury, Christchurch, NZ). Confirmed
   (DA1; article in the unit required, DA2).
6. xu2021e block 5 first contiguous segment of the repeated-word institute name; block 4 "Hong Kong, China" -> HK.
   Confirmed (D249 wording and 20 committed HK blocks; XU1 CN and XU2 whole string pass too, O2).
7. "Omega Optics, Inc" and "IMEC vzw." kept as printed. Confirmed (SU1, BO2 neutral; both as printed).
8. li2017b marker 5 dropped as a contact footnote (the contact line starts with 5). Confirmed (LB1).
9. Empty countries for blocks that print only a state (obrien2009 #3, xu2007a, hosseini2009, liao2005 G1): confirmed
   (OB1, XA1, HO2, LA1).
10. No street, building, postal code, P.O. box or e-mail text anywhere in the batch, notes included: confirmed.

## Fixes (exact YAML edits)

None. No slot, marker, block field, role, locator or note is wrong or imprecise; `headers.yaml` stays as stamped
(sha256 bfc0a1b8...), no re-check needed.

## Observations (no YAML change)

- O1 Checker gap (new): WU3 (Ya Cheng readable with `markers: ["1", "2", "4"]`, the "5" blocks not recorded) passes
  with 0 errors and would derive 3 rows, although the printed run is 1,2,4,5,6. Numeric markers that no recorded
  block defines are apparently skipped like symbol marks, so an author whose printed digits point to unrecorded or
  missing blocks is not forced to `unreadable`. The batch handles it correctly by hand; worth a checker rule (a
  printed numeric / letter marker with no block and no `dropped_markers` entry is an error) plus a test.
- O2 Known neutral passes reconfirmed: a printed alternative country passes when its name is printed (XU1 CN vs HK;
  D249 enforced by review); a whole printed name or a prefix of a joint name passes as org (XU2, BO3); a city inside
  the org name or a province passes as locality (LA3, XU4); for grouped blocks whose org is printed after the unit, a
  dropped or truncated unit passes (CU2, CU3); punctuation and dash variants fold (SU1, BO2, VO3).
- O3 GU4: an explicit `slot: 7` sending Hairun Guo to the unprinted Wenle Weng passes with a warning only (known
  explicit-slot gap, lit_h74 TR2 / lit_h76 GU2).
- O4 guo2018 #7: the preprint header omits an author that the cache's author list has (likely a later version's
  list); not a D412 artefact. No action unless the source version is changed.

## Lists for the coordinator

- D412 list: "Jelena Vuckovic A" (obrien2009 #3, lu2013 #2) and "Daoxin Dai A" (jiang2018b #3), already on the
  artefact list.
- Re-record list: none (wu2018b #8 stays unreadable while the source prints the duplicate marker).
- Org round (12 unmapped strings, 23 rows): Air Force Research Laboratory (Information Directorate unit); Carnegie
  Mellon University; INRS-Énergie, Matériaux et Télécommunications (committed INRS forms: INRS-EMT, Institut National
  de la Recherche Scientifique (INRS-EMT)); Intel Copenhagen (Intel site name, candidate alias of the Intel org);
  Monash University; Omega Optics, Inc; Optoelectronic Industry and Technology Development Association (OITDA); RMIT
  University; Technische Universität München (TUM); The Ohio State University; University of Canterbury; Walter &
  Eliza Hall Institute of Medical Research.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE / BASE_W | none | 0 errors, 1 warning, 168 rows, 12 unmapped; derived files identical | batch as written |
| WU1 / WU2 | wu2018b both "5" blocks + Ya Cheng 1,2,4,5,6 / same with 6 dropped | 2 / 1 errors | duplicate marker unresolvable |
| WU3 | Ya Cheng readable with 1,2,4 | 0 errors (171 rows) | checker gap O1; the batch is correct |
| WU4 / WU5 / WU6 | Lin without dropped 7 / Wu without 4 / one "5" block recorded | 2 / 2 / 1 errors | contact drop, markers, unused block verified |
| GU1 / GU2 / GU3 / GU4 | guo2018 no flag / Herkommer without 2 / list order / Guo slot 7 | 1 / 3 / 4 / 0 (+1 warning) errors | flag, markers, printed order verified; O3 |
| CU1 / CU2 / CU3 | chu2005 Yamada on G1 / NEC unit dropped / Tokyo unit truncated | 3 / 0 / 0 errors | position verified / O2 neutral |
| BO1 / BO2 / BO3 | bogaerts2004 Wiaux on G1 / "IMEC vzw" / "Ghent University" | 2 / 0 / 0 errors | position verified / folded / O2 |
| LA1 / LA2 / LA3 | liao2005 G1 country US / Keil on G2 / Copenhagen | 2 / 2 / 0 errors | country not printed / position / O2 |
| CN1 / VO1 / DA4 | no slots_from_header (chen2012b / vos2007 / dahlem2010) | 1 / 1 / 1 errors | D352 flag required |
| HO1 / HO2 | hosseini2009 authors 1-2 swapped / country US | 2 / 2 errors | header order / country not printed |
| VO2 / VO3 | vos2007 Bartolozzi on 1 / hyphen for en dash | 2 / 0 errors | markers / folded |
| DA1 / DA2 / DA3 | dahlem2010 role affiliation / unit without "the" / Holzwarth without 2 | 2 / 4 / 3 errors | cue, article, marker verified |
| XU1 / XU2 / XU3 / XU4 | xu2021e HK -> CN / whole block-5 string / Morandotti without 8 / locality Québec | 0 / 0 / 3 / 0 errors | O2 / O2 / verified / O2 |
| SU1 / SU2 | "Omega Optics, Inc." / Hosseini without 1 | 0 / 2 errors | folded / verified |
| LB1 / LB2 | li2017b no dropped 5 / Drake without 4 | 2 / 2 errors | contact drop / markers |
| LU1 / LU2 | lu2019b Qing Li without 3 / Srinivasan 1,2 | 3 / 3 errors | verified |
| OB1 / XA1 | country US on state-only blocks (obrien2009 #3, xu2007a) | 2 / 2 errors | country not printed |
| JI1 / CE1 | jiang2018b / chen2014a unit chains truncated | 2 / 2 errors | contiguity verified |
| LZ1 / LZ2 / HA1 | liu2019d Xiao without 2 / Shuai Wang [] / harris2018 Englund on 1 | 2 / 3 / 2 errors | verified |
