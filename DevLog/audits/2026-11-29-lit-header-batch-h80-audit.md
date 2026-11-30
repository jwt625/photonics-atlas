---
title: Fresh-context audit of the lit author-affiliation batch lit_h80 (27 papers)
date: 2026-11-29
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h80/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts; DevLog-011 D352, D366, D369, D426, D756; D249, D285, D286d, D287, D288, D301 from DevLog-008; format from the lit_h78 audit
verdict: GO after F1 (one note count; no slot, marker, block, role or locator change); 258 list slots audited, 250 recorded + 8 no_header (chang2018d unreadable) + 22 header-only names (slot 0); 0 wrong rows; 0 imprecise rows; 1 imprecise note
---

# Lit header batch audit: lit_h80 (2026-11-29)

## Scope

Batch lit_h80: 27 papers (Optics Express / OSA numbered or single blocks 13, Optica / OSA capitals bylines 4
(chang2018d, krasnokutska2018, lu2017a, gatkine2017), arXiv preprints 4 (arrazola2021, fandino2016, stone2018,
karpov2016), cover-page papers 2 (agrell2016 J. Opt. roadmap, estevez2011 repository accepted manuscript), end-of-article
blocks 1 (yang2022a, Nature Communications), others 3 (wu2021a, silverstone2013, puttnam2021)); 258 list / header slots
(compare.csv) plus 22 printed authors beyond the cached list (arrazola2021 9, yang2022a 13, slot 0); 7 papers
`slots_from_header`; 270 rows. Restricted corpus: this record names only authors, orgs, units, cities and countries;
no paper text is quoted and no contact, street, building, site, box, IP or postal text is copied (such spans are
named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h80 --corpus lit --codes <id> --pdf`
  (all 27), plus `--pages 2` for agrell2016 and estevez2011 and `--pages 9` for yang2022a; output kept in the session
  scratchpad `h80_audit/show/` only. `show` wrote nothing under `logs/`; all probe logs went to the scratchpad.
- Footnote targets checked in `text.md` without copying contact text: wang2015b (the first contact line starts with 3,
  the second with the asterisk), krasnokutska2018 (marker 2 = equal-contribution line), yang2022a (marker 13 =
  equal-contribution statement on p.9, naming exactly the nine authors that carry 13), agrell2016 (marker 18 = guest
  editor footnote on p.2).
- Per slot: printed name vs the `show` author list (or the header order for the 7 header-slot papers) and
  `compare.csv` (all 62 name-form differences read: initials, capitals, accents, dropped middle names; all
  compatible); markers in both layers; block fields (org, unit chain, campus, city, country); role; locator; notes.
  Committed batches grepped for form questions (BT at Martlesham Heath, "Nokia" + unit "Bell Labs" (4 committed),
  Institute of Microelectronics / Singapore (48), University of California San Diego + La Jolla (11), University of
  Colorado campus Boulder (23), Oracle units).
- All 270 rows of `header_rows.csv` read by paper: roles primary 253, additional 17, present address 0; basis printed
  238, single 32; grade A 270; locators `p.1 header` 209, `p.2 header` 25 (agrell2016 19, estevez2011 6), `p.9
  affiliations` 36 (yang2022a). `compare.csv`: 250 `recorded`, 8 `no_header` (chang2018d); `order_differs` false on
  every row. Slot-0 authors derive no rows by design (they go to the coordinator's extra-authors list).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, www, e-mail / phone / fax words,
  IP address and the agrell2016 cover stamp's digits, 3+-digit numbers, street, road, avenue, drive, suite,
  building, room, floor, box, cedex, postal, park, address, website, US state / Australian state / Canadian province
  abbreviations, and every street, building, site, ward and postal token printed in this batch's blocks, searched by
  its printed spelling and not repeated here). Hits: years in paper ids, decision ids in notes (D285, D287, D352,
  D369, D426, D756) and the sha256 in the stamp; type words in notes ("street address(es)", "postal codes",
  "website", "site names", "internal codes"); "road" only inside "roadmap"; "Park" only inside the cities College Park
  and Monterey Park; place names Barcelona, Tokyo, Ipswich, Marousi in notes (second printed places, D288). The
  agrell2016 download stamp (page 1, with an IP address) is not copied anywhere. No contact, URL, postal code, street,
  building, site, box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h80_audit/probes/probe.py` + `variants.py`, scratch `LIT_BASE`, `RunLog` redirected; 43
  runs: 40 variants (one, AG4, not unique and replaced by GA1), the base dry and write runs, and the F1 write run).
  Batch as written: 0 errors, 3 warnings (the three explicit slots); scratch write-run derived files byte-identical
  to the stamped `header_rows.csv`, `compare.csv`, `unmapped_orgs.csv`, `check_stamp.txt`. md5 of every repo batch
  file identical before and after the audit; `check_stamp.txt` matches `headers.yaml` (sha256 671ac1e9...).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | imprecise | wrong |
