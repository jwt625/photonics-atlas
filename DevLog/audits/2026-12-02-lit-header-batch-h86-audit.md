---
title: Fresh-context audit of the lit author-affiliation batch lit_h86 (29 papers)
date: 2026-12-02
mode: read-only on the batch (wrote only this record and scratchpad show dumps / page render / probes; headers.yaml, derived files, scripts, tests, people and registry data not edited; checker run only on scratch copies of the batch and of the checker, with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h86/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit bullets of 2026-12-01 included); DevLog-011 D352-D354, D361, D366, D368, D369, D380, D410, D426, D442, D742, D756, D779, D868, D882, D886, D888; D249, D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h81 audit
verdict: GO with F1 (besse1994 note precedent reference); F2 (rabiei2002 present-address block P4) applies only once the pronoun-subject checker change now in the working tree is in place; 195 slots audited, 192 recorded + 3 no_header (besse1994 #1-#3, correct G6 handling); 0 wrong fields, 0 wrong slots; 1 missing row by a checker gap (rabiei2002 #4 present address, F2); 1 imprecise note (besse1994, F1); 1 coordinator question (Q1, besse1994 location code in skip_between)
---

# Lit header batch audit: lit_h86 (2026-12-02)

## Scope

Batch lit_h86: 29 papers (numbered or single blocks for 16, among them the Nature-letter foot blocks of ghelfi2014
and the arXiv / preprint headers of pfeiffer2017 and ye2021a; IEEE prose footnote statements for 12 (chin1998,
he2018a, doerr2005a, rabiei2002, sun2018a, little1997a, besse1994, xu2014, laere2009, xu2018c, little2000,
doany2010); one grouped layout (tai2004)); 195 slots (compare.csv), 11 papers
`slots_from_header`; 216 rows. Restricted corpus: this record names only authors, orgs, units, cities and countries;
no paper text is quoted and no contact, street, building, site, room, postal or box text is copied (such spans are
named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h86 --corpus lit --codes <id> --pdf`
  (all 29; output in the session scratchpad `h86_audit/show/` only). besse1994 page 1 rendered with pdftoppm at 200
  dpi (scratchpad `h86_audit/render/`) and the footnote and author line looked at. Symbol-mark targets checked in
  `text.md` with contact tokens masked (pfeiffer2017 asterisk = contact line on a later page; liu2017b, randel2011,
  han2018a asterisk lines are contact lines without a label).
- Per slot: printed name vs the `show` author list (or the header order for the 11 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, skip_between, city,
  country); role; locator; notes; prose statements (subject names, was / is now / pronoun statements, clause
  coverage).
- Committed lit batches grepped for each form question: Bell Labs blocks (Lucent Technologies / Alcatel-Lucent with
  unit Bell Laboratories: 2 + 6 committed prose blocks outside this batch; the joined form only where printed as one
  name), `skip_between` entries (building names, "<postal box>", lit_h65 secretariat code, lit_h75 division number,
  lit_h84 mail code, lit_h60 zheng2023a span holding a unit), G6 records (lit_h43 chen2022d, lit_h60 zheng2023a,
  lit_h70 levy2011), City University of Hong Kong localities (17 "Kowloon" / HK committed outside this batch), Scotland -> GB (lit_h18,
  lit_h57), "Jr." name forms (9 committed outside this batch, all without the comma), Imperial College London (no other committed
  block).
- All 216 rows of `header_rows.csv` read by paper: roles primary 192, additional 24, present address 0; basis printed
  113, prose 72, single 24, grouped 7; grade A 216; locators `p.1 header` 129, `p.1 footnote` 87; org match name 156,
  alias 29, ror 13, unmapped 18. `compare.csv`: 192 `recorded`, 3 `no_header` (besse1994 #1-#3); `order_differs`
  false on all 195. Empty country 7 rows (xu2008a 3, soltani2007 3, rabiei2002 #4), empty locality 5 rows
  (zhang2019j 3, sibson2017 #3 block 2, rabiei2002 #4).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, 3+-digit numbers, street, road,
  avenue, drive, expressway, lane, suite, building, room, hall, box, P.O., cedex, mail, phone, fax, postal, park,
  US state and Canadian / Australian province abbreviations, and every street, building, site, district, room and
  postal token printed in this batch's blocks, searched by its printed spelling and not repeated here). Hits: file
  comments; type words in notes ("street address", "postal code(s)", "state(s)", "province", "territory", "district
  name", "ward name", "building name", "business incubator", "science park", "building and room code", "location
  code", "contact line"); "California", "Maryland", "Georgia", "Massachusetts" only inside org / unit names;
  "Montreal" only as a city; years in notes (1994, 2026). One location code: besse1994 P1 `skip_between` (Q1; absent
  from every derived file). No contact, URL, postal code, street, box or e-mail text anywhere, notes included.
- Institutional download stamps on page 1 (11 IEEE papers) name a university; not recorded anywhere (0 hits in the
  YAML and rows).
- Checker state: `scripts/ofc_headers.py` and `tests/test_lit_headers.py` were edited in the working tree by another
  stream during this audit (mtimes 01:26:46 and 01:29:35; a record-side `pronoun_end` subject rule for rabiei2002 /
  piels2013, test `test_pronoun_after_place_period`). A first probe pass (01:24-01:31) overlapped that edit and
  showed a transient rabiei2002 D361 error in most variants; it is discarded. All probes below ran on frozen scratch
  copies: `pre` (the frozen copy with the record-side call reverted, i.e. the logic the extractor's check used),
  `frozen` (working tree at 01:26:46, md5 04256db7...; unchanged at the end of the audit), `cov` (frozen plus the
  same rule in the D361 coverage scan) and `rx` (pre plus a pronoun period in `PROSE_CUT_RE`).
- Probes (`h86_audit/probes/probe.py`, `variants.py`, `runset.sh`, `probe_all.py`; 60 runs: base write runs on `pre`
  and `frozen`, 41 field variants, 7 rabiei2002 variants, 2 `rx` runs, 4 fix runs, 4 `check all --corpus lit
  --dry-run` runs). Batch as written: 0 errors, 2 warnings (randel2011 / morrison2017 explicit slots) on `pre` and
  `frozen`; scratch write-run derived files byte-identical to the stamped `header_rows.csv`, `compare.csv`,
  `unmapped_orgs.csv`, `check_stamp.txt` (sha256 6ad84000...). md5 of every repo batch file identical before and
  after the audit; the only lit_h86 logs in the repo `logs/` are the extractor's two check runs (01:16, 01:18).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | imprecise | wrong |
|---|---|---|---|---|---|---|
| lit_h86 | 29 / 29 | 195 | 191 | 4 (besse1994 #1-#3 G6; rabiei2002 #4 present address, checker gap, F2) | 0 | 0 |

- Papers ok 28, partial 1 (besse1994), unreadable 0; `slots_from_header` 11 (chin1998, pfeiffer2017, notomi2008,
  ghelfi2014, doerr2005a, tai2004, xu2008a, mckinnon2009, rabiei2002, little1997a, soltani2007: exactly the
  papers.csv rows with `n_authors_meta` 0); `author_list_differs` 1 (ye2021a); explicit slots 3 (randel2011 #9,
  morrison2017 #10, ye2021a slot 0); order warnings 0; present addresses 0 rows (1 printed, not recordable under the
  current checker: rabiei2002); dropped markers 1 (sibson2017 #1 marker 3, contact footnote); grouped papers 1; prose
  papers 12; unreadable authors 3 (besse1994 #1-#3); 6 unmapped org strings (18 rows).
- Per paper (slots / rows): chin1998 2 / 2; pfeiffer2017 4 / 4; he2018a 8 / 8; notomi2008 3 / 6; ghelfi2014 14 / 15;
  doerr2005a 7 / 7; ye2021a 5 / 5 (+1 header-only author, slot 0, no row); han2018a 4 / 4; liu2017b 13 / 13; tai2004
  7 / 7; xu2008a 3 / 3; mckinnon2009 9 / 9; wang2017e 7 / 7; rabiei2002 4 / 4; yang2018c 7 / 14; sun2018a 6 / 6;
  little1997a 2 / 2; soltani2007 3 / 3; randel2011 10 / 10; morrison2017 12 / 18; zhang2019j 9 / 14; besse1994 5 / 2;
  xu2014 10 / 10; laere2009 6 / 6; sibson2017 6 / 7; xu2018c 8 / 8; little2000 4 / 5; zhang2021f 5 / 5; doany2010
  12 / 12.
- Privacy findings: 0 contact / street / postal / box / e-mail; 1 location code held in `skip_between` (Q1). Notes: 28
  correct, 1 imprecise (F1); optional wording N1.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (195) | 195 | 0 | 0 | 0 |
| markers (192 readable authors) | 192 | 3 (besse1994 #1-#3 unreadable) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (216 rows) | 216 | 1 missing row (rabiei2002 #4 present address, F2); besse1994 P1 rows withheld (3) | 0 | 0 |
| roles (primary / additional / present address) | 216 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (29) | 28 | 0 | 1 (besse1994 precedent reference, F1) | 0 |

## Per-paper findings

- chin1998 (2; prose, slots from header): "The authors are with" Northwestern ECE + McCormick School of Engineering
  (unit chain, hyphenated across a line), Evanston, US (state and postal code not recorded). ok.
- pfeiffer2017 (4; single, arXiv, slots from header): EPFL (acronym kept), Lausanne, CH. Daggers = equal
  contribution (printed legend); the asterisk's target is a contact line on a later page: "corresponding author" in
  the note is the usual reading (O5). ok.
- he2018a (8; prose): SJTU State Key Laboratory of Advanced Optical Communication Systems and Networks + Department of
  Electronic Engineering, Shanghai, CN. Membership designations in the author line. ok.
- notomi2008 (3; printed, slots from header): NTT Basic Research Laboratories (unit), NTT Corporation, Atsugi, JP;
  CREST (unit), Japan Science and Technology Agency, Kawaguchi, JP (a district name printed before the city, note
  by type; NO1 district as locality 0 errors: review-only, D366 form is right). Street and postal codes not recorded.
  ok.
- ghelfi2014 (14; printed, Nature letter foot blocks, slots from header): CNIT National Laboratory of Photonic
  Networks, Pisa, IT; Scuola Superiore Sant'Anna TeCIP Institute (curly apostrophe as printed), Pisa, IT; CNIT
  National Laboratory of Radars and Surveillance Systems, Pisa, IT; University of Pisa Department of Information
  Engineering, Pisa, IT. Locator `p.1 footnote` on all four. GH1 (Berizzi without 4) 3 errors. ok.
- doerr2005a (7; prose, slots from header): call 3. Bell Laboratories (unit), Lucent Technologies, Holmdel, US.
  ok.
- ye2021a (5 + 1; single, preprint): call 4. Chalmers Department of Microtechnology and Nanoscience, Gothenburg, SE
  (postal code before the city not recorded). Asterisk = contact line. ok.
- han2018a (4; printed, capitals): call 3. Block 1 University of California + campus San Diego, ECE, La Jolla, US;
  block 2 printed without the comma (isichenko2023a form), California Institute for Telecommunications and
  Information Technologies, La Jolla, US. HA1 (whole org string) and HA2 (locality San Diego) 0 errors
  (review-only, D301 / D288); HA3 (Alic on 1) 3 errors. ALIC vs list Alić matched. ok.
- liu2017b (13; printed, capitals): Tsinghua unit chain as printed (slash kept), Beijing, CN; Institute of
  Semiconductors, Chinese Academy of Sciences with the R&D centre as unit, Beijing, CN. Asterisk line is a contact
  line without label (O5). ok.
- tai2004 (7; grouped, slots from header): call 3. Three author groups each above its own block: G1 Southampton ORC,
  G2 Mesophotonics Limited, G3 Southampton School of Physics and Astronomy, all Southampton, GB. District, incubator,
  science-park, street and postal tokens not recorded; the note names them by type. TA1 / TA2 / TA3 (an author moved
  to another group) 2 / 2 / 4 errors. ok.
- xu2008a (3; single, slots from header): Hewlett-Packard Labs, Palo Alto, country "" (state only; XA1 US 2
  errors). ok.
- mckinnon2009 (9; single, slots from header): NRC Canada Institute for Microstructural Sciences, Ottawa, CA. Delâge
  written with the intended letter (D282). ok.
- wang2017e (7; printed, capitals): SJTU SKL + EE, Shanghai, CN; USST Shanghai Key Lab of Modern Optical System,
  Shanghai, CN. ok.
- rabiei2002 (4; prose, slots from header): call 2. P1 Rabiei, Steier USC EE, Los Angeles, US; P2 Zhang "was with"
  USC Chemistry, Los Angeles, US; P3 Dalton "was with" USC Chemistry, no city or country printed (RA2 Los Angeles /
  US 4 errors); the following "He is now with" statement (University of Washington, Department of Chemistry,
  Seattle, US) is not recorded. RA3 (Zhang / Dalton swapped) 8 errors. Rows recorded are ok; the present address is
  F2.
- yang2018c (7; printed, capitals): IOS CAS State Key Laboratory of Integrated Optoelectronics, Beijing, CN; UCAS
  College of Materials Science and Opto-Electronic Technology, Beijing, CN; all carry 1 + 2. ok.
- sun2018a (6; prose): "the Intel Corporation" recorded as "Intel Corporation" (the article belongs to the verb
  phrase, as in 35 committed blocks), Santa Clara, US. ok.
- little1997a (2; prose, slots from header): MIT with the RLE "and the" EECS chain as printed, Cambridge, US. ok.
- soltani2007 (3; single, slots from header): Georgia Tech ECE, Atlanta, country "" (state only; SO1 US 2 errors).
  ok.
- randel2011 (10; printed): calls 3 and 5. Bell Laboratories (unit), Alcatel-Lucent, Holmdel, US; OFS, Norcross,
  US. "Robert Lingle Jr." without the printed comma is the only passing form (RN4 with comma 1 error: punctuation in
  name) and the form of all 9 other committed "Jr." names. List forms Roland R. Ryf, Cristian Bolle, D. W. Peckham, R.
  Lingle matched by name. ok.
- morrison2017 (12; printed, capitals): call 5. Sydney CUDOS + School of Physics; Sydney AINST; RMIT CUDOS + School
  of Engineering, Melbourne; ANU CUDOS + Laser Physics Centre + RSPE, Canberra; all AU. ok.
- zhang2019j (9; printed, capitals): call 3. NPL (acronym kept), Teddington, GB; Heriot-Watt University, Edinburgh,
  "Scotland" -> GB (ZH3 invalid code 3 errors; ZH1 country "" 0 errors, known empty-country gap); Imperial College
  London with locality "" (only a postal code and the country follow the name; ZH2 London 0 errors, the
  city-inside-org gap). ok.
- besse1994 (5; partial, prose): call 1. Q1. ok as partial.
- xu2014 (10; prose): P1 NRC Canada with Information and Communication Technologies as unit, Ottawa, CA; P2
  Southampton ORC, Southampton, GB; P3 PRG + Department of Information Technology, "Ghent University - imec"
  (dash-joined, D426), Ghent, BE; P4 imec, Leuven, BE. XU1 (Selvaraja on P3) 5 errors. Note wording N1 (optional). ok.
- laere2009 (6; prose): Ghent University INTEC (acronym kept in the unit), Ghent, BE. Günther vs list G. Roelkens
  matched. ok.
- sibson2017 (6; printed, capitals): call 3. Block 1 Bristol unit chain as printed, Bristol, GB (a building name and
  a street after the university not recorded, note by type); block 2 prints no city: locality "" (SI2 Bristol 0
  errors, city-inside-org gap). Marker 3 targets a contact line: `dropped_markers` (SI1 without it 2 errors). SI3
  (Stanisic without 2) 3 errors. ok.
- xu2018c (8; prose): McGill Photonic Systems Group + ECE, Montreal, CA. ok.
- little2000 (4; prose): call 3. P1 MIT (M.I.T.) RLE, Cambridge, US + clause P2 University of Maryland, campus College
  Park, Laboratory for Physical Sciences, College Park, US; P3 NIST, Gaithersburg (hyphenated across a line), US; P4
  Kanagawa Academy of Science and Technology, Kawasaki, JP (a site-and-room code and a ward name not recorded; note by
  type). LI1 (clause block dropped) 0 errors: the known missing-clause gap (D742 O1), so the clause record is a
  reading, and it is right; LI2 (no campus) 0 errors (review-only); LI3 (Chu on P4) 7 errors. ok.
- zhang2021f (5; printed, review): HyperLight, Cambridge, US; CityU EE & SKL THz (unit), Kowloon, "Hong Kong, China"
  -> HK (as 17 committed blocks; ZF1 CN 0 errors, the known HK / CN gap); Harvard SEAS, Cambridge, US. ok.
- doany2010 (12; prose): P1 nine authors (author 11 Kash printed after Jahnes in the statement) IBM Thomas J. Watson
  Research Center, Yorktown Heights, US; P2 Zhang, Singer, Kopp Chiral Photonics, Inc., Pine Brook, US. DY1 (Kash on
  P2) 4 errors. Jeffrey A. Kash vs list J. A. Kash matched. ok.

## Extractor calls (verified)

1. besse1994 partial: confirmed as handled; precedent reference in the note wrong (F1); location code question Q1.
   - Statement 1 prints, between the group and the institute, a location code; the page render shows it as an ETH
     building abbreviation followed by a floor letter and a room number (the render's second letter differs from both
     text layers, an OCR misreading). Then the Institute of Quantum Electronics, ETH Zurich, a postal code, Zurich,
     Switzerland. The recorded span (code + institute) holds no street, postal code or box; the postal code lies
     after the org, outside the span; the code is absent from every derived file.
   - Only passing record: BE1 (no skip_between) 2 errors (unit and org not contiguous), BE4 (`<postal box>` sentinel)
     2 errors, BE5 (code alone in the span) 2 errors, BE2 (block dropped, authors unmarked) 2 errors (D361 coverage:
     the statement names authors). So the prose statement cannot be left unrecorded, and every passing record holds
     the code in `skip_between`.
   - BE3 (authors 1-3 readable) 0 errors: `unreadable` is a precedent call, not checker-enforced. It is the right
     call: the span swallows a printed unit (the institute), so readable rows would carry an incomplete chain; this is
     lit_h60 zheng2023a (prose, span inside the chain, authors withheld) and the D742 distinction (koos2007 readable
     only because its span held no unit). The note cites "lit_h53-style" handling: lit_h53 holds no `skip_between`
     and no G6 record (its only "G6" is a per_author marker), so the reference is wrong (F1).
   - Statement 2 (Soldano, Smit): Integrated Optics Group, Technical University of Delft, Delft, The Netherlands ->
     NL. BE6 (Soldano on P1) 4 errors. Slots: unreadable authors still resolve (P.-A. Besse, M. Bachmann, Hans M.
     Melchior; compare.csv `no_header`).
2. rabiei2002 "He is now with" not recorded: confirmed as a checker gap in the logic the extractor's check used.
   - `_subject` cuts only at the previous statement's verb ("was with"); "California." is a mixed-case word before
     ". ", which `PROSE_CUT_RE` does not cut (by design: a period after a capitalized name is not a boundary, "F.
     Ferraro. Y. Ban"). The subject read for the pronoun statement is "the Department of Chemistry, University of
     Southern California. He", so it is not the pronoun: on `pre`, RA1 (P4 present address recorded, Dalton P3 + P4)
     2 errors ("Larry R. Dalton is not named in the statement subject"); and the D361 coverage scan finds no author
     in that subject, so the unrecorded statement passes (base 0 errors).
   - Minimal fix: in `_subject`, for recorded prose blocks, when the subject ends with ". He|She|They" and the last
     cut was a previous statement's verb phrase (ends in "with"), the subject is the pronoun (then "He" = the previous
     statement's names, existing rule). This is exactly the working-tree change (`pronoun_end=True` at the recorded
     block call only): on `frozen`, RA1 0 errors (derived change: one present-address row Dalton -> University of
     Washington, Department of Chemistry, Seattle, US, `org_university_washington`, `name` match; compare.csv
     `present_address` true for slot 4), RA4 (same block as role affiliation) 2 errors, RA5 (P4 on Zhang) 4 errors;
     `check all --corpus lit --dry-run` 0 errors / 150 warnings, same as `pre`.
   - Not a fix: a pronoun period in `PROSE_CUT_RE` (`rx`) breaks family names "He" (lit_h44 li2013 "Li He", lit_h56
     shi2009 "Sailing He": 12 errors) besides flagging the three pronoun papers; 18 errors in all.
   - Coverage follow-up: the same rule in the D361 coverage scan (`cov`) flags exactly 3 papers in all lit batches:
     rabiei2002, lit_h87 piels2013 (two pronoun statements) and lit_h45 subramanian2012 (already on the D572
     present-address list); 8 errors. After those are recorded the coverage scan can take the rule.
3. Forms: doerr2005a / randel2011 Bell Laboratories as unit under Lucent Technologies / Alcatel-Lucent: confirmed (the
   committed form for that printed order: 2 Lucent + 6 Alcatel-Lucent prose blocks outside this batch; DO1 / DO2 / RN1
   alternative forms 0 errors, review-only). han2018a University of California + campus San Diego, locality La Jolla:
   confirmed (D301; HA1 / HA2 review-only). little2000 "and also with" clause University of Maryland + campus College
   Park, locality College Park: confirmed (kim2018a form; LI1 / LI2). tai2004 three grouped blocks: confirmed (TA1-TA3).
   zhang2019j Scotland -> GB, Imperial College London locality "": confirmed (ZH1-ZH3). sibson2017 block 2 locality
   "", marker 3 dropped as contact footnote: confirmed (SI1-SI3).
4. ye2021a Victor Torres-Company slot 0 with `author_list_differs`: confirmed. He is printed sixth in the author line
   and absent from the five-name list; YE1 (no slot) 1 error, YE2 (no flag) 1 error. YE3 (author omitted from the
   YAML) 0 errors: a header-only author can be left out unnoticed (O3).
5. Explicit slots: randel2011 "Alan McCurdy" -> slot 9 ("A.H. McCurdy"): confirmed (D369: distinctive family name,
   only the middle initial missing in print; RN2 no slot 2 errors, RN3 slot 0 1 error). morrison2017 "STEPHEN J.
   MADDEN" -> slot 10 ("Steve Madden"): confirmed (D287 nickname, initials agree; MO1 2 errors, MO2 1 error). Both are
   the batch's two warnings; D426 review list.
6. No street, building, postal code, P.O. box or e-mail text anywhere in the batch, notes included; download stamps
   not recorded. Confirmed, with the one location code of Q1.

## Fixes (exact YAML edits)

All in `data/_staging/people/lit_headers/lit_h86/headers.yaml`.

F1 (besse1994 note: the G6 prose precedent is lit_h60 zheng2023a, not lit_h53). Line 323, replace

```
(lit_h53-style G6 handling)
```

with

```
(lit_h60 zheng2023a G6 handling)
```

F2 (rabiei2002 present address; apply only when the checker in use carries the record-side pronoun rule of call 2,
i.e. the working-tree `scripts/ofc_headers.py` of 01:26:46 or its committed successor; on the previous logic it is 2
errors). Line 207, replace

```
    - {marker: "P3", basis: prose, org: "University of Southern California", unit: "Department of Chemistry", locality: "", country: "", locator: "p.1 footnote"}
```

with

```
    - {marker: "P3", basis: prose, org: "University of Southern California", unit: "Department of Chemistry", locality: "", country: "", locator: "p.1 footnote"}
    - {marker: "P4", basis: prose, role: present_address, org: "University of Washington", unit: "Department of Chemistry", locality: "Seattle", country: "US", locator: "p.1 footnote"}
```

line 212, replace

```
    - {name: "Larry R. Dalton", markers: ["P3"]}
```

with

```
    - {name: "Larry R. Dalton", markers: ["P3", "P4"]}
```

and in the note on line 203 replace

```
author 4 was with USC (P3, no city or country printed); the following pronoun statement (He is now with: present address, Department of Chemistry, University of Washington, Seattle, US) is not recorded: the checker does not split its subject after a sentence ending in a capitalized place word (California.), so the pronoun is not linked to author 4 (checker gap, re-record list);
```

with

```
author 4 was with USC (P3, no city or country printed); the following pronoun statement (He is now with) is his present address (P4);
```

N1 (optional, xu2014 note: "research centre" is not printed). Line 336, replace

```
statement 1 prints the research centre before the National Research Council Canada (unit)
```

with

```
statement 1 prints Information and Communication Technologies before the National Research Council Canada (unit)
```

Probes with the fixes applied (scratch write runs): F1 on `pre` and `frozen` 0 errors, 2 warnings, derived files
byte-identical to the stamped ones (note only). F1 + F2 on `frozen` 0 errors, 2 warnings; derived change: one added
`header_rows.csv` line (rabiei2002 #4 present address, University of Washington, Seattle, US), `compare.csv` slot 4
`present_address` true; rows 216 -> 217; `unmapped_orgs.csv` unchanged (6 strings). F1 + F2 on `pre` 2 errors (as
expected). After applying, re-run `uv run python scripts/ofc_headers.py check lit_h86 --corpus lit`.

No other fix: no slot, marker, role, locator or other block field or note is wrong.

## Coordinator question

- Q1 besse1994 location code in `skip_between`. The code is a building abbreviation plus floor letter and room
  number, i.e. room-class data, which the OFC contract bars from every field, and D779 (levy2011) withheld a building
  number rather than store it. But D742 (lit_h65 secretariat code), lit_h75 (division number) and lit_h84 (mail code)
  keep such codes verbatim in `skip_between`, and for a prose statement no passing record exists without it (BE1,
  BE2, BE4, BE5). Recommendation: keep as written under D742 (verified, never in derived files) and add the case to
  the owner list for a D410-style sentinel (a verified pattern such as a short capital-letter code plus an
  alphanumeric room token in the unit-org gap) so the token can leave the YAML. If the owner rules otherwise, the
  only alternative is the same sentinel change in the checker; the paper's rows do not change either way (authors
  1-3 stay unreadable until the G6 inside-chain fix).

## Observations (no YAML change)

- O1 Known checker gaps reconfirmed: city inside the org accepted as locality (ZH2, SI2, HA2), printed country
  recorded empty accepted (ZH1), campus split review-only (HA1, LI2), a missing "and also with" clause not detected
  (LI1, D742 O1), a district accepted as locality (NO1), CityU HK / CN both accepted (ZF1), Bell Labs org forms
  review-only (DO1, DO2, RN1), unreadable vs readable under a unit-swallowing skip span not enforced (BE3).
- O2 Concurrent checker edit: the first probe pass of this audit overlapped the working-tree edit of
  `scripts/ofc_headers.py` and gave transient rabiei2002 D361 errors; anyone checking batches during such an edit
  should freeze a copy first.
- O3 A header-only author (slot 0) can be dropped from the YAML with 0 errors (YE3): the checker verifies recorded
  names but has no coverage of author-line names absent from the list.
- O4 Coverage follow-up of call 2: with the pronoun rule also in the D361 scan, rabiei2002, piels2013 (lit_h87) and
  subramanian2012 (lit_h45) are the only lit papers that fail.
- O5 pfeiffer2017 and liu2017b asterisk lines are contact lines (liu2017b without a label, pfeiffer2017 on a later
  page); "corresponding author" in their notes is the usual reading (lit_h81 O6). han2018a, ye2021a and randel2011
  notes say "contact line".
- O6 besse1994 render: the author line starts with a small mark, the "stray comma" of both text layers; the location
  code's second letter differs between the render and the text layers (OCR); `skip_between` must follow the text
  layer to verify.

## Lists for the coordinator

- Re-record list: rabiei2002 #4 present address (F2, once the checker change is in); besse1994 #1-#3 after a G6
  inside-chain checker fix (ETH Zurich, unit chain Micro- and Optoelectronics Group, Institute of Quantum
  Electronics, Zurich, CH; values in the note).
- D426 review list: randel2011 #9 (Alan McCurdy / A.H. McCurdy), morrison2017 #10 (Stephen J. Madden / Steve Madden).
- Extra authors: ye2021a Victor Torres-Company (slot 0, `lit_headers_extra_authors.csv` after aggregate).
- Owner list: Q1 (location / room codes in `skip_between`), O3.
- Org round (6 unmapped strings, 18 rows; unchanged by F1, F2 adds a mapped row): Imperial College London (3 rows);
  Inter-university National Consortium for Telecommunications (CNIT) with National Laboratory of Photonic Networks (7)
  and National Laboratory of Radars and Surveillance Systems (2); Kanagawa Academy of Science and Technology (2);
  Mesophotonics Limited (2); Technical University of Delft, Integrated Optics Group (2).

## Probe table

| probe | change | result (frozen unless noted) | reading |
|---|---|---|---|
| BASE_pre / BASE_frozen | none, write runs | 0 errors, 2 warnings; derived files identical | batch as written |
| BE1 / BE4 / BE5 | no skip_between / `<postal box>` / code alone | 2 / 2 / 2 errors | skip span with the code is the only passing record |
| BE2 | P1 dropped, authors 1-3 unmarked | 2 errors (D361) | the statement must be recorded |
| BE3 | authors 1-3 readable | 0 errors | unreadable is the zheng2023a call, not enforced |
| BE6 | Soldano on P1 | 4 errors | subjects verified |
| RA1 | P4 present address for Dalton | pre 2 / frozen 0 / cov 0 errors | gap real; working-tree rule fixes it (F2) |
| RA4 / RA5 | P4 as affiliation / P4 on Zhang | 2 / 4 errors | role and subject verified |
| RA2 / RA3 | P3 with Los Angeles, US / Zhang and Dalton swapped | 4 / 8 errors | P3 place empty verified; subjects verified |
| BASE_cov / BASE_rx / RA1_rx | coverage rule / regex cut | 2 / 2 / 0 errors | coverage would require F2 |
| ALL pre / frozen / cov / rx | `check all --corpus lit --dry-run` | 0 / 0 / 8 / 18 errors (150 warnings each) | rx breaks family name He; cov flags 3 papers |
| DO1 / DO2 / RN1 | Bell Laboratories as org (+ more_orgs) | 0 / 0 / 0 errors | review-only; committed form kept |
| RN2 / RN3 / RN4 | McCurdy no slot / slot 0 / "Lingle, Jr." | 2 / 1 / 1 errors | explicit slot and name form verified |
| MO1 / MO2 | Madden no slot / slot 0 | 2 / 1 errors | explicit slot verified |
| YE1 / YE2 / YE3 | no slot / no flag / author omitted | 1 / 1 / 0 errors | flags verified; O3 |
| HA1 / HA2 / HA3 | whole UCSD org / locality San Diego / Alic on 1 | 0 / 0 / 3 errors | campus and city review-only; markers verified |
| LI1 / LI2 / LI3 | clause dropped / no campus / Chu on P4 | 0 / 0 / 7 errors | clause gap (D742 O1); subjects verified |
| TA1 / TA2 / TA3 | author moved between groups | 2 / 2 / 4 errors | grouping verified |
| ZH1 / ZH2 / ZH3 | Heriot-Watt "" / Imperial London / code XS | 0 / 0 / 3 errors | known gaps; GB verified |
| SI1 / SI2 / SI3 | no dropped 3 / block 2 Bristol / Stanisic without 2 | 2 / 0 / 3 errors | dropped marker required; city-in-org gap |
| XU1 / DY1 / GH1 | Selvaraja on P3 / Kash on P2 / Berizzi without 4 | 5 / 4 / 3 errors | subjects and markers verified |
| SO1 / XA1 / ZF1 / NO1 | US where only a state is printed (two papers) / CityU CN / district as locality | 2 / 2 / 0 / 0 errors | empty countries verified; HK / CN and district review-only |
| FIX1 (pre, frozen) / FIX12 (frozen, pre) | F1 / F1 + F2 | 0, 0 / 0, 2 errors | only the derived changes listed under Fixes |
