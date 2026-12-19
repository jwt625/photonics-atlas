---
title: Fresh-context audit of the lit author-affiliation batch lit_h135 (21 papers)
date: 2026-12-19
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, three page-1 renders, probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h135/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011; committed batches as precedents
verdict: GO with F1-F3 (field fixes, each following committed precedents of the same print) and optional N1 (note); 122 of 122 slots checked; 140 rows now, 134 after the fixes, unmapped org strings 2 -> 0; 0 wrong names, slots, markers, units, places, countries or roles
---

# Lit header batch audit: lit_h135 (2026-12-19)

## Scope and method

- 21 papers: 20 `ok`, 1 `partial` (rao2017a); 11 `slots_from_header`; 122 authors / slots (121 recorded, 1 no_header),
  44 blocks, 140 rows. Paper order equals papers.csv.
- Every paper printed with `ofc_headers.py show lit_h135 --corpus lit --codes <id> --pdf` (dumps in the session
  scratchpad `h135_audit/show/`); author line, markers and blocks read in both layers. Page-1 renders of
  sekoguchi2014 (marker 5 target), rao2017a (footnote statements) and fontaine2012 (block layout).
- Probes on scratch copies (`h135_audit/probe.py`, `mk.py`, `mkfixn.py`). BASE: 0 errors, 0 warnings; the three
  derived CSV files and check_stamp.txt byte-identical to the batch; check_stamp matches headers.yaml (sha256
  0536dbfb...); batch md5 unchanged after the audit.
- Address / contact scan of all six batch files: no street, building, postal code, P.O. box, mail-stop code, e-mail,
  phone or URL, notes included (only the type words "street address", "postal code", "mail stop", "prefecture").

## Counts

| field | ok | to fix |
|---|---|---|
| name / slot / order (122) | 122 | 0 |
| markers incl. dropped_markers (122 authors) | 122 | 0 |
| blocks: unit, locality, country, role, locator, clause (44) | 44 | 0 |
| blocks: org / more_orgs / campus (44) | 41 | 3 (fontaine2012 b1 F1, hummon2018 b2 F2, savchenkov2007 F3) |
| notes (21) | 17 | 4 (F1, F2, F3 note parts; N1 optional) |

- Rows (BASE): primary 127, additional 13; basis printed 89, single 42, grouped 8, prose 1; all grade A; match name
  109, alias 15, name:no_parenthetical 6, ror 5, unmapped 5 (2 org strings). After F1-F3: 134 rows (primary 121,
  additional 13; printed 87, single 38), unmapped 0.
- Header-slot counts, counted on the page (11 papers, 57 names): kippenberg2007 2, luo2011 5, fontaine2012 4,
  sekoguchi2014 4, fukuda2008a 6, luo2010 7, xiao2007a 3, absil2015a 7, xiao2007 4, barwicz2004 7, dumon2006 8. All
  agree with the YAML and the notes.

## Findings per paper

- rao2017a (2, list; partial): ruling 1. Author 1 statement P1 (UCF, CREOL / College chain, Orlando, US) ok;
  membership designations ignored. ok as recorded.
- kippenberg2007 (2, header): Max Planck Institut für Quantenoptik, Garching, DE / Caltech, Pasadena, US. ok.
- grassani2015 (8, list): capitals author line; Strain 2,3 and Bajoni 5 (asterisk = corresponding author line) as
  printed; block 4 prints a street and the province only, locality "" correct (probe GR_toronto passes only because
  Toronto is inside the org name, checker gap of D727 class; keep empty). Galli / Sipe list forms match. ok.
- luo2011 (5, header): Cornell ECE 1, Kavli Institute 2 (Lipson 1,2). ok.
- fontaine2012 (4, header): names and markers ok; block 2 prints no city (The University of Sydney, Australia),
  locality "" correct (FO_sydney passes only via the org name). Block 1: F1.
- sekoguchi2014 (4, header): markers 1 / 2,3 / 1 / 1,4,5; render confirms marker 5 points to a contact line (dropped,
  contact footnote; SE_keep5 fails with 2 errors). Block 2 research center and organization before Osaka Prefecture
  University, Sakai; block 3 PRESTO after the Japan Science and Technology Agency, Kawaguchi. ok; note N1.
- liu2014b (10, list): Purdue ECE / Birck, markers as printed. ok.
- qiu2013 (8, list): Zhejiang Hangzhou / Longyan / Miami Coral Gables; Qiu 1,2, Jiang 3. ok.
- hummon2018 (11, list): markers as printed; NIST (NIST) Boulder, NIST CNST Gaithersburg, Texas Tech Lubbock ok.
  Block 2: F2. Westly / Fredrick / Srinivasan list forms (middle initials) match by name.