|---|---|---|---|---|---|---|
| lit_h80 | 27 / 27 | 258 (+22 header-only) | 250 (+22) | 8 | 0 | 0 |

- Papers ok 26, partial 0, unreadable 1 (chang2018d); `slots_from_header` 7 (exactly the papers.csv rows with
  `n_authors_meta` 0: agrell2016, orcutt2012, li2012a, hosseini2010, yuan2012, tan2011, fang2010a); `author_list_differs`
  2 (arrazola2021, yang2022a); explicit slots 3 (silverstone2013 #13, khilo2010 #4, yang2022a #30); order warnings 0;
  present addresses 0; dropped markers 14 author entries on 4 papers (agrell2016 18 on 2 authors, guest editor;
  wang2015b 3 on 1, contact footnote; krasnokutska2018 2 on 2, equal contribution; yang2022a 13 on 9, equal
  contribution); 11 unmapped org strings (48 rows).
- Gap slots (8): chang2018d #1-#8 (author line prints no affiliation markers; two marked blocks).
- Per paper (list slots / rows): arrazola2021 30 / 30 (+9 header-only); wu2021a 6 / 7; dong2009 12 / 12; dong2010b
  11 / 11; estevez2011 3 / 6; silverstone2013 15 / 15; agrell2016 19 / 19; karpov2016 8 / 8; puttnam2021 3 / 3;
  orcutt2012 14 / 15; chang2018d 8 / 0; wang2015b 8 / 8; li2012a 11 / 11; bauters2013a 7 / 7; fandino2016 4 / 5;
  hosseini2010 5 / 5; krasnokutska2018 4 / 4; stone2018 7 / 11; khilo2010 4 / 4; dangel2015 9 / 9; yuan2012 7 / 8;
  lu2017a 8 / 9; yang2022a 30 / 36 (+13 header-only); tan2011 12 / 12; gatkine2017 5 / 6; miller2012 1 / 1; fang2010a
  7 / 8.
- Privacy findings: 0. Notes: 26 correct, 1 imprecise (agrell2016 author count, F1).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (258 + 22) | 250 + 22 | 8 (chang2018d) | 0 | 0 |
| markers (printed / single, 272 authors) | 272 | 0 | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / campus / locality / country) (270 rows) | 270 | 0 | 0 | 0 |
| roles (primary / additional) | 270 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (27) | 26 | 0 | 1 (agrell2016) | 0 |

## Per-paper findings

- arrazola2021 (30 + 9; printed, arXiv): Xanadu, Toronto, CA; NIST, Boulder, US (province, state, postal code not
  recorded). The header prints 39 names in one marked run; the cached list holds the first 30 (through M. Schuld);
  printed 31-39 (D. Su ... Y. Zhang) are slot 0 with `author_list_differs` (AR1 flag removed: 1 error; AR2 D. Su
  without slot 0: 1 error). Gerrits, Lita, Nam on 2 in both layers (AR3: 2 errors). "L. Neuhaus" vs list Leonhard
  Neuhaus matched by initial. Detached accents (Brádler, Száva) written as intended (D282). ok.
- wu2021a (6; printed): University of Washington ECE and Physics, Seattle; University of Maryland + campus College Park,
  Materials Science and Engineering, College Park; US. Mo Li 1,3 (WU1 without 3: block 3 unused, 1 error). ok.
- dong2009 (12; printed): Kotura Inc., Monterey Park; Sun Microsystems with the Physical Sciences Center printed after
  it (unit), San Diego; "U.S.A." -> US. Street, states, postal codes not recorded. Wei Qian vs list Wei Ping Qian
  matched. DO1 (Guoliang Li on 1) 2 errors. ok.
- dong2010b (11; printed): Kotura Inc., Monterey Park; "Sun Labs, Oracle" as unit + org, San Diego; US (streets not
  recorded; 2 committed "Sun Labs" units). ok.
