---
title: Fresh-context audit of the lit author-affiliation batch lit_h81 (25 papers)
date: 2026-11-30
mode: read-only on the batch (wrote only this record and scratchpad show dumps / page renders / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h81/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts; DevLog-011 D352-D354, D361, D366, D368, D369, D416, D426, D442, D565, D659, D756, D779, D809, D868 and earlier lit rulings; D249, D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h79 audit
verdict: GO with F1-F3 (one row removed, one country filled, two name strings, three note edits); 159 slots audited, 158 recorded + 1 no_header (roelkens2022 #9, correct partial handling); 1 wrong field (langrock2006 P3 country empty although USA is printed); 1 imprecise block (nehra2022 Caltech parent in more_orgs); 2 imprecise name strings (tkach1986); 3 imprecise notes (nehra2022, langrock2006, tkach1986)
---

# Lit header batch audit: lit_h81 (2026-11-30)

## Scope

Batch lit_h81: 25 papers (OSA / Optica style numbered or single blocks for 9, IEEE prose footnote statements for 6
(shoji2016, langrock2006, behroozpour2017, tkach1986, roelkens2022, chen2018b), arXiv / preprint headers for 8
(kittlaus2016, nehra2022, ma2020a, picque2019, kim2018a, siddharth2022, bonaccorso2010, pernice2012b), IEEE Photonics
Journal cover pages for 2 (ghosh2013, stadler2014), grouped layouts for 2 (ma2020a, chu2009)); 159 slots
(compare.csv), 7 papers `slots_from_header`; 187 rows. Restricted corpus: this record names only authors, orgs,
units, cities and countries; no paper text is quoted and no contact, street, building, site, postal or box text is
copied (such spans are named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h81 --corpus lit --codes <id> --pdf`
  (all 25; ghosh2013 and stadler2014 also with `--pages 2`); output kept in the session scratchpad `h81_audit/show/`
  only. Page 1 of tkach1986 and behroozpour2017 rendered with pdftoppm (scratchpad `h81_audit/render/`) and looked at.
  Footnote targets of symbol marks checked in `text.md` with contact tokens masked (siddharth2022 asterisk / dagger
  contact lines on a later page, bonaccorso2010 asterisk = electronic-address line, kim2018a asterisk = contact line).
- Per slot: printed name vs the `show` author list (or the header order for the 7 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subject names, verb, was / is now / pronoun statements, coverage).
- Committed lit batches grepped for each form question: Jet Propulsion Laboratory with Caltech (8 batches),
  "University of California at Berkeley" / "at Boulder" (lit_h67 sun2015a, keraly2013, orcutt2011 form), Lyngby
  locality forms ("Kgs. Lyngby" 12, "Kongens Lyngby" 9, "Lyngby" 7), lost author lines (no precedent for names taken
  from outside the text layers).
- All 187 rows of `header_rows.csv` read by paper: roles primary 158, additional 22, present address 7; basis printed
  91, prose 56, single 20, grouped 20; grade A 187; locators `p.1 header` 119, `p.1 footnote` 56, `p.2 header` 12;
  org match name 133, alias 43, unmapped 11. `compare.csv`: 158 `recorded`, 1 `no_header` (roelkens2022 #9);
  `order_differs` false on all 159 rows.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, 3+-digit numbers, street, road,
  avenue, drive, boulevard, lane, suite, building, batiment, room, hall, box, P.O., cedex, mail, phone, fax, postal,
  park, terrace, place, US state names and abbreviations, Japanese prefectures, and every street, building, site,
  district and postal token printed in this batch's blocks, searched by its printed spelling and not repeated here).
  Hits: the file comments; type words in notes ("street address(es)", "postal code(s)", "state(s)", "prefecture",
  "site name", "district"); "Maryland" / "Texas" / "Minnesota" only inside org names; "Monterey Park" only as the
  printed city. No contact, URL, postal code, street, building, site, box or e-mail text anywhere, notes included.
- Institutional download stamps: langrock2006, shoji2016 and tkach1986 carry a licensed-use stamp naming a university
  on page 1 (both layers; also on the renders of tkach1986 and behroozpour2017). Not recorded anywhere; langrock2006's
  Stanford University blocks come from the printed statements, not the stamp. Confirmed.
- Probes on scratch copies (`h81_audit/probes/probe.py` + `variants.py` / `variants2.py`, scratch `LIT_BASE`,
  `RunLog` redirected to `h81_audit/logs/`; 43 runs: 38 variants, the base dry run, the base write run and three fix
  write runs). Batch as written: 0 errors, 0 warnings; scratch write-run derived files byte-identical to the stamped
  `header_rows.csv`, `compare.csv`, `unmapped_orgs.csv`, `check_stamp.txt`. md5 of every repo batch file identical
  before and after the audit; `check_stamp.txt` matches `headers.yaml` (sha256 395fd1ee...). The repo `logs/` count
  rose during the audit only through other streams' files (`merge_component_staging`, `lit_merge_*`); the only
  lit_h81 check logs there are the extractor's (23:34).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | imprecise | wrong |
|---|---|---|---|---|---|---|
| lit_h81 | 25 / 25 | 159 | 154 | 1 (roelkens2022 #9) | 3 (nehra2022 #3 Caltech row; tkach1986 #1, #2 names) | 1 (langrock2006 #3 country) |

- Papers ok 24, partial 1 (roelkens2022), unreadable 0; `slots_from_header` 7 (fortier2011, langrock2006,
  pernice2012b, asobe2012, behroozpour2017, zilkie2012, chu2009: exactly the papers.csv rows with `n_authors_meta`
  0); `author_list_differs` 0; explicit slots 0; order warnings 0; present addresses 7 rows (shoji2016 P3, asobe2012
  block 2, li2017c block 2, roelkens2022 P3, P5, P7 x2); dropped markers 0; grouped papers 2; prose papers 6;
  unreadable authors 1 (roelkens2022 #9); 8 unmapped org strings (11 rows).
- Per paper (slots / rows): fortier2011 11 / 11; ghosh2013 6 / 10; jankowski2021 7 / 8; stadler2014 2 / 2;
  kittlaus2016 3 / 3; nehra2022 7 / 9; shoji2016 3 / 4; langrock2006 5 / 5; pernice2012b 4 / 4; asobe2012 3 / 4;
  ma2020a 7 / 14; picque2019 2 / 3; behroozpour2017 4 / 4; zilkie2012 14 / 14; isichenko2023a 6 / 6; zhang2019i 3 / 3;
  tkach1986 2 / 2; liu2022h 2 / 2; roelkens2022 29 / 32; kim2018a 7 / 11; siddharth2022 13 / 13; chu2009 3 / 6;
  li2017c 3 / 4; chen2018b 9 / 9; bonaccorso2010 4 / 4.
- Privacy findings: 0. Notes: 22 correct, 3 imprecise or wrong (F1 nehra2022, F2 langrock2006, F3 tkach1986).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (159) | 157 | 0 | 2 (tkach1986 #1, #2 name form, F3) | 0 |
| markers (158 readable authors) | 158 | 1 (roelkens2022 #9 unreadable) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (187 rows) | 185 | 0 | 1 (nehra2022 #3 Caltech row from more_orgs, F1) | 1 (langrock2006 #3 country "", F2) |
| roles (primary / additional / present address) | 187 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (25) | 22 | 0 | 2 (F1, F3) | 1 (F2: wrong block number and wrong "no country") |

## Per-paper findings

- fortier2011 (11; single, slots from header): NIST, Boulder, US ("USA" printed; street, state, postal code not
  recorded). Asterisks on authors 1 and 11 point to the contact line. FO1 (no flag) 1 error. ok.
- ghosh2013 (6; printed, cover page): page 1 is the IEEE Photonics Journal cover with unmarked names; page 2 prints
  the marked line (markers "1;2") and three blocks: Ghent University-IMEC PRG + department chain, Ghent, BE; Ghent
  University NB-Photonics, Ghent, BE; Tokyo Institute of Technology EEE, Tokyo, JP. Locator `p.2 header` on all
  blocks (D366 (6)); GH1 (locator dropped on block 1) 12 errors. Initials vs list full names matched. ok.
- jankowski2021 (7; printed, capitals): Stanford Ginzton Laboratory, Stanford, US; block 2 prints the org before
  the unit ("NTT Research Inc." then "Physics and Informatics Labs"), a street, Sunnyvale and a state, no country:
  country "" (JA1 US 2 errors); Harvard SEAS, Cambridge, US; Caltech EE, Pasadena, US. MARKO LONČAR with the detached
  caron (D282). Asterisks = equal contribution / contact line. ok.
- stadler2014 (2; printed, cover page): page 2 blocks University of Minnesota "Electrical and Computer Engineering"
  (no "Department" printed), Minneapolis, US; Tokyo Institute of Technology EEE, Tokyo, JP. ST1 (no locators) 8
  errors. ok.
- kittlaus2016 (3; printed, arXiv): Yale Applied Physics, New Haven, US; POSTECH Physics, Pohang, KR ("Korea"
  printed). Asterisks = equal contribution. ok.
- nehra2022 (7; printed, arXiv): block 1 marker printed glued after the last author's marker run; Caltech EE,
  Pasadena, US; block 2 Jet Propulsion Laboratory followed by California Institute of Technology, Pasadena, US. The
  extractor put Caltech in `more_orgs`; Caltech is JPL's parent, and the parent rule (OFC contract, D416 (2) for the
  identical lit_h07 ledezma2022 block) bars copying it. Every other committed JPL block (lit_h16, h29, h45, h51, h75,
  h79) records JPL alone with the note "parent not copied, D416"; only ledezma2022 keeps `more_orgs`, and D416 lists
  it for normalization. NE1 (more_orgs dropped) 0 errors; the derived change is the removal of one extra
  "additional" Caltech row for Luis Ledezma (#3), who keeps Caltech through block 1: F1. NE2 (Ledezma without 2) 3
  errors. Luis Ledezma vs list Luis M. Ledezma matched by name. Rows otherwise ok.
- shoji2016 (3; prose): P1 Shoji "is with" Tokyo Tech Quantum Nanoelectronics Research Center, Tokyo, JP; P2 Fujie
  "was with" Tokyo Tech EEE (affiliation of the work); P3 "He is now with" Mitsubishi Electric Corporation, Kamakura,
  JP (present address; SH1 as affiliation 2 errors); P4 Mizumoto Tokyo Tech EEE. ok.
- langrock2006 (5; prose, slots from header): four statements: P1 Langrock Stanford EE; P2 Kumar and Willner USC
  EE, Los Angeles; P3 McGeehan BAE Systems Advanced Technologies, Washington, DC, then a postal code and "USA"; P4
  Fejer Stanford Applied Physics. The P3 statement prints the country (both layers), so `country: ""` is wrong and
  the note's "block 4 prints Washington, DC with no country" is wrong twice (the block is P3, and USA is printed).
  The checker does not flag a printed country recorded empty (LA3 Stanford "" 0 errors; known gap, D809 O2): F2
  (LA1 US 0 errors). Locality "Washington" (first printed city, DC designation not copied) verified (LA2 "" also 0
  errors: review-only). LA4 (no flag) 1 error. Rows otherwise ok.
- pernice2012b (4; printed, slots from header): the running header above the title repeats short names (not the
  author line); Yale EE, New Haven, US. Pernice carries marker 1 plus an asterisk pointing to a "Current address"
  footnote (Institute of Nanotechnology, Karlsruhe Institute of Technology, Karlsruhe, DE); recording it as a
  present-address block fails (PE1: 3 errors, the symbol marker and the block are not accepted): the D442 cue gap is
  real. The asterisk is a symbol mark that no recorded block uses, so no `dropped_markers` entry is needed, and
  Pernice stays readable through marker 1; `ok` matches the D779 / D659 handling (shtyrkova2019, li2018b, zamek2011).
  Dagger = contact line. Note accurate (no postal code in it). ok; re-record list.
- asobe2012 (3; printed, slots from header): NTT Photonics Laboratories (unit), NTT Corporation, Atsugi, JP; block 2
  "Currently with" NTT Electronics Corporation, Atsugi, JP (present address; AS1 as affiliation 2 errors). Street,
  prefecture and postal codes not recorded. ok.
- ma2020a (7; grouped): one author line above Stevens Physics, Hoboken, US, "and", Stevens Center for Quantum Science
  and Engineering, Hoboken, US; all seven carry G1 + G2 (MA1 Ma with G1 only: 12 errors). Asterisks = equal
  contribution, dagger = contact line. Unicode hyphens in the list forms matched. ok.
- picque2019 (2; printed, preprint): MPQ Garching, DE; Ludwig-Maximilian University (doubled hyphen artefact in the
  extraction) with "Faculty of Physics" after it, Munich, DE. Picqué vs list N. Picqué matched. PQ1 (Hänsch without
  2) 1 error. ok.
- behroozpour2017 (4; prose, slots from header): the footnote line (confirmed on the page render, bottom of the left
  column) holds two statements split by a semicolon: P1 Behroozpour "is with" Bosch LLC; P2 Sandborn, Wu, Boser "are
  with" the University of California at Berkeley; no unit, city or country printed. Org University of California +
  campus Berkeley (D756 form, lit_h67 sun2015a); locality "" because no separate city is printed (BE1 Berkeley 0
  errors, the city-inside-org gap; "" is the D288 value); country "" (BE2 US 2 errors). BE3 (whole org string) 0
  errors (neutral, but D756 / D301 require the campus split). BE4 (Sandborn on P1) 4 errors. ok.
- zilkie2012 (14; printed, slots from header): Kotura Inc., Monterey Park, US; Oracle Labs, San Diego, US. Line
  breaks inside "J. Fong" and "A. V. Krishnamoorthy" folded. ZI1 (Asghari on 2) 2 errors. ok.
- isichenko2023a (6; printed): University of California Santa Barbara (no comma) as org + campus with ECE, Santa
  Barbara, US; DEVCOM U.S. Army Research Laboratory, Adelphi, US. IS1 (no campus split) 0 errors (review-only). ok.
- zhang2019i (3; single, capitals): UC Berkeley EECS (org + campus), Berkeley, US. ok.
- tkach1986 (2; prose): 1986 scan; neither text layer carries the author line (title cut after its first line). The
  footnote statement (The authors are with ...) names AT&T Bell Laboratories, Holmdel and a state with a postal code,
  no country, and covers both authors: P1, country "" (TK2 US 2 errors), TK3 (Chraplyvy without P1) 5 errors. Names:
  the page render prints R. W. TKACH (with a membership designation) and A. R. CHRAPLYVY; the author list gives "ROBERT W. TKACH" / "ANDREW R. CHRAPLYVY"; the YAML records
  "Robert W. Tkach" / "Andrew R. Chraplyvy", a form printed in neither and not the list form the note claims. Both
  alternatives pass (TK1 list capitals 0 errors, TK4 render form 0 errors): F3 (render form, consistent with "as
  printed"; the list verbatim form is the fallback if the coordinator prefers text-layer-only sources). Rows otherwise ok.
- liu2022h (2; single): DTU Department of Photonics Engineering, locality "Kgs. Lyngby" as printed (12 committed
  rows use the same form), DK. "AND" in capitals between the names. ok.
- roelkens2022 (29; partial, prose): statement 1 (21 names) "are with" PRG, Department of Information Technology,
  Ghent University-imec, Ghent, BE; it prints author 9 as one run-together token in both layers (the author line
  prints "Dennis Maes" normally). RO1 (Maes readable) 3 errors, RO6 (glued token as name) 5 errors: unreadable is the
  only passing record; he keeps P1 (allowed, contract; RO2 without P1 also 0 errors). Uvin P2 "was with" PRG + P3
  "She is now with" Brolis Sensor Technology, Ghent, BE; Haq P4 + P5 "He is now with" GlobalFoundries, Dresden, DE;
  Op de Beeck and Goyvaerts P6 + P7 "They are now with" LIGENTEC, a site / building name and postal code, Ecublens, CH
  (site not recorded; note names it by type only); P8 Muliuk, Lepage, Verheyen, Van Campenhout "are with" imec,
  Heverlee, BE. RO3 (P7 as affiliation) 2 errors, RO4 (Muliuk without P8) 3 errors, RO5 (Uvin without P3) 3 errors.
  Kruckel vs Krückel and Geert vs Geert I. Morthier matched. ok as partial.
- kim2018a (7; printed, arXiv): NIST CNST, Gaithersburg, US; University of Maryland + campus College Park with
  Maryland Nanocenter, College Park, US; Texas Tech ECE, Lubbock, US. KI1 (no campus) 0 errors (review-only). ok.
- siddharth2022 (13; printed, arXiv): EPFL Laboratory of Photonics and Quantum Measurements, Lausanne, CH; Palo Alto
  Research Center, Palo Alto, US; EPFL Laboratory of Advanced Semiconductors for Photonics and Electronics, Lausanne,
  CH. List forms (Andrey Voloshin, N. Grandjean, Noble M. Johnson, Tobias Jan Kippenberg) matched by name. SI1 (Haller
  on 1) 2 errors. ok.
- chu2009 (3; grouped, slots from header): one author line above NEC Corporation with Nano Electronics Research
  Laboratories printed first (unit), Tsukuba, JP and OITDA (acronym as printed in the org), Tsukuba, JP; all carry G1
  + G2 (CH1 Chu with G1 only: 4 errors). Asterisk = contact line. ok.
- li2017c (3; printed, capitals): Caltech T. J. Watson Laboratory of Applied Physics, Pasadena, US; block 2 "Present
  address" hQphotonics Inc., Pasadena, US (LI1 as affiliation 2 errors). ok.
- chen2018b (9; prose, capitals): "The authors are with" ORC, University of Southampton, a campus / district name,
  Southampton, then postal code and "U.K.": GB. Name forms (MILOSEVIC / Milošević, STANKOVIĆ / S. Stanković, FREDERIC
  GARDES / Frédéric Y. Gardes, SCOTT REYNOLDS / Scott A. Reynolds) matched by name. CB1 (country "") 0 errors (the
  known gap; the batch value GB is right). ok.
- bonaccorso2010 (4; single, arXiv): Cambridge Department of Engineering, Cambridge, GB ("UK" printed). The asterisk
  footnote is an electronic-address line; the note's "corresponding author" is an acceptable reading (O6). ok.

## Extractor calls (verified)

1. roelkens2022 #9 Dennis Maes unreadable with P1 kept, paper partial: confirmed (RO1 / RO2 / RO6); the run-together
   name is in both layers. Same handling as lit_h54 ji2022 (D659).
2. tkach1986 names from the author list: the author line is indeed absent from both text layers, but the recorded
   strings are neither the list form nor the printed form (F3).
3. behroozpour2017 "University of California at Berkeley" as org University of California + campus Berkeley with
   empty locality and country: confirmed (BE1 / BE2 / BE3; D756 form; no separate city printed).
4. Present addresses: shoji2016 P3, asobe2012 block 2 ("Currently with"), li2017c block 2 ("Present address"),
   roelkens2022 P3 / P5 / P7 (pronoun "now with" statements): confirmed (SH1, AS1, LI1, RO3, RO5). The LIGENTEC
   site / building name is not recorded and the note names it by type only: confirmed.
5. pernice2012b "Current address" footnote not recorded, paper ok: confirmed (PE1, D442 cue gap; symbol mark, no
   `dropped_markers` needed).
6. ghosh2013 / stadler2014 locator `p.2 header` after IEEE Photonics Journal cover pages: confirmed (GH1, ST1).
7. ma2020a / chu2009 grouped G1 / G2 with every author carrying both blocks: confirmed (MA1, CH1).
8. nehra2022 JPL block with Caltech in `more_orgs`: not confirmed; parent rule (F1).
9. Campus forms UCSB (isichenko2023a), UC Berkeley (zhang2019i, behroozpour2017), UMD College Park (kim2018a):
   confirmed (D301 / D756; the split is review-only, IS1 / KI1 / BE3).
10. liu2022h locality "Kgs. Lyngby" as printed: confirmed.
11. Empty countries: jankowski2021 block 2 (state only), behroozpour2017 P1 / P2, tkach1986 P1: confirmed (JA1, BE2,
    TK2). langrock2006 P3: not confirmed, "USA" is printed (F2).
12. No street, building, site, postal code, P.O. box or e-mail text anywhere in the batch, notes included; download
    stamps not recorded. Confirmed.

## Fixes (exact YAML edits)

All in `data/_staging/people/lit_headers/lit_h81/headers.yaml`.

F1 (nehra2022, parent rule, D416 (2); every committed JPL block except the pending ledezma2022 drops the Caltech
parent). Line 81, replace

```
    - {marker: "2", basis: printed, org: "Jet Propulsion Laboratory", more_orgs: ["California Institute of Technology"], locality: "Pasadena", country: "US"}
```

with

```
    - {marker: "2", basis: printed, org: "Jet Propulsion Laboratory", locality: "Pasadena", country: "US"}
```

and in the note on line 78 replace

```
block 2 prints Jet Propulsion Laboratory with California Institute of Technology (two organizations);
```

with

```
block 2 prints Jet Propulsion Laboratory with its parent California Institute of Technology (parent not copied, D416);
```

F2 (langrock2006 P3 country: the McGeehan statement prints "USA" after the postal code in both layers; the note
names the wrong block and says no country is printed). Line 111, replace

```
    - {marker: "P3", basis: prose, org: "BAE Systems Advanced Technologies", locality: "Washington", country: "", locator: "p.1 footnote"}
```

with

```
    - {marker: "P3", basis: prose, org: "BAE Systems Advanced Technologies", locality: "Washington", country: "US", locator: "p.1 footnote"}
```

and in the note on line 107 replace

```
block 4 prints Washington, DC with no country;
```

with

```
block 3 prints Washington, DC (locality Washington);
```

F3 (tkach1986 names: neither the printed nor the list form). Lines 235-236, replace

```
    - {name: "Robert W. Tkach", markers: ["P1"]}
    - {name: "Andrew R. Chraplyvy", markers: ["P1"]}
```

with

```
    - {name: "R. W. TKACH", markers: ["P1"]}
    - {name: "A. R. CHRAPLYVY", markers: ["P1"]}
```

and in the note on line 231 replace

```
covers both list authors, names from the author list;
```

with

```
covers both authors; names as printed in the page render (R. W. TKACH, membership designation, and A. R. CHRAPLYVY; initials agree with the author list);
```

(Fallback if the coordinator wants only text-layer or list sources: names "ROBERT W. TKACH" / "ANDREW R. CHRAPLYVY"
verbatim from the list, note "names verbatim from the author list"; TK1 0 errors.)

Probes of the batch with the fixes applied (write runs on scratch copies): F1 (FIX1_W) 0 errors, 0 warnings, the only
derived change is the removal of the nehra2022 #3 Caltech "additional" row (rows 187 -> 186); F1 + F2 (FIX12_W) 0 / 0,
plus langrock2006 #3 country US in `header_rows.csv` and the BAE Systems Advanced Technologies line of
`unmapped_orgs.csv` (country "" -> US; still 8 unmapped strings); F1 + F2 + F3 (FIX123_W) 0 / 0, plus the tkach1986
`printed_name` / `header_name` strings (2 lines each in `header_rows.csv` and `compare.csv`). `compare.csv` outcomes
unchanged (158 recorded, 1 no_header). After applying, re-run `uv run python scripts/ofc_headers.py check lit_h81
--corpus lit`.

No other fix: no slot, marker, role, locator or other block field or note is wrong.

## Observations (no YAML change)

- O1 Known checker gaps reconfirmed: a printed country recorded empty passes (LA3, CB1; D809 O2), which is how F2
  passed the extractor's check; a parent in `more_orgs` passes (NE1); a city inside the org passes as locality (BE1);
  the D301 campus split is review-only (IS1, KI1, BE3); an unreadable author may drop its prose marker (RO2).
- O2 "Current address" cue on a symbol-marked footnote (pernice2012b) is still not recordable (PE1; D442). Re-record
  candidate: pernice2012b #1 present address Karlsruhe Institute of Technology, unit Institute of Nanotechnology,
  Karlsruhe, DE.
- O3 Names lost from both text layers (tkach1986): no rule says which source fills `name`; F3 uses the page render
  (D756 chen2006a and D826 rogers2021 used renders for confirmation). Candidate contract line: "author line absent
  from both layers: name as printed on the page render, else the list form, and say which in the note".
- O4 `show` contact masking leaves short local-part / domain fragments of contact addresses wrapped across a line
  (shoji2016, roelkens2022) in its output. Scratchpad only, nothing reaches the batch; candidate masking fix for
  line-wrapped addresses.
- O5 ledezma2022 (lit_h07) still holds the Caltech `more_orgs` form that D416 (2) scheduled for normalization.
- O6 bonaccorso2010: the asterisk footnote is an electronic-address line; "corresponding author" in the note is the
  usual reading of such a line. jankowski2021 block 2 prints the org before the unit; recorded correctly, the note
  does not say so (no change needed).

## Lists for the coordinator

- Re-record list: roelkens2022 #9 Dennis Maes (run-together name in statement 1; P1 values Ghent University-imec, PRG
  + Department of Information Technology, Ghent, BE); pernice2012b #1 current-address block (O2).
- D426 review list: none (no explicit slots).
- Org round (8 unmapped strings, 11 rows; unchanged by F1-F3, F2 only fills the BAE country): BAE Systems Advanced Technologies;
  Bosch LLC; DEVCOM U.S. Army Research Laboratory; Ludwig-Maximilian University (Faculty of Physics); Palo Alto Research
  Center (4 rows); Pohang University of Science and Technology (Department of Physics); Texas Tech University (ECE);
  hQphotonics Inc.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE / BASE_W | none | 0 errors, 0 warnings, 187 rows, 8 unmapped; derived files identical | batch as written |
| NE1 / NE2 | nehra2022 Caltech more_orgs dropped / Ledezma without 2 | 0 / 3 errors | parent rule review-only (F1); markers verified |
| LA1 / LA2 / LA3 / LA4 | langrock2006 P3 US / P3 locality "" / P1 country "" / no flag | 0 / 0 / 0 / 1 errors | F2 passes; empty-country gap |
| TK1 / TK2 / TK3 / TK4 | tkach1986 list capitals / P1 US / Chraplyvy without P1 / render names | 0 / 2 / 5 / 0 errors | names review-only (F3); "The authors" coverage verified |
| RO1 / RO2 / RO6 | Maes readable / Maes without P1 / glued token as name | 3 / 0 / 5 errors | unreadable required |
| RO3 / RO4 / RO5 | P7 as affiliation / Muliuk without P8 / Uvin without P3 | 2 / 3 / 3 errors | roles and coverage verified |
| PE1 | pernice2012b "*" current-address block | 3 errors | D442 gap real |
| BE1 / BE2 / BE3 / BE4 | locality Berkeley / P2 US / whole org / Sandborn on P1 | 0 / 2 / 0 / 4 errors | city-in-org gap; country verified; campus review-only; subjects verified |
| JA1 | jankowski2021 block 2 US | 2 errors | empty country verified |
| GH1 / ST1 | locators dropped | 12 / 8 errors | cover-page locators required |
| MA1 / CH1 | first author with G1 only | 12 / 4 errors | grouping verified |
| SH1 / AS1 / LI1 | present addresses as affiliation | 2 / 2 / 2 errors | cues verified |
| KI1 / IS1 | no campus split | 0 / 0 errors | review-only |
| ZI1 / SI1 / PQ1 | Asghari on 2 / Haller on 1 / Hänsch without 2 | 2 / 2 / 1 errors | markers verified |
| FO1 / CB1 | fortier2011 no flag / chen2018b country "" | 1 / 0 errors | flag required; empty-country gap |
| FIX1_W / FIX12_W / FIX123_W | F1 / F1 + F2 / F1 + F2 + F3 | 0 errors, 0 warnings each | only the derived changes listed under Fixes |