- savchenkov2007 (4, list): single unmarked block, no country printed (SV_us fails); mail stop and street not recorded.
  Org form: F3.
- sodagar2014 (4, list), wood2011 (3, list): single blocks, Georgia Tech ECE Atlanta / The Ohio State University
  Electroscience Laboratory chain, Columbus (no campus, as the 7 committed OSU blocks). ok.
- sun2008a (7, list): MIT DMSE Cambridge with country "" (state only printed; SU_us fails); BAE Systems, unit
  Semiconductor Technology Center, Manassas, US. Pomerene 2, the rest 1. ok.
- fukuda2008a (6, header): single block NTT Microsystem Integration Laboratories, Atsugi-Shi as printed, JP; district
  and prefecture not recorded (org form as the 6 committed blocks printing only the laboratory). ok.
- djordjevic2013 (8, list): ruling 3. Intel Corporation, Santa Clara, US. Cheung printed "Stanley T. S.", list
  "Stanley S." (missing initial, matched by name, no warning). ok.
- luo2010 (7, header): Cornell 1, UC Davis 2 (campus Davis), Kavli 3; Lipson 1,3. ok.
- xiao2007a (3, header), absil2015a (7, header), xiao2007 (4, header), barwicz2004 (7, header): single unmarked
  blocks (Southeast University lab and department chain, Nanjing; imec, Leuven; Purdue Birck, West Lafayette; MIT RLE,
  Cambridge, US). ok.
- dumon2006 (8, header): ruling 4. ok.

## Rulings on the extractor's calls

1. rao2017a author 2 partial: confirmed. The statement prints CREOL and the College, then an "and also with" clause
   (department), and the university with its place once after the clause (render checked). Probes: P2 with UCF as org
   fails (RA_ucf, org / locality / country not inside the block, 6+ errors); dropping P2 fails (RA_noP2, D354 / D361);
   making author 2 readable passes (RA_readable) but would emit CREOL rows with no place, a wrong org. Leaving the
   author unreadable with the values in the note is the committed G3 form (lit_h17 foster2006, lit_h22, lit_h44,
   lit_h109 xu2009 / zhu2009). The P2 placeholder (CREOL as org, College in more_orgs) derives no rows.
2. Header slot counts (11 papers) and the dumon2006 grouping: confirmed on the page (counts above).
3. djordjevic2013 doubled "of" (DJ_oneof fails: the block is not found) and UC Davis with campus Davis (34 committed
   campus Davis blocks; DJ_nocampus passes but leaves the rows unmapped): confirmed.
4. dumon2006 grouped (D368): authors 1-5 above the Ghent University - IMEC block (Gent), authors 6-8 above the
   Interuniversity MicroElectronics Center block (Leuven); dash-joined joint org kept as printed (D416 (5)). Confirmed.
5. sekoguchi2014 marker 5 dropped as a contact footnote: confirmed on the render.
6. Empty city / country fields: grassani2015 block 4, fontaine2012 block 2, sun2008a block 1 country, savchenkov2007
   country: confirmed (no city / country printed in the block).
7. Unmapped "Bell Laboratories" and "University of Colorado": not confirmed as final; both are recording forms that the
   committed precedents for the same print do not use (F1, F2). After F1-F3 no unmapped string remains.
8. savchenkov2007 "JPL + Caltech as two organizations": not confirmed (F3).

## Fixes

- F1 fontaine2012 block 1 (field, note; 2 rows). The page prints "Bell Laboratories, Alcatel-Lucent, <street>,
  Holmdel, ..." in the header; the same print is committed as org Alcatel-Lucent with unit Bell Laboratories in lit_h86
  randel2011 and lit_h134 guan2013 (and the "Bell Labs, Alcatel-Lucent" form in lit_h90 dong2012, lit_h98 zhu2011,
  lit_h111 dong2012a). The extractor's form emits an unmapped "Bell Laboratories" row plus an Alcatel-Lucent row per
  author. Replace

      - {marker: "1", basis: printed, org: "Bell Laboratories", more_orgs: ["Alcatel-Lucent"], locality: "Holmdel", country: "US"}

  with

      - {marker: "1", basis: printed, org: "Alcatel-Lucent", unit: "Bell Laboratories", locality: "Holmdel", country: "US"}

  and in the note replace

      block 1 prints Bell Laboratories and Alcatel-Lucent (two organizations)

  with

      block 1 prints Bell Laboratories before Alcatel-Lucent (Bell Laboratories recorded as the unit, as lit_h86 randel2011 and lit_h134 guan2013)