- estevez2011 (3; single, cover): page 1 is a repository cover; the author line and the one unmarked block are on page
  2; locator `p.2 header` required (ES1 without: 8 errors, the cover's citation line is not the byline). Block:
  Nanobiosensors and Bioanalytical Applications Group (unit), Research Center on Nanoscience and Nanotechnology (CSIC)
  + CIBER-BBN joined by an ampersand (org + more_orgs), Bellaterra, ES. The campus site name before Bellaterra and the
  postal code are not recorded; Barcelona after Bellaterra goes to the note (D288; ES2 Barcelona passes, neutral O2).
  Asterisk on Lechuga = contact line. ES3 (more_orgs dropped) 0 errors (neutral; the batch keeps the printed second
  org). ok.
- silverstone2013 (15; printed): Bristol Centre for Quantum Photonics + H. H. Wills Physics Laboratory & EEE chain,
  Bristol, "UK" -> GB (building, street, postal code not recorded); Toshiba Corporation Corporate Research &
  Development Center, Kawasaki (street and ward not recorded), JP; Stanford E. L. Ginzton Laboratory, Stanford, US;
  Glasgow School of Engineering, Glasgow, GB; TU Delft Kavli Institute of Nanoscience, Delft, "The Netherlands" -> NL.
  Asterisks on Silverstone and Bonneau = equal contribution (symbol). J. G. Rarity vs list John Rarity: initials
  agree, list lacks the middle initial, distinctive family name -> `slot: 13` (D369 / D287; SI1 without: 2 errors).
  ok.
- agrell2016 (19; printed, cover, slots from header): page 1 is a publisher cover with a download stamp (not copied);
  the byline and blocks 1-17 are on page 2, locator `p.2 header` on every block (AG2 block 1 without: the search
  starts on the cover and Agrell's markers fail, 2 errors). The byline prints 19 names, not 18 (F1). Blocks verified
  in both layers: Chalmers Signals and Systems, and Photonics Laboratory + Microtechnology and Nanoscience chain,
  Gothenburg, SE; "Bell Labs, Nokia" unit + org, Holmdel, US (AG9 "Nokia Bell Labs": 2 errors, not printed so);
  Southampton ORC + faculty chain, Southampton, GB; TU Dortmund, Dortmund, DE; Ciena Corporation, Ottawa, CA; Fraunhofer
  HHI Department of Photonic Networks and Systems, Berlin, DE; Cambridge Electrical Engineering Division + Engineering
  Department, Cambridge, GB; Sydney CUDOS + IPOS + School of Physics chain, locality "" (state only), AU; Scuola
  Superiore Sant'Anna TeCIP Institute, Pisa, IT; Toronto ECE, Toronto, CA; British Telecom, Martlesham Heath (site
  codes and site names before it not recorded; Ipswich after it to the note; committed precedent BT Laboratories,
  Martlesham Heath), GB; UPC (printed without accents) Signal Theory and Communications Department, Barcelona, ES;
  Athens Information Technology Center, Athens (Marousi after it to the note), GR; University of California + campus
  Santa Barbara ECE, US; Virginia Charles L. Brown ECE, Charlottesville, US; Geneva Group of Applied Physics, Geneva,
  CH. Bowers and Srinivasan both 15 (AG7: 2 errors). Marker 18 on Agrell and Karlsson points to the guest-editor
  footnote: `dropped_markers` (AG3 without: 2 errors). The 17 roadmap sections repeat authors with section-level
  affiliations later in the article; the page 2 header is the paper header, so not recording them is right. AG1 (no
  slots_from_header) 1 error. ok (note F1).
- karpov2016 (8; single, arXiv): EPFL (accented, acronym kept), Lausanne, CH; postal code not recorded. Martin Pfeiffer
  vs Martin H. P. Pfeiffer, Tobias J. vs Tobias Jan matched. Asterisk = corresponding author. ok.
- puttnam2021 (3; single, Optica): NICT, Koganei (street, postal code not recorded; Tokyo after Koganei in the note),
  JP. Ruben S. Luís vs Ruben Soares Luis matched. ok.
- orcutt2012 (14; printed, slots from header): MIT EECS, Cambridge; "University of Colorado at Boulder" recorded as org
  University of Colorado + campus Boulder (lit_h67 orcutt2011 form, D756), ECEE, Boulder; US. Urošević 1,2 (OR2: 2
  errors); OR1 (no slots_from_header) 1 error. ok.
- chang2018d (8; unreadable): capitals byline prints only the corresponding-author asterisk, no affiliation markers, in
  text and PDF; two HUST blocks (School of Optical and Electrical Information; Wuhan National Laboratory for
  Optoelectronics) printed with 1 and 2. No assignment is printed; CH1 (all on 1, Zhang 1,2) 17 errors. `unreadable`
  with no blocks is the only valid form. ok (8 gaps).
- wang2015b (8; printed): Nankai MOE key laboratory + TEDA Applied Physics Institute + School of Physics chain, Tianjin;
  Beijing National Laboratory for Condensed Matter Physics (unit) + Institute of Physics, Chinese Academy of Sciences
  (org), Beijing; CN. Marker 3 on Guoquan Zhang starts the first contact line: dropped as contact footnote (WA1
  without: 2 errors). ok.
- li2012a (11; printed, slots from header): "Oracle Labs, Oracle" unit + org, San Diego; Luxtera Inc., Carlsbad; US.
  LI1 (authors 1/2 swapped) 2 errors. ok.
- bauters2013a (7; printed): University of California + campus Santa Barbara ECE, Santa Barbara; "Aurrion, Inc.",
  Goleta (street and suite not recorded); US. John E. Bowers vs John Edward Bowers matched. ok.
- fandino2016 (4; printed, arXiv): Universitat Politècnica de València with the iTEAM Research Institute printed first
  (unit), Valencia; VLC Photonics S.L., Valencia; ES (street, postal codes and the contact text after each block not
  recorded). Detached accents written as intended. José Capmany vs J. Capmany matched. ok.
- hosseini2010 (5; single, slots from header): Georgia Tech School of ECE, Atlanta, "U.S.A." -> US (street, state,
  postal code not recorded). ok.
- krasnokutska2018 (4; printed single block with marker 1, D285): RMIT Quantum Photonics Laboratory + CQC2T + School of
  Engineering chain, Melbourne, AU (state, postal code not recorded). Marker 2 on the first two authors = equal
  contribution: dropped (KR1 without: 2 errors). KR2 (unmarked `single` form) 0 errors (neutral; D285 prefers the
  printed marker form the batch uses). ok.
- stone2018 (7; printed, arXiv): NIST "National Institute for Standards and Technology" (as printed) Time and Frequency
  Division, Boulder; University of Colorado + campus Boulder, Physics, Boulder; both blocks print a state and postal
  code but no country: country "" (ST1 US: 2 errors). The asterisk after block 1 marks a contact footnote, no author
  carries it. ok.
- khilo2010 (4; printed): MIT EECS + RLE chain, Cambridge; University of Colorado + campus Boulder ECEE, Boulder; US.
  Franz X. Kärtner vs list Franz X. Käertner (umlaut transliteration misspelling) -> `slot: 4` (D287; KH1 without: 2
  errors). Anatol Khilo vs Anatol N. Khilo matched. ok.
- dangel2015 (9; single): "IBM Research - Zurich" dash-joined as printed (D426), Rüschlikon, CH (street and postal code
  not recorded). R. Dangel, Soğancı, Weiß list forms matched. ok.
- yuan2012 (7; printed, slots from header): Mitsubishi Electric Research Laboratories, Cambridge; Notre Dame
  "Departement of Electrical Engineering" as printed (YU1 corrected spelling: 2 errors), Notre Dame; US; Mitsubishi
  Electric Corporation Advanced Technology R&D Center, Amagasaki (prefecture to the note), JP. Streets, states,
  postal codes not recorded. ok.
- lu2017a (8; printed, capitals): UBC ECE, Vancouver; Lumerical Solutions, Inc., Vancouver; CA. Jhoja 1,2. AMY LIU vs
  Amy W. K. Liu matched. ok.
- yang2022a (30 + 13; printed, end-of-article blocks): byline on page 1, the 12 blocks and the equal-contribution
  statement printed at the end of the article on page 9: locator `p.9 affiliations` on every block. Blocks verified in
  both layers: Stanford "E.L.Ginzton Laboratory" (as printed), Stanford; Harvard SEAS, Cambridge; UCF "The College of
  Optics and Photonics", Orlando; NIST Time and Frequency Division, Boulder; University of Colorado + campus Boulder,
  Physics; University of California + campus Santa Barbara ECE; Penn ESE, Philadelphia; SPINS Photonics Inc,
  Hollister; Octave Photonics, Louisville; USC ECE, Los Angeles; US; Hebrew University of Jerusalem Applied Physics
  Department, Jerusalem, IL; Corning Incorporated, Corning, US. The byline prints 43 names; the list holds the first 30;
  printed 31-43 slot 0 with `author_list_differs` (YA5 flag removed: 1 error; YA6 Logan Su without slot 0: 1 error).
  Jinhee L. Skarda vs list Jinhie Skarda (given-name misspelling, missing middle initial) -> `slot: 30` (YA1 without: 1
  error). Willner (author 38) is printed with 9 in both layers: recorded as printed (YA2 with 10: 2 errors). Marker 13 on
  the nine equal-contribution authors dropped (YA4 without on Yang: 2 errors). Carlson 4,9 (YA7: 2 errors). States not
  recorded. ok.
- tan2011 (12; printed, slots from header): University of California + campus San Diego, "Dept. of Electrical and
  Computer Engineering", La Jolla (printed city; 11 committed La Jolla blocks), US; Oracle, San Diego, US (streets,
  states, postal codes not recorded). ok.
