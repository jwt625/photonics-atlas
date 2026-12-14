---
title: Fresh-context audit of the lit author-affiliation batch lit_h123 (25 papers)
date: 2026-12-13
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, probe copies and probe logs; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h123/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011 D287, D288, D301, D302, D352, D354, D361, D366, D369, D412; precedents lit_h17, lit_h38, lit_h96 (liang2022), lit_h104 (moller2001), lit_h105; format from the lit_h122 audit
verdict: GO; F1 (yuan2020 note) and F2 (fujioka2010 note) are note-only corrections; N1 / N2 optional note wording; 233 slots audited, 231 recorded, 2 no_header (both correct); 268 rows; 0 wrong rows; 0 privacy findings
---

# Lit header batch audit: lit_h123 (2026-12-13)

## Scope

Batch lit_h123: 25 papers (24 ok, 1 partial: wang2019f; 7 `slots_from_header`: asavanant2019, furuya2015,
coldren2011, kobayashi2009, zhuang2009, ballance2016, huynh2013; 2 `author_list_differs`: fathololoumi2020, sapra2020).
244 YAML author entries (12 with slot 0, all fathololoumi2020), 233 slots in compare.csv, 70 blocks, 268 rows in
header_rows.csv. Restricted corpus: this record names only authors, orgs, units, cities and countries; no contact,
street, building, site, mail-code, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h123 --corpus lit --codes <id>`
  with and without `--pdf` (50 dumps, scratchpad `h123_audit/show/`). Footnote meanings of symbols checked in
  `references/<id>/text.md` by their leading symbol only: luo2021a dagger and mishra2021 asterisk (equal-contribution
  lines later in text.md); sapra2020 Rahul Trivedi appears only in the acknowledgments, not in any author line or
  footnote.
- Per slot: printed name vs the author line and the `show` author list (or the printed header for the 7 header-slot
  papers); markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role; locator;
  note.
- Committed batches grepped for each form question: no-organization blocks (lit_h17 x2, lit_h38, lit_h105: author
  unreadable; unreadable authors with `dropped_markers` also committed, 4 cases); "retired" (no committed precedent;
  D249 wording list); campus forms (University of Colorado + Boulder 20+ blocks; UC Santa Barbara / Berkeley);
  CSEM (3 forms); SIMIT / USTC Hefei blocks (same form as zhong2020); company + division (IBM Systems and Technology
  Group + Microelectronics Division unit form); leading articles in prose orgs (script over all committed lit
  batches: 374 prose orgs printed after "with the" recorded without the article, 13 with it, lit_h96 liang2022 and
  lit_h108 keep it; checker accepts both).
- Probes on scratch copies (`h123_audit/tools/probe.py`, string replacements on a copy, one scratch `LIT_BASE` per
  probe, `RunLog` to `h123_audit/logs/`). BASE: 0 errors, 4 warnings (3 explicit slots, mishra2021 order);
  header_rows.csv, compare.csv, unmapped_orgs.csv and check_stamp.txt byte-identical to the batch; check_stamp
  matches headers.yaml (sha256 9a3a682c...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41. md5 of
  every batch file identical before and after the audit.
- Address / contact scan of headers.yaml and every derived file (3+-digit tokens other than years, contact sign, URL
  and domain endings, road / street / drive / avenue / parkway / suite / building / box / station / mail-code words,
  and every street, ward, district, site and mail-code token printed in the 25 headers). Hits: years, "011"
  (DevLog-011 in the file comment) and the type word "street" in 9 notes. No street, building, site name, mail code,
  postal code, P.O. box or e-mail text anywhere, notes included.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h123 | 25 / 25 | 233 | 231 recorded + 2 correct no_header | 2 no_header (wang2019f #6 Triesault: no organization printed; sapra2020 #8 Trivedi: not printed) | 0 | notes: 2 (F1, F2) + 7 optional (N1 x6, N2) | 0 |

- Papers ok 24, partial 1 (wang2019f), unreadable 0.
- Rows: primary 231, additional 35, present address 2 (coldren2011 Aurrion Photonics, fujioka2010 AIST); basis
  prose 131, printed 125, single 12; grade A 268; locator `p.1 footnote` 143, `p.1 header` 125; org match name 222,
  alias 30, ror 4, name:no_parenthetical 1, alias:no_parenthetical 1, unmapped 10 (7 strings).
- compare.csv: 231 `recorded`, 2 `no_header`; `order_differs` true only for mishra2021.
- Header extra authors (slot 0): 12, fathololoumi2020 #31-42.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (244 entries, 233 slots) | 244 | 0 | 0 | 0 |
| markers (incl. dropped, unreadable flags) | 244 | 0 | 0 | 0 |
| header position / order | 25 papers | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (70 blocks) | 70 | 0 | 0 | 0 |
| roles (268 rows) | 268 | 0 | 0 | 0 |
| locators (70 blocks) | 70 | 0 | 0 | 0 |
| notes (25) | 16 | 0 | 9 (F1, F2; N1 x6; N2) | 0 |

## Findings per paper

- asavanant2019 (11; header slots): 11 names counted in the author line, recorded list complete and in printed
  order; markers 1/2/3/4 in both layers. University of Tokyo with the department-school chain, Tokyo, JP (ward before
  the city not copied); "University of New South Wales Canberra" printed without a comma: org University of New South
  Wales + campus Canberra (D301; the checker also accepts the joined org string, AS1 / AS2, so the campus form is the
  call and matches the UCSB-without-comma precedents); University of New Mexico, Albuquerque, US (mail code not
  copied); RMIT University, Melbourne, AU. The asterisk on Furusawa points to a bare contact line (N1). ok.
- koyaz2024 (7): EPFL with unit PHOSL (the school-institute code and the site designation after it not copied),
  Lausanne, CH; "CSEM Neuchâtel": org CSEM, locality Neuchâtel (place printed again after the street; same form as
  the committed CSEM / Neuchâtel block). Hefti 1, 2. Asterisk to a bare contact line (N1). ok.
- carlson2019 (4): NIST Time and Frequency Division, Boulder; Rhodes College, Memphis (unmapped); University of
  Colorado + campus Boulder, Department of Physics (committed form, 20+ blocks; CA1 without campus also passes).
  Asterisk to a bare contact line (N1). ok.
- fathololoumi2020 (42 printed, 30 listed): 42 names counted in the author line (7 + 6 + 6 + 7 + 9 + 7 per printed
  line), YAML lists all 42 in printed order; list slots 1-30 equal printed positions 1-30; #31-42 (L. Kamyab ... Ling
  Liao) slot 0 with `author_list_differs` (FA1 without slot 0: 1 error). One prose statement "The authors are with
  Intel Corporation, Santa Clara", US, P1 for all, p.1 footnote. Explicit slots: "M.N. Sakib" -> 6 Meer Sakib (first
  initial agrees, list lacks the middle initial, distinctive family name: D369 / D287; SK1 without slot: 1 error);
  "Harinadh Potluri" -> 11 Hari Potluri (short form, initials agree, D287; PO1: 1 error). Other list variants
  (Kimchau N. Nguyen, Christopher S. Seibert, A. Krichevsky, R. Venables / Ranju, Andrew C. Alduino) auto-matched.
  Equal-contribution and corresponding-author parentheses carry no markers. ok.
- luo2021a (12): markers in both layers; 4, 5, 6 point to contact lines (dropped; LU1 without the drop: 2 errors);
  dagger = equal contribution (footnote later in text.md), asterisk = corresponding author line. Nankai University
  with the key-lab / institute / school chain, Tianjin; Shanxi University, Taiyuan; Shandong Normal University, Jinan;
  all CN. ok.
- zhong2020 (24): markers in both layers (1,2 / 3 / 4); USTC Hefei with the national-lab-and-department unit
  (committed form), USTC Shanghai with the CAS centre unit, SIMIT CAS with the state key lab as unit (committed form,
  6 blocks; street not copied), Tsinghua University with no city printed (locality ""), all CN. Asterisks point to
  the "Corresponding authors" line. ok.
- boes2019 (7): RMIT School of Engineering, Melbourne, AU; UC + campus Santa Barbara ECE, US. List forms "Thach
  Giang Nguyen", "John Edward Bowers" auto-matched. Asterisk to a bare contact line (N1). ok.
- kobayashi2020 (11): three statements; P1 NTT Network Innovation Laboratories (unit) / NTT Corporation, Yokosuka;
  statement 2 P2 NTT Device Technology Laboratories, Atsugi, with clause P3 Network Innovation Laboratories,
  Yokosuka, carried by its five authors; statement 3 Kasahara P4 Atsugi; all JP. ok.
- furuya2015 (5; header slots): 5 names; two statements, Tokyo Institute of Technology with the EEE department (P1,
  four authors) and the Quantum Nanoelectronics Research Center (P2, Shoji), Tokyo, JP. ok.
- mishra2021 (10): printed order Fejer (9th) before Safavi-Naeini (10th), list the reverse; YAML keeps printed order,
  slots by name (Fejer -> 10, Safavi-Naeini -> 9 in compare.csv); MI1 with the list order: 4 errors. Stanford
  University, E. L. Ginzton Laboratory (committed form), Stanford; NTT Research, Inc. with NTT Physics and
  Informatics Laboratories, East Palo Alto; both US. Asterisks = equal contribution (footnote later in text.md). ok.
- li2019b (6): one unmarked block, Institute of Materials Research and Engineering, Singapore, SG; the A*STAR parent
  with its expansion not copied (parent rule); postal code not copied. ok.
- lee2012b (13): five statements; IBM Research, Yorktown Heights; OFS Laboratories, Somerset; OFS Laboratories,
  Murray Hill; OFS, Sturbridge; "Emcore Digital Product Division" recorded as org Emcore + unit Digital Product
  Division, Albuquerque (maps to org_emcore by name; LE1 with the joined string as org also passes, so this is a
  call; same split as the committed IBM Systems and Technology Group + Microelectronics Division block). "G.
  Oulundsen" in the statement matches "George E. Oulundsen". OFS Laboratories unmapped (3 rows, org round). ok.
- wang2019f (8; partial): markers 1, 2, 1, 1, 3, 4, 5, 1 in both layers. Block 4 prints "Independent Researcher"
  with a place and no organization: not recordable; Triesault (marker 4 only) unreadable, no rows, `no_header`
  (WG2 readable with markers []: 1 error, "no markers and no unmarked block"). The `dropped_markers` entry on an
  unreadable author is optional (WG1 without it: 0 errors; both forms committed: lit_h17 / lit_h38 / lit_h105 without,
  4 committed unreadable authors with). "PIERRE-A. BLANCHE" -> slot 5 Pierre-Alexandre Blanche (abbreviated second
  part of the hyphenated given name, initials agree, distinctive family name; BL1 without slot: 2 errors).
  "KYOUNG-SIK YU" auto-matched to Kyoungsik Yu. UC + campus Berkeley EECS; NUS Mechanical Engineering, Singapore, SG
  (street not copied); The University of Arizona College of Optical Sciences, Tucson; KAIST School of Electrical
  Engineering, Daejeon, KR (printed South Korea; street and district not copied). ok.
- coldren2011 (7; header slots): 7 names. P1 Coldren with the two-department unit chain; P2 Nicholes "was with" the
  Department of Materials (affiliation of the work, D354); P3 "He is now with" Aurrion Photonics, Santa Barbara
  (present address, unmapped); P4 the other five, ECE; UC + campus Santa Barbara; all US. ok.
- yuan2020 (9): statement 1 Yuan P1 University of Virginia ECE, Charlottesville, with clause P2 Hewlett Packard Labs /
  Hewlett Packard Enterprise, Palo Alto; statement 2 (seven authors) P3 "the Hewlett Packard Labs" (unit recorded
  without the article, majority form); statement 3 Campbell P4 University of Virginia. "Marco Fiorentino B" is the
  D412 artefact; "Joe Charles Campbell" auto-matched. The note numbers the HP-only statement as 3 (F1). ok.
- kobayashi2009 (9; header slots): 9 names; "The authors are with" P1, Nippon Telegraph and Telephone Photonics
  Laboratories (unit) / NTT Corporation, Atsugi, JP. ok.
- fujioka2010 (3): statement 1 Fujioka and Ishizaka P1 NEC Corporation + unit Green Innovation Laboratories,
  Tsukuba, with clause P2 PETRA, Tokyo; statement 2 Chu "was with" P3 NEC, Tsukuba; statement 3 "He is now with" P4
  "AIST (Advanced Industrial Science and Technology)" as printed, Tsukuba (present address); all JP. The note numbers
  the NEC statements 1 and 3 (F2). ok.
- zhuang2009 (9; header slots): 9 names; statement 1 five authors P1 University of Twente Telecommunication
  Engineering Group / faculty chain, Enschede; statement 2 Leinse and Heideman P2 LioniX B.V.; statement 3 Hoekman P3
  LioniX with clause P4 Integrated Optical MicroSystems Group, University of Twente; statement 4 van Etten "retired,
  was with" the Telecommunication Engineering Group: P5 recorded as the affiliation of the work (D354 "was with"),
  the word retired in no field (D249 wording check passes); ZU1 (van Etten unreadable) fails only on paper status,
  so recording P5 is the call; it follows the "was with" rule and no committed precedent contradicts it. All NL.
  ok.
- ballance2016 (5; header slots): 5 names; one unmarked block, University of Oxford, Department of Physics, Oxford,
  GB (the laboratory site name and street printed after the university not copied; committed form). Asterisk to a
  bare contact line (N1). ok.
- huynh2013 (3; header slots): 3 names; P1 Dublin City University with the Rince Institute / school chain, no city
  printed (locality ""), IE; P2 University of Nebraska-Lincoln (hyphenated name kept in org, unmapped),
  Department of Computer and Electronics Engineering, Lincoln, US. ok.
- moser2014 (4): P1 three authors and P2 Bimberg, Technische Universität Berlin with the institute-and-center unit,
  Berlin, DE (printed Federal Republic of Germany); clause P3 "the King Abdulaziz University" (article kept, D288),
  Jeddah, SA (printed Kingdom of Saudi Arabia; unmapped). "D. Bimberg" list form auto-matched. ok.
- wey2019 (1): "The author is with ZTE TX, Inc., Morristown" US: recorded `single` with `p.1 footnote` per lit_h104
  moller2001; WE1 as a prose block fails the subject check (2 errors, D354), so `single` is the only recordable form.
  ZTE TX, Inc. unmapped. ok.
- sapra2020 (11 printed, 12 listed): dagger and double dagger are printed on the names and on the two blocks at the
  foot of page 1 (`printed`, `p.1 footnote`): Stanford University, E. L. Ginzton Laboratory, Stanford; SLAC National
  Accelerator Laboratory, Menlo Park; both US. England carries the double dagger. Rahul Trivedi (list slot 8) is not
  printed in this version's author line (only in the acknowledgments): slot 8 `no_header`, `author_list_differs`
  (SA1 adding him: 2 errors, not printed). "Jelena Vuckovic A" D412 artefact; "R. J. England" auto-matched. ok.
- rosenfeld2020 (7): University of Bristol blocks 1 and 2 with their unit chains, no city printed (locality ""), GB;
  Photon Spot Inc., Monrovia, US (street not copied). Asterisk to a bare contact line (N1). ok.
- tatum2014 (16): three statements, "the Finisar Corporation" Sunnyvale (11 authors), "the OFS" Norcross (4), "the
  Broadcom" Irvine (1), orgs recorded without the article (majority committed form; TA1 with the article also passes;
  the note does not say the article was dropped: N2). "Roman L. Shubochkin", "Durgesh S. Vaidya", "Man F. Yan"
  list forms auto-matched. ok.

## Fixes

- F1 yuan2020 note: the Hewlett Packard Labs statement with the article is statement 2 (three statements: Yuan;
  seven authors; Campbell). In headers.yaml replace

      statement 3 prints the Hewlett Packard Labs with a leading article

  with

      statement 2 prints the Hewlett Packard Labs with a leading article (article not copied)

  (note only; no row change; in probe FIX).
- F2 fujioka2010 note: NEC Corporation is printed in statement 1 (Fujioka, Ishizaka) and statement 2 (Chu "was
  with"); statement 3 is the AIST present address. Replace

      statements 1 and 3 print the laboratories after NEC Corporation

  with

      statements 1 and 2 print the laboratories after NEC Corporation

  (note only; in probe FIX).
- N1 (optional) asterisk wording, six papers whose asterisk points to a bare contact line (no "corresponding
  author" wording printed): replace `asterisk marks the corresponding author` with `asterisk points to a contact
  line` in asavanant2019 (context `11 names printed in the header; asterisk marks the corresponding author;`),
  koyaz2024 (`author line printed in capitals; asterisk marks the corresponding author; block 1 prints the unit`),
  carlson2019 (`author line printed in capitals; asterisk marks the corresponding author; street addresses, states`),
  boes2019 (`author line printed in capitals; asterisk marks the corresponding author; states and postal codes`),
  ballance2016 (`5 names printed in the header; asterisk marks the corresponding author;`) and rosenfeld2020
  (`note: "asterisk marks the corresponding author; blocks 1 and 2`). li2019b, wang2019f, luo2021a and zhong2020
  print the corresponding-author wording and keep theirs. (Note only; in probe FIX.)