- F2 hummon2018 block 2 (field, note; 3 rows now mapped). The block prints "Department of Physics, University of
  Colorado, Boulder, Colorado ..., USA": the same print is committed with campus Boulder (D301) in moille2019 (lit_h105
  audit F1), hickstein2017 and nader2025, and the D301 campus form is the standing ruling for University of Colorado.
  Replace

      - {marker: "2", basis: printed, org: "University of Colorado", unit: "Department of Physics", locality: "Boulder", country: "US"}

  with

      - {marker: "2", basis: printed, org: "University of Colorado", campus: "Boulder", unit: "Department of Physics", locality: "Boulder", country: "US"}

  and replace the note

      note: "author line printed in capitals; asterisk marks the corresponding author; states and postal codes not recorded"

  (hummon2018 only) with

      note: "author line printed in capitals; asterisk marks the corresponding author; block 2 prints University of Colorado, Boulder (campus Boulder, D301); states and postal codes not recorded"

- F3 savchenkov2007 (field, note; 4 Caltech rows removed). "Jet Propulsion Laboratory, California Institute of
  Technology" is committed with JPL as the org and the parent not copied (D416; lit_h88 kudelin2024, lit_h102 ma2017a,
  lit_h114 wu2024b, lit_h117 galiev2020 fixes, 11+ earlier JPL blocks). Replace

      - {marker: "", basis: single, org: "Jet Propulsion Laboratory", more_orgs: ["California Institute of Technology"], locality: "Pasadena", country: ""}

  with

      - {marker: "", basis: single, org: "Jet Propulsion Laboratory", locality: "Pasadena", country: ""}

  and in the note replace

      the Jet Propulsion Laboratory and the California Institute of Technology are printed as two organizations

  with

      the Jet Propulsion Laboratory is printed with the California Institute of Technology after it (parent not copied, as the earlier JPL blocks, D416)

- N1 (optional) sekoguchi2014 note: the asterisk of author 2 points to a contact line; no "corresponding author" wording
  is printed (render). Replace

      asterisk marks the corresponding author; marker 5 of author 4

  with

      asterisk of author 2 points to the second contact line; marker 5 of author 4

F1-F3 with N1 (probe FIXN): 0 errors, 0 warnings, 134 rows, unmapped_orgs.csv empty; header_rows.csv changes only in
the fontaine2012 (4 rows -> 2), hummon2018 (3 rows, "University of Colorado, Boulder" -> org_university_of_colorado_boulder)
and savchenkov2007 (4 Caltech rows removed) rows; compare.csv changes only in the same 7 slots. Note parts alone leave
all three CSV files unchanged (FIX vs FIXN byte-identical). After the edit rerun `check lit_h135 --corpus lit` so the
stamp and the derived files match.

## Observations (no YAML change)

- O1 The 11 `slots_from_header` papers have no metadata author list; the merge treats such slots as flagged (D352).
- O2 Checker gaps seen again (D727 class): a locality accepted when the city is printed only inside the org name
  (GR_toronto, FO_sydney).
- O3 rao2017a stays on the G3 re-record list (shared org printed once after an "and also with" clause); the note holds
  the values for re-recording.
- O4 The `show` view leaves one website URL line unmasked in fukuda2008a (display only; nothing reaches the batch files).

## Probe table

| probe | change | result |
|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived files byte-identical |
| FB / HU / SA | F1 / F2 / F3 alone | 0 errors each; 138 / 140 / 136 rows |
| FIX / FIXN | F1-F3 / plus note parts and N1 | 0 errors, 134 rows, 0 unmapped; CSV files identical between the two |
| RA_ucf | rao2017a P2 as UCF block, author 2 readable | errors (org, locality, country outside P2; segment) |
| RA_ucfunit | P2 College as unit instead of more_orgs | 0 errors (no rows either way) |
| RA_readable | author 2 readable, P2 as recorded | 0 errors, but CREOL rows without place (rejected) |
| RA_noP2 | statement block dropped | errors (D354, D361) |
| SE_keep5 | sekoguchi2014 dropped marker 5 removed | 2 errors (D286d) |
| GR_toronto / FO_sydney | locality Toronto / Sydney | 0 errors each (checker gap; keep empty) |
| SU_us / SV_us | country US where none printed | 2 errors each |
| DJ_oneof / DJ_nocampus | single "of" / no campus | 2 errors / 0 errors, unmapped |

## Verdict

GO after F1-F3. Every name, slot, marker, unit, place, country and role matches the page; the rao2017a partial call,
the 11 header-slot counts, the dumon2006 grouping, the sekoguchi2014 dropped marker, the empty fields, the doubled
"of" and the UC Davis campus hold. F1-F3 align three org forms with committed precedents for identical prints and
remove both unmapped strings; N1 is an optional note wording.