- gatkine2017 (5; printed, capitals): University of Maryland + campus College Park, Astronomy / Joint Space-Science
  Institute / ECE, College Park, US; Sydney Institute for Astronomy + School of Physics, University of Sydney, locality
  "" (state only), AU. Website and postal codes not recorded. ok.
- miller2012 (1; single): Stanford Ginzton Laboratory, Stanford, US (street, state, postal code not recorded). ok.
- fang2010a (7; printed, slots from header): Institute of Microelectronics (parent A*STAR not copied; 48 committed
  Singapore blocks), Singapore, SG (street, site and postal code not recorded); Jilin University State Key Laboratory
  on Integrated Opto-electronics + College of Electronic Science and Engineering chain, Changchun, CN. Song 1,2. ok.

## Extractor calls (verified)

1. chang2018d `unreadable`: byline without markers, two marked HUST blocks; no assignment printed. Confirmed (CH1).
2. Explicit slots silverstone2013 J. G. Rarity #13, khilo2010 Kärtner #4, yang2022a Skarda #30: each name matches no
   list slot automatically (SI1, KH1, YA1 errors); initials agree; D287 / D369 forms. Confirmed; the 3 base warnings
   are exactly these.
3. `author_list_differs` arrazola2021 (39 printed vs 30 listed) and yang2022a (43 vs 30): in both the list is the
   first 30 printed names in order; the extra names are slot 0. Confirmed (AR1, AR2, YA5, YA6).
