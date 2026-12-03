---
title: Fresh-context audit of the lit author-affiliation batch lit_h89 (27 papers)
date: 2026-12-02
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h89/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 through D916 (D352-D369, D426, D442, D572, D756, D886, D888, D916); D247, D285, D287, D288, D301 from DevLog-008; format from the lit_h87 audit
verdict: GO with F1 (huang2015 block 1: slash-joined "Bell Laboratories/Alcatel-Lucent" kept whole as printed, D426 / lit_h13 form, maps to the curated era-specific org instead of the parent company); 178 slots audited, 178 recorded, 0 wrong slots, 0 wrong markers, 0 wrong place fields; 1 imprecise org split + note (huang2015, F1)
---

# Lit header batch audit: lit_h89 (2026-12-02)

## Scope

Batch lit_h89: 27 papers. Numbered blocks for 13 (alexander2018, pernice2012c, li2013e, marsili2013, padmaraju2012,
zhang2015b, epping2015a, epping2015, elshaari2016, burla2013, azzini2012, li2016, huang2015), single unmarked blocks
for 8 (bogaerts2020a, sabella2019, li2012d, frey2006, smit2019, blumenthal2020, liu2012a, li2011), IEEE prose
footnote statements for 6 (wang2019d, munoz2019, bahadori2019, pantouvaki2016, bogaerts2002, ong2013). 178 slots
(compare.csv), 9 papers `slots_from_header`; 196 rows. Restricted corpus: this record names only authors, orgs,
units, cities and countries; no paper text is quoted and no contact, street, building, P.O. box or postal text is
copied (such spans are named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h89 --corpus lit --codes <id>
  --pdf` (all 27); smit2019 also with `--pages 2 3`, elshaari2016 with `--pages 2` (cover pages). Output in the
  session scratchpad `h89_audit/show/` only. burla2013 and li2016 footnote targets read in `text.md` with addresses
  masked (marker 4 of Azaña opens a contact line; li2016 asterisk / dagger lines are contact lines at the end of the
  text).
- Per slot: printed name vs the `show` author list (or the header order for the 9 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statement subjects and coverage.
- Committed lit batches grepped for each form question: "single" blocks with `p.1 footnote` (20 committed: 2
  multi-author unmarked footnote blocks lee2012 / piggott2015, the rest the singular "The author is with" form,
  lit_h46 / h64 / h72 / h82-h87); lit_h24 zhou2025a (glued all-author statement with three clauses, unreadable, no
  rows); Bell Labs forms (Alcatel-Lucent + unit Bell Laboratories 8, Alcatel-Lucent Bell Laboratories 5, slash form
  "Bell Laboratories/Alcatel-Lucent" whole 1 in lit_h13, kept by the lit_h50 audit; registry alias
  `org_alcatel_lucent_bell_labs` for the slash string, org batch_10); Tyndall National Institute (locality Cork 28,
  "" 3); University of Sydney blocks without a city (locality "" 6); UC San Diego campus (locality La Jolla 15, San
  Diego 2); University of Maryland + campus College Park (31); IMB-CNM forms (lit_h85 rahim2019 prints no UAB);
  INRS forms; Kavli Institute at Cornell (org 2, unit 8); van der Tol slot precedent (lit_h08 ma2021 `slot: 7`,
  audited keep).
- All 196 rows of `header_rows.csv` read by paper: roles primary 179, additional 17, present address 0; basis
  printed 120, prose 50, single 26; grade A 196; locators `p.1 header` 134, `p.1 footnote` 53, `p.2 header` 6,
  `p.3 header` 3; org match name 138, alias 37, ror 8, alias:no_parenthetical 3, unmapped 10. `compare.csv`: 178
  `recorded`, 0 `no_header`, 0 `order_differs`, 0 present address.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, 3+-digit numbers, street,
  road, avenue, drive, boulevard, suite, building, room, hall, box, P.O., cedex, mail, phone, fax, and every street,
  building and postal token printed in this batch's blocks, searched by its printed spelling and not repeated
  here). Hits: the file header comment and type words in notes ("building name", "a mail code", "P.O. boxes",
  "street address(es)", "postal codes"). Places named in notes are cities / districts only (Highfield before
  Southampton, D366 district rule; Bellaterra after Cerdanyola del Vallès; Edinbugh). No contact, URL, postal code,
  street, building, P.O. box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h89_audit/probes/probe.py` + `v1.py`, `v2.py`, scratch `LIT_BASE`, `RunLog`
  redirected to `h89_audit/logs/`; 41 runs: 39 variants, one base write run, one fix write run). BASE_W: 0 errors,
  3 warnings (the 3 explicit slots), derived files byte-identical to the stamped ones. `scripts/ofc_headers.py`
  last modified 2026-12-02 01:41, before the extractor's stamped check (22:55); no checker change during the audit.
  md5 of every repo batch file identical before and after the audit; `check_stamp.txt` matches `headers.yaml`
  (sha256 d5d3992d...).