- N2 (optional) tatum2014 note: replace `the statements print the organizations with a leading article;` with
  `the statements print the organizations with a leading article (article not copied);` (note only; in probe FIX).

## Observations (no YAML change)

- O1 Leading articles: within this batch moser2014 keeps "the King Abdulaziz University" (D288 as printed) while
  tatum2014 and yuan2020 drop it (374 of 387 committed prose orgs drop it); org matching normalizes both, so rows
  map the same. A one-line contract ruling (keep or drop) would end the split; the D288 text says keep.
- O2 Org round strings (7): Aurrion Photonics, OFS Laboratories (3 rows), Rhodes College, University of
  Nebraska-Lincoln, University of New South Wales + campus Canberra (2 rows, campus form unmapped until the registry
  has it, D301), ZTE TX, Inc., the King Abdulaziz University.
- O3 "retired, was with" (zhuang2009 van Etten) has no committed precedent; recorded as the work affiliation.
  A contract line would settle it for later batches.
- O4 Unreadable authors with a no-organization block are committed both with and without a `dropped_markers`
  entry; the checker does not test markers of unreadable authors (WG1).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 4 warnings; derived files byte-identical | batch as written |
| FIX | F1 + F2 + N1 + N2 | 0 errors, 4 warnings; derived files byte-identical | note-only changes |
| SK1 | fathololoumi2020 Sakib without slot | 1 error | explicit slot required |
| PO1 | fathololoumi2020 Potluri without slot | 1 error | explicit slot required |
| FA1 | fathololoumi2020 Kamyab without slot 0 | 1 error | slot 0 required for #31-42 |
| BL1 | wang2019f Blanche without slot | 2 errors | explicit slot required |
| WG1 | wang2019f Triesault without dropped_markers | 0 errors | entry optional on an unreadable author |
| WG2 | wang2019f Triesault readable, markers [], status ok | 1 error | unreadable is the only form |
| WE1 | wey2019 as prose P1 | 2 errors | single + p.1 footnote is the recordable form |
| MI1 | mishra2021 list order | 4 errors | printed order kept |
| SA1 | sapra2020 Trivedi added | 2 errors | not printed |
| LE1 | lee2012b org "Emcore Digital Product Division" | 0 errors | split into org + unit is a call |
| AS1 / AS2 | asavanant2019 without campus / joined org string | 0 errors each | campus form is the D301 call |
| CA1 | carlson2019 without campus | 0 errors | campus form is the committed call |
| TA1 | tatum2014 "the Finisar Corporation" | 0 errors | article either way (O1) |
| ZU1 | zhuang2009 van Etten unreadable | 2 errors (status only) | recording P5 is a call, D354 |
| LU1 | luo2021a Kong without dropped 4 | 2 errors | contact marker drop required |

## Verdict

GO. No row, slot, marker, block, role or locator is wrong; F1 and F2 correct two statement numbers in notes, N1 and
N2 are optional note wording. Every call in the brief holds: wang2019f "Independent Researcher" marker dropped and
Triesault unreadable (paper partial); sapra2020 Trivedi `no_header`; fathololoumi2020 42 printed vs 30 listed with
#31-42 slot 0 (count confirmed); explicit slots Sakib -> Meer Sakib, Potluri -> Hari Potluri, Blanche ->
Pierre-Alexandre Blanche; mishra2021 printed order kept; wey2019 single with p.1 footnote; UNSW + campus Canberra;
Emcore + unit Digital Product Division; zhuang2009 van Etten recorded without "retired"; sapra2020 dagger / double
dagger as printed block markers; the seven no-list papers' printed name counts (11, 5, 7, 9, 9, 5, 3) equal the
recorded lists. No street, building, site name, mail code, postal code, P.O. box or e-mail text anywhere, notes
included.