4. agrell2016 main header on p.2 after a publisher cover; section-level affiliations not recorded; marker 18
   guest-editor footnote dropped. Confirmed (AG2, AG3); note count wrong (F1).
5. estevez2011 p.2 header after a repository cover. Confirmed (ES1).
6. yang2022a blocks at the end of the article (p.9); Willner marker 9 recorded as printed. Confirmed (YA2).
7. Dropped markers wang2015b 3 (contact line), krasnokutska2018 2 (equal contribution), yang2022a 13 (equal
   contribution). Confirmed (WA1, KR1, YA4; targets read in text.md).
8. `slots_from_header` on the 7 papers with `n_authors_meta` 0. Confirmed (AG1, OR1).
9. Empty countries for blocks that print no country (stone2018 both blocks) and empty localities for state-only blocks
   (agrell2016 #9, gatkine2017 #4). Confirmed (ST1; GA1 see O2).
10. No street, building, postal code, P.O. box, IP address or e-mail text anywhere in the batch, notes included; the
    agrell2016 cover download stamp is not copied. Confirmed.

## Fixes (exact YAML edits)

- F1 agrell2016 note: the byline prints 19 names (Agrell ... Gisin; the YAML lists all 19), not 18. In the `note:` of
  `lit:agrell2016` replace
  `the main author line (18 names) and blocks 1-17`
  with
  `the main author line (19 names) and blocks 1-17`.
  Probe F1_W: 0 errors, 3 warnings; `header_rows.csv`, `compare.csv`, `unmapped_orgs.csv` byte-identical to the
  stamped files; only `check_stamp.txt` changes. Re-run `uv run python scripts/ofc_headers.py check lit_h80 --corpus
  lit` after the edit to restamp.

## Observations (no YAML change)

- O1 Checker gap (new): AG8, recording the guest-editor footnote as a block (org "Guest editors of the roadmap",
  marker 18 carried by Agrell and Karlsson), passes with 0 errors and would derive 2 bogus rows. The non-affiliation
  wording check (D249) covers "no longer / deceased / visiting / on leave / retired" but not "guest editor(s)" or
  similar role footnotes. Worth adding "guest editor" (and "editor") to the rejected org / unit wording, plus a test.
- O2 Known neutral passes reconfirmed: a city inside the org name passes as locality (GA1 Sydney; TA1 San Diego); a
  second printed place passes (ES2 Barcelona, PU1 Tokyo, AG5 Ipswich, AG6 Marousi); a dropped more_orgs passes (ES3);
  a printed parent appended to the org passes (FA1 "Institute of Microelectronics, A*STAR"); an empty country on a
  block that prints one passes (SI2 TU Delft ""); D285 printed single block vs unmarked `single` both pass (KR2).
- O3 YA3: removing the `p.9 affiliations` locator from yang2022a block 1 alone passes (the other blocks keep page 9 in
  the search), so a per-block locator is not verified individually; the derived row would carry `p.1 header`. The
  batch sets the locator on every block correctly.
- O4 yang2022a Willner marker 9 (Octave Photonics) is what both layers print; it may be a typesetting slip in the
  source (his other papers list USC), but D-rules record as printed; no action.

## Lists for the coordinator

- Extra-authors list (slot 0, header-only): arrazola2021 9 (printed 31-39), yang2022a 13 (printed 31-43).
- Re-record list: none (chang2018d stays unreadable while the source prints no byline markers).
- Org round (11 unmapped strings, 48 rows): Athens Information Technology Center; British Telecom; CIBER-BBN; Mitsubishi
  Electric Research Laboratories; Research Center on Nanoscience and Nanotechnology (CSIC); SPINS Photonics Inc; Sun
  Microsystems; TU Delft (candidate alias of Delft University of Technology); University of Notre Dame; VLC Photonics
  S.L.; Xanadu.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE / BASE_W | none | 0 errors, 3 warnings, 270 rows, 11 unmapped; derived files identical | batch as written |
| AG1 / AG2 / AG3 | agrell2016 no slots_from_header / block 1 without p.2 locator / Agrell without dropped 18 | 1 / 2 / 2 errors | verified |
| AG5 / AG6 | locality Ipswich / Marousi | 0 / 0 errors | O2 neutral |
| AG7 / AG9 | Srinivasan on 16 / org "Nokia Bell Labs" | 2 / 2 errors | verified |
| AG8 | marker 18 recorded as a guest-editor block | 0 errors | checker gap O1 |
| ES1 / ES2 / ES3 | estevez2011 without p.2 locator / Barcelona / no more_orgs | 8 / 0 / 0 errors | verified / O2 / O2 |
| SI1 / KH1 / YA1 | explicit slots removed (Rarity / Kärtner / Skarda) | 2 / 2 / 1 errors | slots required |
| SI2 | TU Delft country "" | 0 errors | O2 |
| YA2 / YA4 / YA7 | Willner on 10 / Yang without dropped 13 / Carlson without 9 | 2 / 2 / 2 errors | verified |
| YA3 | block 1 without p.9 locator | 0 errors | O3 |
| YA5 / YA6 | no author_list_differs / Logan Su without slot 0 | 1 / 1 errors | verified |
| AR1 / AR2 / AR3 | arrazola2021 no flag / D. Su without slot 0 / Gerrits on 1 | 1 / 1 / 2 errors | verified |
| WA1 / KR1 | wang2015b no dropped 3 / krasnokutska2018 no dropped 2 | 2 / 2 errors | verified |
| KR2 | krasnokutska2018 as unmarked single | 0 errors | O2 (D285 form kept) |
| CH1 | chang2018d recorded readable (all on 1) | 17 errors | unreadable confirmed |
| ST1 | stone2018 block 1 country US | 2 errors | country not printed |
| GA1 / TA1 / PU1 / FA1 | Sydney / San Diego / Tokyo / org with A*STAR | 0 each | O2 neutral |
| OR1 / OR2 | orcutt2012 no slots_from_header / Urošević without 2 | 1 / 2 errors | verified |
| DO1 / LI1 / WU1 / YU1 | dong2009 Guoliang Li on 1 / li2012a authors swapped / Mo Li without 3 / "Department" | 2 / 2 / 1 / 2 errors | verified |
| F1_W | F1 note edit, write run | 0 errors, 3 warnings; rows identical | fix safe |
