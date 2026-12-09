---
title: Fresh-context audit of the lit author-affiliation batch lit_h110 (26 papers)
date: 2026-12-09
mode: read-only on the batch (wrote only this record and scratchpad show dumps / one page render / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h110/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D426, D442, D550, D572, D659, D699, D711); D246, D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h107 audit
verdict: GO as written; 176 slots audited, 174 recorded + 2 no_header (roelkens2010a #3, namiki2010 #7, correct handling); 0 wrong slots; 0 wrong fields; 0 gaps to record; 1 optional note edit (N1); 0 privacy findings
---

# Lit header batch audit: lit_h110 (2026-12-09)

## Scope

Batch lit_h110: 26 papers. IEEE prose footnote statements for 9 (piazza2006, suhara1986, doerr2018, nagarajan2010,
roelkens2010a, yamada2006, namiki2010, li2014b, wang2022f); numbered blocks for 10 (ding2011a, reimer2016, feng2010a,
alonsoramos2010, herrerobermello2019, gilarlue2018, zhu2016, wang2015f, soares2011, burla2011); single unmarked
blocks for 7 (guzzon2011, zhu2011a, hu2017b, uematsu2014, chen2009a, lycett2013, lira2009). 8 IEEE Photonics Journal
papers carry their author line and blocks on page 2 behind a cover page (`p.2 header`). 176 slots in compare.csv, 13
papers `slots_from_header` (exactly the papers.csv rows with `n_authors_meta` 0), 187 rows. Restricted corpus: this
record names only authors, orgs, units, cities and countries; no paper text is quoted, and no contact, street,
building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h110 --corpus lit --codes <id> --pdf`
  (all 26), plus `--pages 2` for the 8 cover-page papers; output in the session scratchpad `h110_audit/show/` only.
  Page 1 of suhara1986 rendered with pdftoppm (110 dpi) and looked at (author line lost in both text layers); the
  footnote areas of roelkens2010a and namiki2010 rendered (200 dpi) to confirm the misprinted subject names, then
  deleted from the scratchpad (they carry contact lines).
- Contact-line markers (masked in `show`): only the first characters of each asterisk line on page 1 of `text.md`
  printed (guzzon2011, ding2011a, zhu2011a, lira2009, burla2011, alonsoramos2010, feng2010a, gilarlue2018): every
  asterisk opens a contact / corresponding-author line and is carried by an author, so "asterisk marks the
  corresponding author" in those notes is accurate (unlike lit_h107 zain2008).
- Per slot: printed name vs the `show` author list (or the header order for the 13 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subjects, also-with clauses, coverage).
- Committed batches grepped for each form question: Huazhong University of Science and Technology with the Wuhan
  National Laboratory for Optoelectronics in the unit chain (about 25 earlier blocks) vs the two-org form (3 blocks);
  Hong Kong places (CityU / CUHK: locality Hong Kong + HK 24 earlier blocks); campus forms (University of California + campus
  Santa Barbara in at least 10 batches, including no-comma prints, lit_h59 / D699); Ghent University + Interuniversity
  Microelectronics Center as `more_orgs` (3 earlier blocks); prefecture-only Ibaraki prints with locality empty
  (5 earlier notes); CSIC + Instituto de Óptica as unit (10 earlier blocks); Xi'an Institute of Optics and Precision
  Mechanics with the academy in the org name (9 earlier blocks, one with the same singular "Science" spelling);
  Oracle + unit Sun Labs / Sun labs (4 earlier); Islamic Azad University with the branch in the unit chain (1 earlier, Sarab);
  misprinted statement subject names (lit_h93 besse1996 "Melchoir", lit_h104 Melchior: unreadable author keeping the
  statement marker); "Jr." without comma (D711, 7 committed names); ETSI as an org (no earlier case).
- All 187 rows of `header_rows.csv` read by paper: roles primary 178, additional 9, present address 0; basis printed
  97, prose 67, single 23; grade A 187; locators `p.1 footnote` 67, `p.1 header` 66, `p.2 header` 54; org match name
  146, alias 23 (INRS-EMT 8, HP Labs 4, Interuniversity Microelectronics Center 4, University of Tokyo 4, the Chinese
  University of Hong Kong 2, Xi'an Institute 1), ror 6 (Institute of Microelectronics 4, National Research Council of
  Canada 2), unmapped 12 (4 strings). University of California + campus Berkeley / Davis / Santa Barbara and University
  of Maryland + campus College Park map to the campus orgs by name. `compare.csv`: 174 `recorded`, 2 `no_header`.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail domain fragments printed in
  this batch's footnotes, phone, fax, tel, street, road, avenue, boulevard, drive, highway, suite, room, hall,
  building, bldg, box, P.O., cedex, zip, s/n, each street / building / campus-site / science-park token printed in this
  batch's blocks searched by its printed spelling and not repeated here, every 3+-digit token, hyphenated postal
  digits, the Canada / UK / Belgium postal formats). Hits: type words in notes ("street address", "building") and
  the comment line, "road" inside "Broadcasting", the year 1986 and the date / "011" in the comment. No street,
  building, postal code, P.O. box or e-mail text anywhere, notes included. Districts named in notes: Shatin
  (chen2009a, D366); Falmer / Brighton (reimer2016, two places, D288).
- Probes on scratch copies (`h110_audit/tools/probe.py` + one edit file per variant in `h110_audit/edits/`; scratch
  `LIT_BASE` holding a copy of lit_h110, `RunLog` redirected to `h110_audit/logs/`). BASE: 0 errors, 0 warnings,
  derived files byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml` (sha256 091c0a14...).
  Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41, before the extractor's check (2026-12-09 00:26),
  unchanged during the audit. md5 of every repo batch file identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h110 | 26 / 26 | 176 | 174 | 2 (roelkens2010a #3, namiki2010 #7) | 0 | 0 (1 optional note, N1) | 0 |

- Papers ok 24, partial 2 (roelkens2010a, namiki2010), unreadable 0. `slots_from_header` 13; `author_list_differs`
  0; explicit slots 0; dropped-marker entries 0; prose papers 9; clause blocks 2 (yamada2006 P2, P5); unreadable
  authors 2; 4 unmapped org strings (12 rows).
- Per paper (slots / rows): piazza2006 3 / 3; guzzon2011 5 / 5; ding2011a 8 / 9; reimer2016 12 / 15; feng2010a
  11 / 11; suhara1986 2 / 2; alonsoramos2010 6 / 6; doerr2018 2 / 2; herrerobermello2019 6 / 6; zhu2011a 4 / 4;
  gilarlue2018 5 / 5; hu2017b 2 / 2; uematsu2014 4 / 4; chen2009a 2 / 2; zhu2016 6 / 6; nagarajan2010 16 / 16;
  wang2015f 11 / 11; roelkens2010a 6 / 9; yamada2006 4 / 7; lycett2013 3 / 3; namiki2010 9 / 8; lira2009 3 / 3;
  li2014b 13 / 13; soares2011 18 / 20; wang2022f 7 / 7; burla2011 8 / 8.
- Privacy findings: 0. Notes: 26 correct; 1 optional addition (N1).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (176) | 176 | 0 | 0 | 0 |
| markers (174 readable authors) | 174 | 2 unreadable (correct) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (187 rows) | 187 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 187 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (26) | 26 | 0 | 0 (N1 optional) | 0 |

## Answers to the coordinator's questions

1. roelkens2010a #3 and namiki2010 #7: the page renders confirm both misprints in the footnote subjects ("S.
   Selveraja" for S. Selvaraja; "T. Nakagotawa" for Tsuyoshi Nakatogawa). `compatible` needs an equal family token, so a readable author fails D354 in both layers
   (RO1, NA1: 2 errors each). `AuthorIn` has no subject-alias field (name, markers, dropped_markers, slot, unreadable,
   note) and `slot:` resolves only the author-list match, not the statement subject. The sanctioned form is the
   lit_h93 besse1996 / lit_h104 Melchior precedent: `unreadable: true` with the statement marker kept (D366 (8));
   dropping the marker also passes (RO2: 0 errors), so keeping it is the precedent choice, not a requirement. Correct
   handling; both slots go on the re-record list (checker gap: misprinted subject name).
2. suhara1986: the author line is lost in both text layers (OCR); the page render prints both names in capitals,
   identical to the author list (Nishihara with a membership designation). "The authors are with" covers both; the
   checker does not search the author line for prose-only authors (D354), and SU1 (Nishihara without P1) fails 5
   errors. Correct; N1 records the render check in the note (optional).
3. roelkens2010a P2: the statement prints the school only (no university anywhere in Halir's statement; text, PDF
   layer and render agree; "Telecomunicacion" and "Malaga" unaccented as printed). RO3 (org Universidad de Málaga +
   unit ETSI) fails 4 errors. Org "ETSI Telecomunicacion" as printed is the only verifiable form (never-invent rule);
   first such org in the corpus; the article "the" before it belongs to the statement (kopp2014 / nagarajan2010
   handling). Org round: unmapped; a school of Universidad de Málaga, needs a curation decision (child or alias).
4. soares2011 blocks 4 / 5: no present-address cue in either layer (marker, org, place only). SO1 (block 4 as
   present_address) fails 2 errors; SO2 (Baek without 5) fails 3. Recording them as affiliations (role additional
   for Soares and Baek) is the only rule-conformant form; never infer a move.
5. yamada2006 "Ibaraki": the NEC and OITDA blocks print only Ibaraki followed by a Tsukuba-area postal code; it is
   the prefecture (D288: locality empty), matching 5 committed notes (sato2008-type prints, D699). YA1 (locality
   Ibaraki) passes (0 errors) but is review-only; the extractor's call is the rule.
6. Hong Kong: chen2009a prints the district Shatin before Hong Kong with no other place; locality Hong Kong (D366,
   district to the note), country HK (contract: Hong Kong printed as the place). reimer2016 block 4 prints "Hong Kong,
   China": HK by the contract's "Hong Kong SAR, China" -> HK rule and the 24 committed HK blocks. CH1 (Shatin), CH2
   (chen2009a CN) and RE1 (reimer2016 CN) all pass 0 errors: CN passes in chen2009a only because the last block's
   600-character window reaches "China" in the funding text (checker gap, O2). Extractor forms correct.
7. Wuhan National Laboratory for Optoelectronics in the unit chain under HUST (ding2011a, hu2017b): the majority
   committed form (D572: the unit chain is the majority form, the two-org form gives the same org id). DI1 / HU1
   (two-org form) pass 0 errors; not required. Correct.
8. Campus calls (D301): guzzon2011 "University of California Santa Barbara" without a comma (org + campus, lit_h59
   precedent), zhu2016 College Park (blocks 1 and 2), soares2011 Davis, piazza2006 Berkeley: all map to the campus
   orgs by name. GU1 / ZH1 / SD1 / PI1 (no campus) and GU2 (campus inside org) pass 0 errors: the known review-only
   gap (lit_h107 KO1). Correct.
9. nagarajan2010 "Richard Schneider Jr.": NG1 (with the printed comma) fails 1 error (punctuation in a name);
   D711 precedent. Correct. hu2017b "Xiao Hu" vs list "Xiao Ying Hu": auto-matched by `compatible` (same first given
   token and family name); HB1 (`slot: 0` + `author_list_differs`) fails D302. Correct as written; goes on the D426
   review list (same type as D572 jin2024 #1 Xin Min Jin / Xin Jin, ren2025 #2). IEEE Photonics Journal `p.2 header`
   (8 papers, 54 rows): HE1 (one herrerobermello2019 block without the locator) fails 12 errors; the locator is
   required (D366 (6)). Correct.

## Per-paper findings

- piazza2006 (3; prose, slots from header): P1 University of Pennsylvania, Department of Electrical and Systems
  Engineering, Philadelphia, US (org hyphenated across the line); P2 University of California + campus Berkeley,
  Department of Mechanical Engineering, Berkeley, US. "Albert P. (Al) Pisano" as printed (statement "A. P. Pisano").
  ok.
- guzzon2011 (5; single, slots from header): University of California + campus Santa Barbara (no comma), Department
  of Electrical and Computer Engineering, Santa Barbara, US; state and postal code not recorded. ok.
- ding2011a (8; printed, slots from header): 1 HUST with the Wuhan National Laboratory and the School of
  Optoelectronics Science and Engineering as unit chain, Wuhan, CN (province Hubei in the note); 2 Technical University
  of Denmark, Department of Photonics Engineering, Kgs. Lyngby (as printed), DK. Ding 1,2; Huang 1 plus asterisk.
  ok.
- reimer2016 (12; printed): 1 INRS-EMT, Varennes, CA; 2 University of Sussex, Department of Physics and Astronomy,
  Falmer (first printed place; Brighton in the note), GB; 3 Xi'an Institute of Optics and Precision Mechanics, Chinese
  Academy of Science (singular as printed) with the state key laboratory as unit, Xi'an, CN; 4 City University of Hong
  Kong, Department of Physics and Material Science, Hong Kong, HK; 5 Yale University, New Haven, US; 6 Heriot-Watt
  University, Edinburgh, GB; 7 RMIT University, Melbourne, AU; 8 UESTC, Institute of Fundamental and Frontier
  Sciences, Chengdu, CN. Dagger (equal contribution), asterisk and plus sign (contact lines) are symbols, no entry.
  List "Tudor Wyatt Johnston" / printed Tudor Johnston and "David Moss" / David J. Moss auto-matched (dropped
  middle). ok.
- feng2010a (11; printed): 1 Kotura Inc., Monterey Park, US; 2 Oracle + unit Sun Labs, San Diego, US (committed
  form). ok.
- suhara1986 (2; prose): "The authors are with" Osaka University, Department of Electronics, Faculty of Engineering,
  Suita (prefecture Osaka in the note), JP. Names from the author list, confirmed on the render (question 2). ok;
  optional N1.
- alonsoramos2010 (6; printed, slots from header): 1 Universidad de Málaga, unit Departamento Ingeniería de
  Comunicaciones (no "de", as printed), ETSI Telecomunicación, Málaga, ES; 2 National Research Council of Canada,
  Institute for Microstructural Sciences, Ottawa, CA. AL1 (unit ETSI only) 2 errors: the unit chain must start at the
  department. ok.
- doerr2018 (2; prose): "The authors are with" Acacia Communications, Inc., Holmdel, US; capitals as printed. ok.
- herrerobermello2019 (6; printed, p.2 header): 1 CSIC + unit Instituto de Óptica, Madrid, ES ("España"); 2
  Universidad de Málaga with the department and ETSI Telecomunicación (printed after the org), Málaga, ES (campus-site
  name before the city not recorded, named by type only); 3 National Research Council of Canada, Ottawa, CA. List
  hyphen variants (U+2010) and Aitor Villafranca Velasco / printed Aitor V. Velasco auto-matched. ok.
- zhu2011a (4; single, slots from header): Institute of Microelectronics, Singapore, SG; A*STAR parent with its
  expansion not copied (contract parent rule, 36+ committed blocks). ok.
- gilarlue2018 (5; printed, slots from header): a Urmia University, Department of Electrical Engineering, Urmia, IR
  (unmapped); b / c Islamic Azad University with the department and the Azarshahr / Tabriz Branch as unit chain,
  Azarshahr / Tabriz, IR (lit Sarab precedent). Letter markers glued in the text layer, superscripts in the PDF layer.
  ok.
- hu2017b (2; single, p.2 header): HUST with the Wuhan National Laboratory and the School of Optical and Electronic
  Information as unit chain, Wuhan, CN. Xiao Hu / list Xiao Ying Hu (question 9). ok.
- uematsu2014 (4; single, p.2 header, slots from header): Hokkaido University, Graduate School of Information Science
  and Technology, Sapporo, JP. ok.
- chen2009a (2; single, p.2 header): The Chinese University of Hong Kong (article as printed), Department of
  Electronic Engineering, Hong Kong, HK; Shatin in the note. ok.
- zhu2016 (6; printed, p.2 header): 1 / 2 University of Maryland + campus College Park with two distinct units,
  College Park, US; 3 The University of Sydney with the institute, the labs and the School of Physics as unit chain,
  Sydney, AU. Pradip R. Gatkine / printed Pradip Gatkine, M. Dagenais / Mario Dagenais auto-matched. ok.
- nagarajan2010 (16; prose, slots from header): "The authors are with" Infinera Corporation, Sunnyvale, US; street,
  state and postal code not recorded. ok.
- wang2015f (11; printed, p.2 header): 1 University of British Columbia, Department of Electrical and Computer
  Engineering, Vancouver, CA; 2 University of Washington, Department of Electrical Engineering, Seattle, US; 3
  Université Laval, Department of Electrical and Computer Engineering, Québec, CA; 4 Lumerical Solutions, Vancouver,
  CA. Richard J. Bojko / printed Richard Bojko auto-matched. ok.
- roelkens2010a (6; prose, partial): P1 Ghent University + more_orgs Interuniversity Microelectronics Center (slash
  join), unit Photonics Research Group, Gent (as printed), BE; P2 ETSI Telecomunicacion, Malaga, ES (question 3).
  Author 3 unreadable with P1 (question 1). Abbreviated statement subjects verified. Correct handling.
- yamada2006 (4; prose): P1 NEC Corporation, Fundamental and Environmental Research Laboratories, locality "", JP +
  clause P2 OITDA, locality "", JP (Yamada; additional); P3 OITDA, locality "", JP (Chu, separate statement, own
  block); P4 University of Tokyo with the Nanoelectronics Collaborative Research Center and the Institute of Industrial
  Science as unit chain, Tokyo, JP + clause P5 University of Tokyo, Research Center for Advanced Science and
  Technology, Tokyo, JP (Ishida, Arakawa). ok.
- lycett2013 (3; single, p.2 header, slots from header): Photon Design, Oxford, GB ("U.K."). ok.
- namiki2010 (9; prose, slots from header, partial): P1 National Institute of Advanced Industrial Science and
  Technology, Network Photonics Research Center, Tsukuba, JP (six authors); P2 Japan Broadcasting Corporation, Science
  and Technology Research Laboratories, Tokyo, JP (unmapped). Author 7 unreadable with P2 (question 1). Correct
  handling.
- lira2009 (3; single): Cornell University, School of Electrical and Computer Engineering, Ithaca, US ("U.S.A."
  printed, unlike the lit_h107 Cornell blocks). Michal F. Lipson / printed Michal Lipson auto-matched. ok.
- li2014b (13; prose, slots from header): P1 Texas A&M University, Analog and Mixed-Signal Center, College Station, US
  (six authors); P2 Oregon State University, School of Electrical Engineering and Computer Science, Corvallis, US
  (three); P3 HP Labs, Palo Alto, US (four). Subjects verified (C.-H. Chen, E. Z. Tabasy). ok.
- soares2011 (18; printed, p.2 header, slots from header): 1 University of California + campus Davis, Department of
  Electrical and Computer Engineering, Davis, US; 2 KTH Royal Institute of Technology, Department of Microelectronics
  and Information Technology, Kista, SE; 3 Multiplex, Inc., South Plainfield, US (unmapped); 4 Fraunhofer Heinrich
  Hertz Institute, Berlin, DE; 5 Samsung Electronics, Hwasung-City (as printed, D366), KR ("Korea"). Semicolon-
  separated runs (Soares 1;4, Baek 1;5) and spaced markers (Cheung, Patel) verified (question 4). ok.
- wang2022f (7; prose): P1 Eindhoven University of Technology, IPI-ECO Research Institute, Eindhoven, NL; P2 VTT
  Technical Research Centre of Finland Ltd. + unit Micronova, Espoo, FI (O1); P3 Infinera, Munich, DE. Author line
  split by identifier icons; Netsanet M. Tessema / printed Netsanet Tessema auto-matched. ok.
- burla2011 (8; printed, slots from header): 1 University of Twente with the Telecommunication Engineering Group and
  the faculty as unit chain, Enschede, NL; 2 LioniX BV, Enschede, NL. ok.

## Fixes

No required fix. Optional note edit (applied on a scratch copy: 0 errors, 0 warnings; `header_rows.csv`,
`compare.csv` and `unmapped_orgs.csv` byte-identical):

- N1 suhara1986 note (line 93). Replace
  `1986 scan, OCR text; the author line is not present in either text layer, so the names follow the author list`
  with
  `1986 scan, OCR text; the author line is lost in both text layers (the page render prints both names in capitals, as in the author list), so the names follow the author list`

## Observations (no YAML change)

- O1 wang2022f P2 "Micronova": the name of a joint VTT / Aalto micro- and nanofabrication centre and also of the
  building that houses it; recorded as a unit (first in the corpus). The checker also accepts it as `skip_prefix`
  (WA2: 0 errors; removing it without a skip fails 4 errors, WA1). Kept as unit here; the coordinator may rule it a
  site name (then `skip_prefix: "Micronova"` and no unit; rows unchanged).
- O2 The country check for the last block uses a 600-character window, so chen2009a accepts CN from "China" printed in
  the funding text (CH2). Checker gap for the owner list; the batch value HK is right.
- O3 Misprinted statement subject names (roelkens2010a "Selveraja", namiki2010 "Nakagotawa"; earlier besse1996,
  lit_h104) have no recording route; a per-block subject-spelling field verified against the printed subject would
  make these authors readable. Owner list.
- O4 Known review-only alternatives reconfirmed: campus omission (GU1, ZH1, SD1, PI1), WNLO two-org form (DI1, HU1),
  locality Shatin (CH1), locality Ibaraki (YA1), CityU country CN (RE1).

## Lists for the coordinator

- Re-record list: roelkens2010a #3 (S. Selvaraja, P1), namiki2010 #7 (Tsuyoshi Nakatogawa, P2), after O3.
- D426 review list: hu2017b #1 (list Xiao Ying Hu, printed Xiao Hu).
- Org round (4 unmapped strings, 12 rows): ETSI Telecomunicacion (Malaga, ES; school of Universidad de Málaga, needs
  a curation decision), Japan Broadcasting Corporation + Science and Technology Research Laboratories (Tokyo, JP; cf.
  the D711 NHK string), Multiplex, Inc. (South Plainfield, US), Urmia University (Urmia, IR).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived files byte-identical | batch as written |
| RO1 / RO2 / RO3 | roelkens2010a Selvaraja readable / unreadable without P1 / P2 as Universidad de Málaga + unit ETSI | 2 / 0 / 4 errors | unreadable required, marker optional; university not printed |
| NA1 | namiki2010 Nakatogawa readable | 2 errors | unreadable required |
| SU1 | suhara1986 Nishihara without P1 | 5 errors | "The authors" statement verified |
| SO1 / SO2 | soares2011 block 4 as present address / Baek without 5 | 2 / 3 errors | no cue; marker run verified |
| NG1 | nagarajan2010 name with the printed comma before Jr. | 1 error | comma-free form required |
| HB1 | hu2017b Xiao Hu as slot 0 + author_list_differs | 1 error (D302) | auto-match stands; review list |
| HE1 | herrerobermello2019 block 3 without the p.2 locator | 12 errors | cover-page locator required |
| AL1 | alonsoramos2010 block 1 unit ETSI only | 2 errors | unit chain starts at the department |
| YA1 | yamada2006 P1 locality Ibaraki | 0 errors | review-only; prefecture -> empty is the rule |
| CH1 / CH2 / RE1 | chen2009a locality Shatin / chen2009a CN / reimer2016 block 4 CN | 0 errors each | review-only; CH2 window gap (O2) |
| DI1 / HU1 | WNLO as org + HUST in more_orgs (ding2011a / hu2017b) | 0 errors each | alternative form; majority form kept |
| GU1 / GU2 / ZH1 / PI1 / SD1 | no campus (UCSB / UMD / Berkeley / Davis) / UCSB campus inside org | 0 errors each | review-only; D301 form kept |
| RM1 | reimer2016 block 2 locality Brighton | 0 errors | review-only; first printed place is the rule |
| WA1 / WA2 | wang2022f Micronova removed / as skip_prefix | 4 / 0 errors | O1 |
| N1 | suhara1986 note edit | 0 errors, 0 warnings; derived files byte-identical | optional edit safe |

## Verdict

GO as written; N1 optional. Calls confirmed: roelkens2010a #3 and namiki2010 #7 unreadable with the statement marker
kept (besse1996 precedent); suhara1986 names from the list (render agrees); roelkens2010a P2 org ETSI
Telecomunicacion as printed; soares2011 blocks 4 / 5 as affiliations; yamada2006 Ibaraki prefecture with locality
empty; chen2009a and reimer2016 block 4 locality Hong Kong / HK; WNLO in the HUST unit chain; campus Santa Barbara /
College Park / Davis / Berkeley; "Richard Schneider Jr."; hu2017b auto-match (review list); 8 `p.2 header` papers;
all fields and notes free of street, building, postal, box and contact text.