## Counts

| batch | papers audited / total | slots audited | ok | gap | imprecise | wrong |
|---|---|---|---|---|---|---|
| lit_h89 | 27 / 27 | 178 | 174 | 0 | 4 (huang2015 #1-#4, block 1 split, F1) | 0 |

- Papers ok 27, partial 0, unreadable 0; `slots_from_header` 9 (li2013e, li2012d, zhang2015b, epping2015a,
  epping2015, bogaerts2002, liu2012a, ong2013, huang2015: exactly the papers.csv rows with `n_authors_meta` 0);
  `author_list_differs` 0; explicit slots 3 (munoz2019 #2, #7; smit2019 #3; the 3 warnings); dropped markers 3
  (smit2019 #1 a, blumenthal2020 #1 a, burla2013 #6 4, all contact lines); present addresses 0; prose papers 6;
  7 unmapped org strings (10 rows).
- Per paper (slots / rows): bogaerts2020a 2 / 2; alexander2018 7 / 16; pernice2012c 2 / 2; wang2019d 7 / 7; li2013e
  7 / 8; marsili2013 11 / 11; sabella2019 1 / 1; padmaraju2012 5 / 6; li2012d 4 / 4; zhang2015b 20 / 20; munoz2019
  16 / 17; bahadori2019 4 / 4; frey2006 3 / 3; epping2015a 11 / 12; epping2015 9 / 10; smit2019 3 / 3;
  blumenthal2020 1 / 1; elshaari2016 4 / 6; pantouvaki2016 12 / 12; bogaerts2002 7 / 7; burla2013 6 / 6; liu2012a
  3 / 3; azzini2012 9 / 9; ong2013 3 / 3; li2016 3 / 4; huang2015 9 / 10; li2011 9 / 9.
- Privacy findings: 0. Notes: 26 correct, 1 imprecise (huang2015, F1).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (178) | 178 | 0 | 0 | 0 |
| markers (178) | 178 | 0 | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (196 rows) | 192 | 0 | 4 (huang2015 block 1, F1) | 0 |
| roles (primary / additional) | 196 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (27) | 26 | 0 | 1 (huang2015, F1) | 0 |

## Per-paper findings

- bogaerts2020a (2; single, `p.1 footnote`): the one footnote statement ("The authors are with") prints its subject,
  verb and first words without word spaces in both layers (confirmed). PRG, Ghent University - IMEC (dash kept, D426),
  Gent, BE. BO1 (recorded as prose P1): 4 errors, subject not readable in md and pdf, so prose cannot pass. BO2 (unit
  not printed): 2 errors, so the single block's fields are really verified on the glued line. See extractor call 1.
  ok.
- alexander2018 (7; printed): four Ghent blocks as printed (PRG + INTEC Department and IDLab + INTEC Department under
  Ghent University-imec; Liquid Crystals and Photonics Group + ELIS under Ghent University; NB-Photonics centre under
  Ghent University), Ghent, BE. Asterisk = equal contribution, dagger / double dagger = contact lines (symbols, no
  entry needed). AL1 (Verbist without 3) 3 errors. ok.
- pernice2012c (2; printed): KIT Institute of Nanotechnology, Karlsruhe, DE; Exeter School of Engineering, GB.
  Manuscript (running head). "Wolfram H.P. Pernice" vs list "Wolfram H. P. Pernice" matched. ok.
- wang2019d (7; prose): "The authors are with" Hewlett Packard Labs (unit), Hewlett Packard Enterprise, Palo Alto, US
  (one word per line in part). WA1 (Liang without P1) 3 errors. List slot 6 "Marco Fiorentino B" matched by name
  (D412 artefact candidate, not in the note; harmless). ok.
- li2013e (7; printed, slots from header): ORC, University of Southampton, GB; DSTO Electro-Optic Technology Group,
  Cyber and Electronic Warfare Division, city printed "Edinbugh" (copied as printed; LI1 "Edinburgh" 2 errors), AU.
  LT1 (Simakov without 2) 3 errors. ok.
- marsili2013 (11; printed): NIST, Boulder, US; JPL, Pasadena, US (street, mail code, state, postal code not
  recorded). MA1 (Shaw on 1) 2 errors. List full-name forms matched. ok.
- sabella2019 (1; single, `p.1 footnote`): "The author is with" Ericsson Research, Pisa, IT. SA1 (prose P1) 2 errors:
  the singular subject is still not read by the prose check, so the committed single-author form (lit_h46 / h64 / h72
  / h82-h87) is the only passing record. ok.
- padmaraju2012 (5; printed): Columbia EE, New York, US; Cornell ECE, Ithaca, US (a numbered building name after the
  university, not recorded); Kavli Institute at Cornell, Ithaca, US (own block, org: committed form). PD1 (Lipson
  without 3) 3 errors. Michal Lipson vs list Michal F. Lipson matched. ok.
- li2012d (4; single, slots from header): T. J. Watson Laboratory of Applied Physics, Caltech, Pasadena, US (lit_h17
  form). ok.
- zhang2015b (20; printed, slots from header): block 1 Tyndall National Institute with University College Cork
  (parent, not copied) and Ireland only: locality "" (no city printed outside the org name; 3 committed blocks), IE.
  ZH1 (locality Cork) and ZH2 (UCC in more_orgs) both 0 errors: review-only; the recorded values follow D288 and
  the parent rule. Block 2 ORC Southampton (district Highfield before the city, in the note per D366), GB; block 3
  Eblana Photonics Ltd., Dublin (postal district number not recorded), IE; block 4 OFS Denmark, Brøndby (street and
  postal code not recorded), DK. ok.
- munoz2019 (16; prose): six statements, subjects verified (MU5 Domínguez on P5: 5 errors). P1 Photonic IC-group at
  the Photonics Research Labs, UPV, Valencia, ES; P2 LioniX International, Enschede, NL; P3 LiGenTec SA, Lausanne, CH;
  P4 Instituto de Microelectrónica de Barcelona (IMB-CNM, CSIC) with Universitat Autònoma de Barcelona (UAB) printed
  after it as a second organization (more_orgs, two-org rule; UAB is not the parent of a CSIC institute), locality
  Cerdanyola del Vallès (first printed place; Bellaterra in parentheses after it, in the note), ES; P5 IMEC, Leuven,
  BE; P6 VLC Photonics S.L., Valencia, ES. MU3 (more_orgs dropped) and MU4 (locality Bellaterra) 0 errors:
  review-only, recorded values follow D285 / D288. Explicit slots: #2 "Paulus W. L. van Dijk" vs list "Paul W. L. van
  Dijk" (alternate form of the same given name, initials P. W. L. agree, statement prints "P. W. L. van Dijk"; D287);
  #7 "José David Doménech" vs list "David Doménech" (name-part variant, list drops the first given name; statement
  prints "J. D. Doménech"; D287 Seyed Morteza / Morteza class). MU1 / MU2 (no slot) 2 errors each, so both slots are
  required. Gloria Micó Cabanes vs list Gloria Micó matched by name (second family name). ok; D426 review list.
- bahadori2019 (4; prose): three statements, UIUC ECE Urbana, Colorado State ECE Fort Collins, Columbia ECE New
  York, all US. BH1 (Nikdast on P3) 5 errors. ok.
- frey2006 (3; single): NASA Goddard Space Flight Center, Greenbelt; the block prints a state and postal code and no
  country: country "" (FR1 US: 2 errors). Asterisk = contact line. ok.
- epping2015a (11; printed, slots from header): Twente MESA+, Enschede, NL; Institute of Applied Physics,
  Westfälische Wilhelms-Universität, Münster, DE (street not recorded; detached umlauts written); LioniX B.V. and XiO
  Photonics B.V., Enschede, NL (P.O. boxes not recorded). EP1 (Fallnich without 1) 2 errors. ok.
- epping2015 (9; printed, slots from header): Twente blocks 1 and 4 with the full printed unit chains (Laser Physics
  & Nonlinear Optics Group / XUV Optics Group, Faculty of Science and Technology, MESA+), LioniX BV, XiO Photonics BV,
  Enschede, NL. EQ1 (Lee without 4) 3 errors. ok.
- smit2019 (3; single, `p.3 header`): pages 1 (repository cover) and 2 (publisher cover, unmarked author names) are
  covers; the marked author line and the AFFILIATIONS block are on page 3. Institute for Photonic Integration (Former
  COBRA Institute), Technische Universiteit Eindhoven (building name and P.O. box after it, not recorded), Eindhoven,
  NL. Marker a on Smit = contact line, in `dropped_markers` (SM2 without it 2 errors). SM1 (`p.1 header`) 8 errors,
  SM4 (`p.2 header`) 4 errors: p.3 is the only passing locator. #3 "Jos van der Tol" vs list "J.J.G.M. van der Tol":
  SM3 (no slot) 2 errors; explicit slot per the lit_h08 ma2021 precedent (D287 missing middle initials, distinctive
  family name). ok.
- blumenthal2020 (1; single): "University of California at Santa Barbara" -> org University of California, campus
  Santa Barbara (D301 / D756 "at" form), ECE unit, locality Santa Barbara (printed after the campus), US; maps to
  org_ucsb. Marker a = contact line (BL1 without it 2 errors). ok.
- elshaari2016 (4; printed, `p.2 header`): page 1 is the IEEE Photonics Journal cover with unmarked names; the
  marked author line and blocks are on page 2 (EL1 `p.1 header` 12 errors). Kavli Institute of Nanoscience, Delft
  University of Technology, Delft, NL; Department of Applied Physics, Royal Institute of Technology (KTH), Stockholm,
  SE. ES1 (Zwiller on 1, 2) 2 errors. ok.
- pantouvaki2016 (12; prose): "The authors are with" the Interuniversity Microelectronics Center, city hyphenated
  across a line (Heverlee), BE. PA1 (Pantouvaki without P1) 3 errors. List forms (Srinivasan Ashwyn Srinivasan, Hong
  Tao Chen) matched by name. ok.
- bogaerts2002 (7; prose, slots from header): Ghent University—IMEC (em dash kept, D426) + Department of Information
  Technology (INTEC), Gent, BE; IMEC (with acronym) + Silicon Process Technology Division, Leuven, BE; MIT, Cambridge,
  US. BG1 (Bienstman on P1) 5 errors. ok.
- burla2013 (6; printed): INRS with the EMT centre printed after it (unit, committed form 2), Varennes, CA (street,
  province, postal code not recorded); Institute of Semiconductors, Chinese Academy of Sciences (printed name kept
  whole), Beijing, CN; UBC ECE, Vancouver, CA. Azaña's marker 4 opens a contact line (checked in text.md with
  addresses masked): `dropped_markers` (BU1 without it 2 errors). ok.
- liu2012a (3; single, slots from header): Stanford EE, Stanford, US. ok.
- azzini2012 (9; printed): Pavia Dipartimento di Fisica and Dipartimento di Ingegneria Industriale e
  dell'Informazione (accents written), IT; Glasgow School of Engineering, GB; Toronto Department of Physics and
  Institute for Optical Sciences (one printed unit segment), CA. AZ1 (Bajoni on 1) 3 errors. ok.
- ong2013 (3; prose, slots from header): "The authors are with" UCSD ECE: org University of California + campus San
  Diego, locality San Diego (printed once; lit committed form 2, O3), US. ON1 (country "") 0 errors (known gap). ok.
- li2016 (3; printed): NIST Center for Nanoscale Science and Technology, Gaithersburg, US; Maryland NanoCenter,
  University of Maryland + campus College Park (31 committed rows), US. LS1 (Li without 2) 3 errors. Davanço's
  detached cedilla written. ok.
- huang2015 (9; printed, slots from header): block 1 prints "Bell Laboratories/Alcatel-Lucent" as one slash-joined
  string, then a street, Holmdel, state, postal code, USA. The extractor split it into unit Bell Laboratories + org
  Alcatel-Lucent citing "earlier lit batches"; those are the comma form. The only committed slash form (lit_h13
  leonsaval2014) keeps the string whole (lit_h50 audit item 4: keep), D426 keeps dash / slash-joined joint names as
  printed, and org batch_10 curated the whole slash string as an alias of `org_alcatel_lucent_bell_labs`. HU1 / FIX1_W
  (whole string, no unit): 0 errors, rows map to `org_alcatel_lucent_bell_labs` by alias instead of the parent
  `org_alcatel_lucent`: F1. HU4 (Bell Laboratories org + Alcatel-Lucent more_orgs) also 0 errors (neutral; not
  chosen, not the printed form). Block 2 CREOL, The College of Optics and Photonics, UCF, Orlando, US; block 3 IPOS,
  School of Physics, The University of Sydney, Australia only: locality "" (HU2 Sydney 0 errors, review-only; "" per
  D288, 6 committed blocks); block 4 OFS, Norcross, US. HU3 (Leon-Saval on 1) 3 errors. Fix F1.
- li2011 (9; single): Oracle Labs (unit), Oracle, San Diego, US. List forms (Hiren D. Thacker, Ivan N. Shubin, J. E.
  Cunningham) matched. ok.

## Extractor calls (verified)

1. bogaerts2020a glued all-author footnote recorded `single` with `p.1 footnote` (lit_h24 zhou2025a recorded no rows):
   accepted. The text has exactly one block and the plural subject covers every author, so `single` yields exactly
   the rows a prose block would (BO1 shows prose cannot pass; BO2 shows the single block's unit is really located on
   the glued line). zhou2025a differs: three further "also with" clauses, which `single` cannot carry, so its no-row
   handling stays right. Consistent with the singular "The author is with" single form and the D572 single-with-
   locator form. Coordinator note: this extends `single` to a glued plural statement; a one-line contract bullet
   ("a glued all-author statement with one block and no clauses may be recorded single") would fix it as a rule (O1).
2. sabella2019 "The author is with" as single: confirmed (SA1 2 errors; committed form).
3. Hand-set slots munoz2019 #2 (Paulus / Paul) and #7 (José David / David), smit2019 #3 (Jos / J.J.G.M.): confirmed
   (MU1, MU2, SM3: each 2 errors without the slot; D287; lit_h08 ma2021 precedent).
4. Cover-page locators smit2019 `p.3 header`, elshaari2016 `p.2 header`: confirmed (SM1 8, SM4 4, EL1 12 errors).
5. Contact markers in `dropped_markers` (burla2013 Azaña 4, smit2019 / blumenthal2020 a): confirmed (BU1, SM2, BL1);
   each footnote is a contact line.
6. munoz2019 statement 4 IMB-CNM, CSIC org + UAB more_orgs, locality Cerdanyola del Vallès: confirmed (two printed
   organizations; first printed place; Bellaterra in the note).
7. Campus forms UC Santa Barbara (blumenthal2020), UC San Diego (ong2013), University of Maryland College Park
   (li2016): confirmed, map to org_ucsb, org_university_of_california_san_diego, org_university_of_maryland_college_park.
8. zhang2015b Tyndall parent not copied, empty locality: confirmed (D288, parent rule, 3 committed blocks).
9. huang2015 University of Sydney empty locality: confirmed. "Bell Laboratories/Alcatel-Lucent" as unit + org: not
   confirmed (F1).
10. li2013e city "Edinbugh" as printed: confirmed (LI1). frey2006 empty country: confirmed (FR1).
11. No street, building, postal code, P.O. box or e-mail text anywhere in the batch, notes included: confirmed.

## Fixes (exact YAML edits)

All in `data/_staging/people/lit_headers/lit_h89/headers.yaml`.

F1 (huang2015, D426 / lit_h13: slash-joined joint name kept whole as printed; rows map to the curated
`org_alcatel_lucent_bell_labs` alias). Line 385, replace

```
    - {marker: "1", basis: printed, org: "Alcatel-Lucent", unit: "Bell Laboratories", locality: "Holmdel", country: "US"}
```

with

```
    - {marker: "1", basis: printed, org: "Bell Laboratories/Alcatel-Lucent", locality: "Holmdel", country: "US"}
```

and in the note on line 383 replace

```
block 1 prints Bell Laboratories and Alcatel-Lucent joined by a slash (Bell Laboratories as unit, Alcatel-Lucent as org, earlier lit batches);
```

with

```
block 1 prints Bell Laboratories and Alcatel-Lucent joined by a slash (kept whole as printed, D426; lit_h13 form);
```

Probe of the batch with F1 applied (FIX1_W, write run on a scratch copy): 0 errors, 3 warnings (the explicit
slots); rows 196 (unchanged count); huang2015 #1-#4 block-1 rows now org "Bell Laboratories/Alcatel-Lucent", unit
empty, `org_alcatel_lucent_bell_labs` (alias); `compare.csv` header_org_ids change accordingly for huang2015 #1-#4
(outcomes unchanged: 178 recorded); `unmapped_orgs.csv` unchanged (7 strings). After applying, re-run
`uv run python scripts/ofc_headers.py check lit_h89 --corpus lit`.

No other fix: no slot, marker, role, locator, other block field or note is wrong.

## Observations (no YAML change)

- O1 bogaerts2020a sets a new use of `single` (glued plural statement, one block, no clauses). Accepted here; worth
  one contract line so later extractors do not split between this and the zhou2025a no-row handling.
- O2 Known checker gaps reconfirmed, all review-only: a printed country recorded empty passes (ON1); a city printed
  only inside the org name passes as locality (ZH1 Cork, HU2 Sydney); a dropped more_orgs member passes (MU3) or an
  added parent (ZH2); a second printed place passes as locality (MU4); dropping the dash-joined member passes (BO4,
  org "Ghent University" only).
- O3 UCSD locality: ong2013 records San Diego (the campus place, printed once), the committed majority is La Jolla
  where printed. Both follow D288 for their print; same open question as the lit_h87 O3 campus-locality rule.
- O4 The committed comma form "Bell Laboratories, Alcatel-Lucent" (org Alcatel-Lucent + unit Bell Laboratories, 8
  rows) maps to the parent `org_alcatel_lucent`, while the slash and one-string forms map to
  `org_alcatel_lucent_bell_labs`. Org-round question whether unit Bell Laboratories under Alcatel-Lucent should map to
  the era-specific org; not a batch issue.
- O5 `show` terminal output leaves a phone / fax number (frey2006) and wrapped local-part fragments (sabella2019,
  munoz2019) unmasked; scratchpad only, nothing reaches the batch (h81 O4, D659).

## Lists for the coordinator

- D426 review list: munoz2019 #2 Paulus / Paul W. L. van Dijk, #7 José David / David Doménech; smit2019 #3 Jos /
  J.J.G.M. van der Tol (precedent lit_h08 ma2021).
- D412 author-list correction candidate: wang2019d #6 "Marco Fiorentino B".
- Org round (7 unmapped strings, 10 rows; unchanged by F1): Colorado State University (bahadori2019); Defence Science
  and Technology Organisation (li2013e); Kavli Institute at Cornell (padmaraju2012); NASA Goddard Space Flight Center
  (3 rows, frey2006); OFS Denmark (zhang2015b); Universitat Autònoma de Barcelona (UAB) (munoz2019); Westfälische
  Wilhelms-Universität (2 rows, epping2015a).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE_W | none | 0 errors, 3 warnings; derived files byte-identical to the stamped ones | batch as written |
| HU1 / FIX1_W | F1 (huang2015 slash string whole) | 0 errors, 3 warnings; rows map to org_alcatel_lucent_bell_labs | F1 passes |
| HU4 | Bell Laboratories org + Alcatel-Lucent more_orgs | 0 errors | neutral alternative, not the printed form |
| HU2 / HU3 | Sydney locality / Leon-Saval on 1 | 0 / 3 errors | review-only locality; markers verified |
| BO1 / BO2 / BO3 / BO4 | prose P1 / unit not printed / locality Ghent / org Ghent University only | 4 / 2 / 0 / 0 errors | prose impossible; single block verified; place and joint-name gaps |
| SA1 | sabella2019 prose P1 | 2 errors | singular subject unread; single required |
| SM1 / SM4 / SM2 / SM3 | p.1 header / p.2 header / no dropped a / no slot | 8 / 4 / 2 / 2 errors | cover locator, contact marker, explicit slot verified |
| EL1 / ES1 | p.1 header / Zwiller on 1, 2 | 12 / 2 errors | cover locator and markers verified |
| MU1 / MU2 / MU5 | no slot 2 / no slot 7 / Domínguez on P5 | 2 / 2 / 5 errors | explicit slots required; subjects verified |
| MU3 / MU4 | UAB more_orgs dropped / locality Bellaterra | 0 / 0 errors | review-only |
| BU1 / BL1 | no dropped 4 / no dropped a | 2 / 2 errors | contact markers verified |
| ZH1 / ZH2 | Tyndall locality Cork / UCC more_orgs | 0 / 0 errors | review-only; recorded values follow D288 / parent rule |
| LI1 / FR1 / ON1 | Edinburgh / frey2006 country US / ong2013 country "" | 2 / 2 / 0 errors | as-printed city and empty country verified; empty-country gap |
| AL1 / LT1 / PD1 / LS1 / AZ1 / MA1 / EP1 / EQ1 | one marker removed or moved | 3 / 3 / 3 / 3 / 3 / 2 / 2 / 3 errors | printed markers verified |
| BH1 / BG1 / PA1 / WA1 | prose author moved or unmarked | 5 / 5 / 3 / 3 errors | statement subjects and coverage verified |
