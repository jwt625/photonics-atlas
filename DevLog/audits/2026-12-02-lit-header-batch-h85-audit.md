---
title: Fresh-context audit of the lit author-affiliation batch lit_h85 (29 papers)
date: 2026-12-02
mode: read-only on the batch (wrote only this record and scratchpad show dumps / page renders / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h85/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 through D888 (D352-D369, D412, D416, D426, D442, D756, D882, D886, D888); D249, D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h81 audit
verdict: GO with F1-F3 (one locality emptied, three note edits); 205 slots audited, 201 recorded + 4 no_header (kitoh1995, correct partial handling); 0 wrong fields; 1 imprecise field (corbett2017 block b locality from inside the org name); 2 wrong note statements (moody2021 author count, rahim2019 statement number)
---

# Lit header batch audit: lit_h85 (2026-12-02)

## Scope

Batch lit_h85: 29 papers (OSA / Optica / arXiv / MDPI numbered or single header blocks for 13, IEEE first-page footnote
statements for 13 (10 prose papers plus three single-author "The author is with" footnotes recorded as single), Electronics Letters grouped blocks on
page 2 for 1 (liao2007), repository cover page for 1 (corbett2017), roadmap with a numbered block list for 1
(moody2021)); 230 printed authors, 205 slots (compare.csv; moody2021 authors 31-55 slot 0, not in compare.csv);
9 papers `slots_from_header`; 237 rows. Restricted corpus: this record names only authors, orgs, units, cities and
countries; no paper text is quoted and no contact, street, building, site, room, postal or box text is copied (such
spans are named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h85 --corpus lit --codes <id> --pdf`
  (all 29; liao2007 and corbett2017 also with `--pages 2`); output kept in the session scratchpad `h85_audit/show/`
  only. Page 1 of kitoh1995 and soref1993 rendered with pdftoppm (scratchpad `h85_audit/render/`) and looked at.
- Per slot: printed name vs the `show` author list (or the header order for the 10 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subjects, verbs, was / is now / pronoun statements, clause blocks, coverage).
- Committed lit batches grepped for each form question: Electronics Letters grouped blocks (lit_h32 simpanen2017),
  single-author "The author" footnotes (lit_h72 soref2006, xu2025b, dong2016), OCR-garbled org (lit_h50 adar1994),
  "at <campus>" forms and whether their sources print a separate city (lee2014a, orcutt2011, sun2015a, cheung2010
  all do; lit_h81 behroozpour2017 does not and has locality ""), comma-campus UCSB blocks without a separate city
  (huang2019, white2022, bauters2011: locality Santa Barbara), Tyndall blocks (one earlier block with no separate
  city has locality ""), JQI blocks (4, all JQI + NIST + University of Maryland, no campus), QuTech (no precedent),
  CEA / LETI forms.
- All 237 rows of `header_rows.csv` read by paper: roles primary 210, additional 24, present address 3 (mueller2010
  dagger, jutzi2005 P3, marpaung2013 block 4); basis printed 143, prose 76, single 9, grouped 9; grade A 237;
  locators `p.1 header` 144, `p.1 footnote` 79, `p.2 affiliations` 9, `p.2 header` 5; org match name 192, alias 29,
  unmapped 12, ror 2, alias / name no_parenthetical 1 each. `compare.csv`: 201 `recorded`, 4 `no_header` (kitoh1995
  #1-#4); `order_differs` true only on the 9 liao2007 rows (the batch's one warning, expected for the grouped order).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, 3+-digit numbers outside ids,
  street, road, avenue, drive, boulevard, lane, suite, building, room, hall, box, P.O., cedex, mail, phone, fax,
  postal, park, place, way, hash sign, and every street, building, site, room-code and postal token printed in this
  batch's blocks, searched by its printed spelling and not repeated here). Hits: the file comments; type words in
  notes ("street address(es)", "postal boxes", "postal code(s)", "a site name", "a building name", "unit numbers",
  "a room code", "phone and fax", "state(s)", "province", "prefectures", "place"); "Park" only in the printed cities
  Menlo Park and College Park. No contact, URL, postal code, street, building, site, room, box or e-mail text
  anywhere, notes included. Licensed-download stamps on IEEE page 1 (mercer1991, miller2000, krishnamoorthy2009,
  soref1993, kitoh1995) and the corbett2017 repository cover are not recorded anywhere.
- Probes on scratch copies (`h85_audit/probes/probe.py` + `v1.py` / `v2.py`, scratch `LIT_BASE`, `RunLog`
  redirected to `h85_audit/logs/`; 53 runs: 49 variants, the base dry run, the base write run and two fix write
  runs). Batch as written: 0 errors, 1 warning (liao2007 order); scratch write-run derived files byte-identical to
  the stamped `header_rows.csv`, `compare.csv`, `unmapped_orgs.csv`, `check_stamp.txt`. md5 of every repo batch file
  identical before and after the audit; `check_stamp.txt` matches `headers.yaml` (sha256 cc901322...). The repo
  `logs/` holds only the extractor's two lit_h85 check runs (01:12).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | imprecise | wrong |
|---|---|---|---|---|---|---|
| lit_h85 | 29 / 29 | 205 | 200 | 4 (kitoh1995 #1-#4) | 1 (corbett2017 #3 locality) | 0 |

- Papers ok 28, partial 1 (kitoh1995), unreadable 0; `slots_from_header` 9 (krishnamoorthy2009, robinson2008,
  miller2000, kitoh1995, huang2006, asano2006, yamada2005, takahashi2007, taguchi2011: exactly the papers.csv rows
  with `n_authors_meta` 0); `author_list_differs` 1 (moody2021); explicit slots 25 (all `slot: 0`, moody2021
  #31-#55); order warnings 1 (liao2007); present addresses 3; clause blocks 2 (rahim2019 P8, yamada2005 P2); grouped
  papers 1; prose papers 10; unreadable authors 4; 10 unmapped org strings (12 rows).
- Per paper (slots / rows): mercer1991 1 / 1; franken2021 10 / 12; liao2007 9 / 9; moody2021 30 / 34 (+25 slot-0
  authors); krishnamoorthy2009 9 / 9; robinson2008 4 / 4; mercante2018 6 / 6; miller2000 1 / 1; silverstone2016
  4 / 4; kitoh1995 4 / 0; liang2010a 4 / 4; sun2014 7 / 7; lu2015b 4 / 4; soref1993 1 / 1; corbett2017 5 / 5;
  mueller2010 3 / 4; stojanovic2018 12 / 16; geis2004 4 / 4; dong2018 9 / 10; rahim2019 25 / 34; jutzi2005 5 / 6;
  hu2024 16 / 20; huang2006 3 / 3; elshaari2020 5 / 9; asano2006 3 / 3; yamada2005 4 / 5; marpaung2013 6 / 8;
  takahashi2007 6 / 8; taguchi2011 5 / 6.
- Privacy findings: 0. Notes: 26 correct, 1 imprecise (corbett2017, F1), 2 wrong statements (moody2021 F2,
  rahim2019 F3).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (205 + 25 slot-0) | 230 | 0 | 0 | 0 |
| markers (201 readable authors + 25 slot-0) | 226 | 4 (kitoh1995 unreadable) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (237 rows) | 236 | 0 | 1 (corbett2017 #3 locality, F1) | 0 |
| roles (primary / additional / present address) | 237 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (29) | 26 | 0 | 1 (F1) | 2 (F2, F3) |

## Per-paper findings

- mercer1991 (1; single, p.1 footnote): singular "The author" statement: MIT Lincoln Laboratory, Lexington; a state
  and postal code, no country: country "" (ME2 US 2 errors). ME1 (as prose P1) 2 errors: the prose check does not
  read the singular subject, so `single` + `p.1 footnote` is the only passing form (soref2006 / xu2025b / dong2016
  precedent). ok.
- franken2021 (10; printed, arXiv): block 1 unit chain (group, faculty, MESA+ Institute) before University of
  Twente, Enschede, NL (postal box not recorded); LioniX International B.V., Enschede, NL; University of Münster
  Optical Technologies Group + Institute of Applied Physics, Münster, DE. Fallnich printed "3,1" and recorded in that
  order (FR2 reordered 2 errors). Daggers = equal contribution, asterisk = contact line. R. Dekker vs list "Ronald
  Haentjens Dekker" matched by name (initial R, family Dekker, dropped name part); FR1 (slot 0) 2 errors (D302): the
  match is forced. K.-J. Boller vs Klaus J. Boller initials agree. ok.
- liao2007 (9; grouped, p.2 affiliations): page 1 author line unmarked; page 2 prints two groups in parentheses:
  Liao, Liu, Basak, Nguyen, Paniccia (Intel Corporation, street, room code, Santa Clara, state, postal code, USA) and
  Rubin, Chetrit, Cohen, Izhaky (Intel Corporation, a site name, Jerusalem, postal code, Israel). G1 Santa Clara US,
  G2 Jerusalem IL, authors in group order (D368, lit_h32 simpanen2017 form); the order warning is the expected one.
  LI1 (Rubin on G1) 2 errors; LI2b (locators dropped) 4 errors. ok.
- moody2021 (30 + 25; printed): 55 printed names, 31 numbered blocks ("N - Org, [City,] Country"). Every marker run
  and block verified in both layers (the "Wolff,8" comma before the marker passes). Blocks: UC campus forms Santa
  Barbara / San Diego / Davis with locality = the printed campus place (comma-campus practice); Nexus Photonics
  Goleta; QuTech + Delft University of Technology, Delft, NL; PN Lebedev Physical Institute Moscow; Russian Quantum
  Center with only a region, locality "" (MO4 Moscow 0 errors: region-name gap; "" is the D288 value); Lomonosov MSU
  Moscow; the rest org + country only, locality "". Misprints kept: "Dédérale" (MO2 "Fédérale" 2 errors: the text
  prints the misprint), "Daniel. J. Blumenthal" (MO1 without the stray period 0 errors: review-only; kept as printed,
  as ferrera2021 D868). Slots: list holds the first 30 printed names in order and all 30 match (P Juodawlkis,
  Marcelo Davanço, John Edward Bowers, Sonia Mary Buckley etc. by name); printed authors 31-55 slot 0 with
  `author_list_differs` (MO3 Zheltikov without slot 1 error). The note says 51 authors and "31-51": the header prints
  55 names and the slot-0 run is 31-55 (25 entries in the YAML): F2. Rows otherwise ok.
- krishnamoorthy2009 (9; prose, slots from header): three statements, Sun Microsystems San Diego (5 names), Menlo
  Park (Ho, Lexau), Austin (Schwetman, Koka), US printed in each. KR1 (Ho on P1) 4 errors. Membership designations
  ignored. ok.
- robinson2008 (4; printed, slots from header): Cornell ECE, Ithaca, a state and postal code, no country: "" (RO1 US
  2 errors); Caltech Thomas J. Watson, Sr., Laboratory of Applied Physics, Pasadena, US. Lipson printed asterisk
  before marker 1 (contact). ok.
- mercante2018 (6; printed, capitals): University of Delaware ECE Department, Newark, US; Phase Sensitive
  Innovations, Inc., Newark, US (street not recorded); University of Virginia ECE, Charlottesville, US. PENG YAO vs
  Peng L. Yao matched by name. ok.
- miller2000 (1; single, p.1 footnote, slots from header): Stanford University Ginzton Laboratory (unit printed
  before the org), Stanford, US ("USA" printed after the postal code). MI1 (prose) 2 errors. ok.
- silverstone2016 (4; prose): "The authors are with" Centre for Quantum Photonics, H. H. Wills Physics Laboratory
  and Department of "Electical" and Electronic Engineering, University of Bristol, Bristol, U.K.: GB. SI1 (corrected
  spelling) 4 errors: the misprint is in both layers of this born-digital PDF; kept. ok.
- kitoh1995 (4; partial, prose, slots from header): 1995 scan. The page render prints NTT Opto-Electronics
  Laboratories, Tokai-mura, a prefecture and postal code, Japan, with the log-number line below the statement;
  both text layers read the org as "N'IT" and interleave the log-number line before the prefecture line. KI1 / KI3
  (org NTT) 5 / 4 errors (not printed in the layers); KI2 (all readable with N'IT) fails only on the partial status,
  so it would pass as `ok` and derive a garbled org row: unreadable with P1 kept is the lit_h50 adar1994 / lit_h82
  kues2017 handling. Country JP: "Japan" is inside the statement (the log line is an extraction artefact, the render
  shows the statement contiguous); KI4 (country "") also passes (review-only). Kitoh, Takato, Yasu, Kawachi all named
  by "The authors". ok as partial.
- liang2010a (4; printed, MDPI): UC + campus Santa Barbara with ECE, locality Santa Barbara (comma campus, no
  separate city; huang2019 / white2022 / bauters2011 practice), US; "IMEC - Ghent University" kept joined (D416 /
  D426) with Photonics Research Group, Ghent, BE (street, postal code not recorded). Asterisk = contact / phone / fax
  line. Gunther vs Günther, John E. vs John Edward matched. ok.
- sun2014 (7; prose): "The authors are with" MIT Research Laboratory of Electronics, Cambridge, US. ok.
- lu2015b (4; prose): statement broken into short lines in both layers; UBC Department of ECE, Vancouver, CA
  (province and postal code not recorded). ok.
- soref1993 (1; single, p.1 footnote): render: Rome Laboratory (AFMC), Electromagnetics and Reliability Directorate,
  Hanscom Air Force Base, a state and postal code; no country. Both text layers interleave the log-number line after
  "Electromagnetics and". SO1 (unit "Electromagnetics and Reliability Directorate") 2 errors: the unit cannot be
  recorded; SO5 (unit "Electromagnetics and") passes but is a fragment, not a printed unit: the extractor's
  org-only record is correct. Locality "Hanscom Air Force Base" as printed (soref2006 "Hanscom AFB" form; SO4 "" also
  passes: review-only). Country "" (SO2 US 2 errors). SO3 (prose) 2 errors. ok.
- corbett2017 (5; printed, cover page): page 1 is the repository cover; page 2 prints the marked line (letter markers
  glued in the text, superscript in the PDF) and three blocks. a: Tyndall National Institute, University College
  Cork, Ireland: UCC parent not copied (the usual Tyndall form; CO6 with UCC in more_orgs 0 errors: review-only),
  locality "" (Cork only inside the UCC name; CO3 Cork 0 errors: city-in-org gap), IE. b: Department of Electrical
  Engineering, University of Texas at Arlington, a state and postal code, USA: org + campus correct (D756), but no
  separate city is printed, so locality "Arlington" comes from inside the org name. Every committed "at <campus>"
  block with locality filled (lee2014a, orcutt2011, sun2015a, cheung2010) prints the city again after the org; the
  one that does not (lit_h81 behroozpour2017, D882) has locality "" ("the D288 value"): F1 (CO1 "" 0 errors; the
  note's "lit_h67 orcutt2011 form" reference is also off, orcutt2011 prints Boulder separately). CO4 (whole org) 0
  errors (review-only). c: University of Wisconsin-Madison kept (D416) with ECE, Madison, US. CO2b (no locators) 16
  errors. CO5 (Zhou on c) 7 errors. Rows otherwise ok.
- mueller2010 (3; single + present address): IBM Thomas J. Watson Research Center, Yorktown Heights, US for all
  three (the single block applies to Mueller too: his rows are IBM primary + dagger present address); dagger "current
  address" Vienna University of Technology with Institute of Photonics printed after it, Vienna, AT (D886 cue;
  xiong2012 form). MU1 (dagger as affiliation) 4 errors, MU2 (Mueller without dagger) 3 errors. Asterisks = contact
  line. ok.
- stojanovic2018 (12; printed, capitals): UC + campus Berkeley EECS, Berkeley (printed separately), US; Ayar Labs,
  Emeryville, US (street, suite not recorded); MIT EECS, Cambridge; Boston University ECE, Boston; University of
  Colorado + campus Boulder ("- Boulder"), with a room code (not recorded), Boulder, US. Detached accents written
  as Ć. List forms Vladimir Marko Stojanovic, Miloš A. Popović, L. Alloatti, Amir Hossein Atabaki matched by name. ST1
  (Popović without 4) 3 errors. ok.
- geis2004 (4; prose): MIT with Lincoln Laboratory printed first (unit), Lexington, US. ok.
- dong2018 (9; printed, arXiv): SUTD, Singapore, SG; NTU Division of Physics and Applied Physics, School of Physical
  and Mathematical Sciences, Singapore, SG; IMRE (A*STAR parent not copied), Singapore, SG (unit numbers, a building
  name, streets, postal codes not recorded). Li Lu vs list "Li Bing Lu" matched by name (same given name, dropped
  middle part); DO1 (slot 0) 2 errors (D302): the match is forced and the only Lu in the list. Yang "1, 3". ok.
- rahim2019 (25; prose, 14 statements + 1 clause): P1 Rahim, Goyvaerts, Baets: Ghent University—imec (kept joined)
  with PRG + Department of Information Technology, structured more_orgs Ghent University Center for Nano- and
  Biophotonics, Ghent, BE; P2 Szelag, Fedeli: CEA full name (printed with "Energie Alternatives"), University
  Grenoble Alpes, CEA with LETI, Grenoble (postal designation not recorded), FR; P3 Absil, Jans, Stassen imec Leuven;
  P4 VTT Espoo; P5 Southampton ORC; P6 Winzer, Lischke, Knoll IHP Frankfurt; P7 Zimmermann IHP Frankfurt + P8 clause
  (Siliziumphotonik, Institut für Hochfrequenz- und Halbleiter - Systemtechnologien, then a faculty numeral, Berlin,
  DE): no university printed; org = the institute, unit = Siliziumphotonik, faculty not copied, nothing completed
  from outside the text: confirmed (RA1 hyphen form 0 errors, RA2 no unit 4 errors because the clause opens with the
  unit, RA3 no clause flag 4 errors, RA4 Zimmermann without P8 3 errors, RA5 org TU Berlin 4 errors); P9 LioniX
  International BV Enschede; P10 LIGENTEC Lausanne; P11 IMB-CNM, CSIC Bellaterra; P12 Universitat Politécnica de
  Valencia (accent as printed) PRL; P13 VLC Photonics; P14 AMO Aachen; P15 RWTH Aachen University + AMO GmbH. Subjects
  and coverage verified. The note calls Lemme's statement "statement 15"; it is the 14th statement (block P15,
  because the P8 clause takes a marker): F3. Rows otherwise ok.
- jutzi2005 (5; prose): P1 Stuttgart Institute for Electrical and Optical Communications Engineering; P2 Wöhl "was
  with" Institute for Semiconductor Engineering; P3 "He is now with" Fraunhofer Gesellschaft, München, DE (present
  address; JU1 2 errors); P4 Oehme, Kasper Institute for Semiconductor Engineering. ok.
- hu2024 (16; printed): Harvard SEAS; PKU with the SKL / science center / school chain, Beijing, CN; NUS MSE,
  Singapore, SG; IMRE (A*STAR parent not copied), SG; University of Virginia "Electrical and Computing Engineering"
  as printed; DRS Daylight Solutions, San Diego (street not recorded); Northwestern MSE, Evanston. HU1 (Barton
  without 7) 3 errors. ok.
- huang2006 (3; prose, slots from header): Northwestern EECS Department, Evanston, US. ok.
- elshaari2020 (5; printed): KTH Applied Physics, Stockholm, SE; University of Muenster Institute of Physics,
  Muenster, DE (street not recorded); NIST Microsystems and Nanotechnology Division, Gaithersburg, US; JQI + NIST +
  University of Maryland, College Park, US (four committed JQI blocks use the same form); block 5 Humboldt Universität
  zu Berlin & IRIS Adlershof, then Nanooptics, street, postal code, Berlin, DE: EL1 (unit Nanooptics) 2 errors, the
  group follows IRIS Adlershof, not the HU name: not recordable, confirmed. ok.
- asano2006 (3; single, slots from header): Kyoto University Department of Electronic Science and Engineering,
  Kyoto, JP. ok.
- yamada2005 (4; prose, slots from header): P1 NEC Fundamental and Environmental Research Laboratories + P2 clause
  OITDA (both Ibaraki only: locality ""), P3 Chu OITDA, P4 Ishida, Arakawa University of Tokyo with NCRC IIS and
  RCAST, Tokyo, JP. YA1 (P2 not a clause) 8 errors. ok.
- marpaung2013 (6; printed, arXiv): blocks after the abstract on the arXiv page (checker accepts); Twente
  Telecommunication Engineering group, NL; LioniX BV, NL; UPV ITEAM, ES; block 4 "Current affiliation" CUDOS + School
  of Physics, University of Sydney, AU (present address, MA1 2 errors); VLC Photonics S.L., ES; no cities: locality
  "". Marpaung 1, 4 + asterisk (contact). ok.
- takahashi2007 (6; printed, slots from header): Kyoto EESE; Kyoto Photonics and Electronics Science and Engineering
  Center; Sungkyunkwan University School of Information and Communication Engineering, Suwon (province not
  recorded), Korea: KR. ok.
- taguchi2011 (5; printed, slots from header): Kyoto department + center joined by "and" (unit); Osaka Prefecture
  University research center + research organization, Sakai, JP; JST (JST) with PRESTO, Kawaguchi (street-address
  district and prefecture not recorded), JP. TA1 (Takahashi without 3) 3 errors. ok.

## Extractor calls (verified)

1. soref1993: the log-number line splits the directorate unit in both text layers; only org "Rome Laboratory (AFMC)"
   recorded; country "" (no country printed): confirmed (SO1 2 errors, SO2 2 errors; SO5 fragment passes and is
   not a printed unit).
2. rahim2019 P8: institute as org, Siliziumphotonik as unit, faculty not recorded, no university inferred:
   confirmed (RA1-RA5).
3. liao2007: Electronics Letters page-2 grouped blocks, two Intel blocks Santa Clara US / Jerusalem IL: confirmed
   (LI1, LI2b; lit_h32 precedent).
4. corbett2017: cover page and `p.2 header` locators, Tyndall locality "", UT Arlington org + campus: confirmed,
   except the UT Arlington locality, which comes only from the org name (F1).
5. Misprints kept as printed (moody2021 "Dédérale" and "Daniel. J. Blumenthal", silverstone2016 "Electical"):
   confirmed (MO2, SI1 fail with the corrected forms; MO1 passes, so the stray period is a kept-as-printed choice,
   consistent with D868 ferrera2021).
6. Name matches dong2018 #4, franken2021 #6, moody2021 #31-#55 slot 0: confirmed (DO1, FR1 forced by D302; MO3; list
   ends at printed author 30). The moody2021 note miscounts the header (F2).
7. elshaari2020 block 5 Nanooptics not recorded (EL1); kitoh1995 partial with "N'IT" kept (KI1-KI3; adar1994 /
   kues2017 handling); mercer1991 / miller2000 / soref1993 single `p.1 footnote` (ME1, MI1, SO3 prose forms fail):
   confirmed.
8. No street, building, site, room code, postal code, P.O. box or e-mail text anywhere in the batch, notes included:
   confirmed.

## Fixes (exact YAML edits)

All in `data/_staging/people/lit_headers/lit_h85/headers.yaml`.

F1 (corbett2017 block b: no separate city printed; "Arlington" only inside the org name; lit_h81 behroozpour2017 /
D882 form). Line 270, replace

```
    - {marker: "b", basis: printed, org: "University of Texas", campus: "Arlington", unit: "Department of Electrical Engineering", locality: "Arlington", country: "US", locator: "p.2 header"}
```

with

```
    - {marker: "b", basis: printed, org: "University of Texas", campus: "Arlington", unit: "Department of Electrical Engineering", locality: "", country: "US", locator: "p.2 header"}
```

and in the note on line 267 replace

```
block b prints University of Texas at Arlington (org University of Texas, campus Arlington, lit_h67 orcutt2011 form);
```

with

```
block b prints University of Texas at Arlington and no separate city (org University of Texas, campus Arlington; locality empty, lit_h81 behroozpour2017 form);
```

F2 (moody2021 note: the header prints 55 names, slot-0 run 31-55). In the note on line 51 replace

```
the header prints 51 authors, the author list has 30 entries (the first 30 printed names): printed authors 31-51 are not in the list (slot 0)
```

with

```
the header prints 55 authors, the author list has 30 entries (the first 30 printed names): printed authors 31-55 are not in the list (slot 0)
```

F3 (rahim2019 note: Lemme's statement is the 14th; its block is P15). In the note on line 344 replace

```
statement 15 prints RWTH Aachen University and AMO GmbH
```

with

```
statement 14 (block P15) prints RWTH Aachen University and AMO GmbH
```

Probes of the batch with the fixes applied (write runs on scratch copies): F1 (FIX1_W) 0 errors, 1 warning (the
liao2007 order warning); F1 + F2 + F3 (FIX123_W) 0 / 1. The only derived change is one `header_rows.csv` line
(corbett2017 #3 Weidong Zhou: locality "Arlington" -> ""; org id unchanged, the UT Arlington alias); `compare.csv`
and `unmapped_orgs.csv` unchanged (201 recorded, 4 no_header; 10 unmapped strings). F2 / F3 touch notes only. After
applying, re-run `uv run python scripts/ofc_headers.py check lit_h85 --corpus lit`.

No other fix: no slot, marker, role, locator or other block field is wrong.

## Observations (no YAML change)

- O1 Known checker gaps reconfirmed: a city found only inside the org name passes as locality (CO1 / CO3; the
  reason F1 passed the extractor's check); a region name passes as locality (MO4); a locator on one block lets the
  other blocks of the paper pass without one (CO2 0 errors, CO2b 16); a fragment of a unit split by an interleaved
  line passes (SO5); punctuation inside a name is folded (MO1); parent / joint-institute forms are review-only (CO6,
  MO5 QuTech as unit of TU Delft 0 errors).
- O2 Campus locality rule is implicit: comma campus with no separate city ("University of California, Santa Barbara,
  USA") is recorded with locality = campus across many batches, while the fused "at <campus>" form without a
  separate city gets "" (behroozpour2017, F1). Candidate contract line to make both explicit.
- O3 rahim2019 P2 prints CEA twice (full name and "CEA, LETI"); the full-name string is unmapped. If the org round
  aliases it to the CEA org, Szelag and Fedeli get two CEA rows (one with unit LETI): curation note for the round.
- O4 rahim2019 P8 institute string is unmapped and prints no university; the org round must not map it to a parent
  university by inference (registry decision, not a header fix).
- O5 kitoh1995 re-record candidate if a render-based org source is ever allowed: P1 NTT Opto-Electronics
  Laboratories, Tokai-mura, JP for all four authors.
- O6 moody2021 author list truncated at 30 of 55: D412 author-list correction candidate (25 extra authors go to the
  extra-authors list at aggregate).

## Lists for the coordinator

- Re-record list: kitoh1995 #1-#4 (O5).
- D426 review list: none (all 25 explicit slots are `slot: 0` for names beyond the truncated list).
- Org round (10 unmapped strings, 12 rows; unchanged by F1-F3): Commissariat à l'Energie Atomique et aux Energie
  Alternatives (2, O3); IRIS Adlershof; Institut für Hochfrequenz- und Halbleiter - Systemtechnologien
  (Siliziumphotonik, O4); PN Lebedev Physical Institute; QuTech; Rome Laboratory (AFMC); Sungkyunkwan University
  (School of Information and Communication Engineering); University of Maryland (JQI block, no campus); University of
  Technology Sydney; École Polytechnique Dédérale de Lausanne (2, misprint: alias to EPFL).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE / BASE_W | none | 0 errors, 1 warning, 237 rows, 10 unmapped; derived files identical | batch as written |
| SO1 / SO2 / SO3 / SO4 / SO5 | soref1993 full unit / US / prose / locality "" / unit fragment | 2 / 2 / 2 / 0 / 0 errors | split unit not recordable; country and single form verified |
| ME1 / ME2 / MI1 | mercer1991 prose / US; miller2000 prose | 2 / 2 / 2 errors | singular subject needs single; empty country verified |
| KI1 / KI2 / KI3 / KI4 | kitoh1995 NTT readable / N'IT readable / NTT unreadable / country "" | 5 / 1 (status only) / 4 / 0 errors | unreadable is the handling; country review-only |
| CO1 / CO3 / CO4 / CO6 | corbett2017 b locality "" / a Cork / b whole org / a UCC more_orgs | 0 / 0 / 0 / 0 errors | F1 passes; city-in-org gap; forms review-only |
| CO2 / CO2b / CO5 | locator dropped on a / on all / Zhou on c | 0 / 16 / 7 errors | cover-page locators required (one suffices) |
| RA1 / RA2 / RA3 / RA4 / RA5 | rahim2019 P8 hyphen / no unit / no clause / Zimmermann without P8 / org TU Berlin | 0 / 4 / 4 / 3 / 4 errors | P8 as recorded is the passing printed form |
| LI1 / LI2 / LI2b / LI3 | Rubin on G1 / G1 locator / no locators / author-line order | 2 / 0 / 4 / 0 errors | grouping verified |
| MO1 / MO2 / MO3 / MO4 / MO5 / MO6 | Blumenthal no period / Fédérale / Zheltikov no slot / Moscow / QuTech unit / UCSB locality "" | 0 / 2 / 1 / 0 / 0 / 0 errors | misprints verified; slot 0 required; rest review-only |
| SI1 | silverstone2016 "Electrical" | 4 errors | misprint verified |
| DO1 / FR1 / FR2 | Li Lu slot 0 / R. Dekker slot 0 / Fallnich 1,3 | 2 / 2 / 2 errors | name matches forced (D302); marker order verified |
| EL1 | elshaari2020 b5 unit Nanooptics | 2 errors | not recordable |
| MU1 / MU2 / MA1 / JU1 | present addresses as affiliation / Mueller without dagger | 4 / 3 / 2 / 2 errors | cues verified |
| YA1 / KR1 | yamada2005 P2 no clause / Ho on P1 | 8 / 4 errors | clause and subjects verified |
| ST1 / HU1 / TA1 / RO1 | Popović no 4 / Barton no 7 / Takahashi no 3 / robinson b1 US | 3 / 3 / 3 / 2 errors | markers and empty country verified |
| FIX1_W / FIX123_W | F1 / F1 + F2 + F3 | 0 errors, 1 warning each | only the corbett2017 #3 locality changes in the derived files |
