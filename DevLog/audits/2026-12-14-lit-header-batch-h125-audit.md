---
title: Fresh-context audit of the lit author-affiliation batch lit_h125 (22 papers)
date: 2026-12-14
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders, probe copies and probe logs; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected; aggregate and the people build not run; no network; no git writes)
scope: data/_staging/people/lit_headers/lit_h125/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011 D301, D352, D354, D361, D366, D368, D369, D412, D416, D426; precedents lit_h30 kashiwazaki2021, lit_h54 ji2022, lit_h74 shastri2021, lit_h101; format from the lit_h123 audit
verdict: GO; F1 (buscaino2020 note) is a note-only correction; 22 papers, 124 slots, 125 author entries, 57 blocks, 158 rows; 0 wrong rows; 0 privacy findings
---

# Lit header batch audit: lit_h125 (2026-12-14)

## Scope

22 papers: 19 ok, 1 partial (buscaino2020), 2 unreadable (pierrottet2008, tsybeskov2009). Nine have no author list and
use `slots_from_header`; one has `author_list_differs` (lu2019d). Restricted corpus: this record names only authors,
orgs, units, cities and countries.

## Method

- `show` with and without `--pdf` for every paper (44 dumps); page 2 read for ishizaka2013 and srinivasan2015, page 5
  for tsybeskov2009.
- Author names and counts read on page renders for the nine papers without an author list, and for lang1980,
  buscaino2020, shimizu2023a, lu2019d and srinivasan2015. The other eight papers were read in the text and PDF layers
  only.
- 21 probe runs on scratch copies. BASE: 0 errors, 0 warnings, four derived files byte-identical to the batch; the stamp
  matches headers.yaml (sha256 b201bca1...). md5 of the batch files identical before and after the probes.
- Contact / address scan of headers.yaml and the derived files: tokens with 3 or more digits, contact sign, URL and
  domain endings, street / building / box words, and the street and site names printed in these headers. Hits are
  only decision ids, paper ids, years, and the words "street address(es)" in the file comment and notes. No street,
  building, site name, postal code, P.O. box or e-mail text, notes included.

## Counts

| item | count | wrong |
|---|---|---|
| author entries (names, order, slots) | 125 | 0 |
| slots in compare.csv | 124 (122 recorded, 2 no_header: buscaino2020 #3, #4) | 0 |
| blocks (org / unit / more_orgs / campus / city / country) | 57 | 0 |
| rows | 158 (123 primary, 34 additional, 1 present address; all grade A) | 0 |
| locators (rows) | p.1 header 100, p.1 footnote 49, p.2 header 9 | 0 |
| notes | 22 | 1 imprecise (F1) |

Basis of the rows: printed 103, prose 49, single 6. Org match: name 129, alias 8, ror 5, no_parenthetical 1,
unmapped 15 (8 strings). Authors of the two unreadable papers (6 and 3 names) have no entry, slot or row.

## The extractor's calls

1. pierrottet2008 `unreadable`: correct. The print itself is clear; both layers glue "a" and "b" to the block words.
   Every basis fails: printed 10 errors, pdf 12, listing_order 11, layout 10, grouped 9, the glued string as org 10.
   Same handling as shastri2021 and lit_h101 (D416 G1). The note's six names, markers, two orgs and city match the
   render. Re-record list.
2. tsybeskov2009 `unreadable`: correct under the contract, but not because the checker blocks it. A `per_author`
   form with `p.5 affiliations` passes with 0 errors (TS). It should not be used: page 5 is narrative biography, each
   text names several organizations (education, earlier posts, the post held then), and choosing one is a reading, not
   a printed affiliation block. D572 covers author-information sections that print blocks; kashiwazaki2021 is the
   matching precedent and lit_h83 also leaves biographies unrecorded.
3. buscaino2020 `partial`: correct. The render prints statement 2 normally; both layers lose the spaces. Making the
   two authors readable gives 4 errors (subject names not found). Same as ji2022. The note is imprecise (F1).
4. Header-derived author lists: all counts and spellings match the renders: uskov2004 3, ishizaka2013 3, stolen1982 2,
   pierrottet2008 6 (note only), tsybeskov2009 3 (note only), soda1987 6, mi2009 5, wong2010 8, liu2009a 2.
   "SIGEYUKI" in soda1987 is the printed spelling.
5. lu2019d Tara Drake slot 0: correct. 11 names printed, 10 listed; Drake is printed ninth with markers 4, 5. Without
   slot 0: 1 error.
6. uskov2004 second affiliation in structured `more_orgs`: correct, and the only form that records it. As a clause
   block it fails (2 errors: the clause pattern needs "and"). Leaving it out passes with 0 errors, so the checker does
   not protect this row. The derived row carries Cork, IE.
7. liu2009a "FEMTO-ST/Université de Franche-Comté" kept whole: accepted. D426 is written for dash-joined names;
   slash-joined names are committed whole as well ("Ghent University/imec", "CEA/LETI", "CINTRA CNRS/NTU/THALES").
   The split form also passes. "was with" = affiliation of the work; "He is now with" = present address (as an
   affiliation: 2 errors).
8. luo2015a A*STAR and verolet2020 Nokia / Thales / CEA parents not copied: correct (parent rule, D426).
   CEA + unit LETI: correct, a committed form for "CEA LETI" (joined string also passes).
9. ishizaka2013 and srinivasan2015 `p.2 header`: correct; page 1 of both is a cover with names only. ishizaka2013 with
   p.1: 10 errors.

## Findings per paper

- uskov2004 (3): Lebedev, Moscow, RU; National Microelectronic Research Center, Cork, IE; Research Center COM /
  Technical University of Denmark, Kgs. Lyngby, DK (clause P2, statement P3). ok.
- singh2019 (13): markers agree in both layers; 7 blocks. Block 7 prints University of Maryland twice, recorded once.
  The three symbols point to contact lines on page 7. ok.
- ishizaka2013 (3): Hokkaido University, two units, Sapporo, JP. ok.
- park2022 (7): Stanford, two department-and-laboratory units. ok.
- lu2019d (11 printed): 6 blocks, markers agree; Qing Li 1, 2, 3; Srinivasan 1, 6. ok.
- shimizu2023a (8): three statements; P1 five authors, P2 with clause P3 for Kazama and Umeki, P4 Enbutsu. ok.
- stolen1982 (2): "The authors are with Bell Laboratories, Holmdel", state only, country "" (US: 2 errors). The author
  line is in neither text layer; confirmed on the render. ok.
- chen2022j (4): University of Arizona, two units, Tucson; Chen 1, 2. Streets not copied. ok.
- luo2015a (12): IME and NTU, Singapore; markers agree. Editor / reviewer organizations correctly left out. ok.
- pierrottet2008: unreadable, see call 1.
- dong2021a (5): P1 Harbin Institute of Technology (four authors), P2 Harbin University of Science and Technology
  (Tian). ok.
- tsybeskov2009: unreadable, see call 2.
- kim2020a (5): 4 blocks, Waks 2, 4; KR printed as Republic of Korea. ok.
- soda1987 (6): "The authors are with the Fujitsu Laboratories Ltd.", Atsugi, JP. ok.
- lang1980 (2): Nippon Electric Company, Ltd., Laser Equipment Development Division, Kawasaki, JP. ok.
- verolet2020 (13): markers 1 / 2 / 3 agree in both layers; Palaiseau, Nozay, Grenoble, FR. ok.
- buscaino2020 (5; partial): P1 Stanford for three authors; see call 3. F1.
- mi2009 (5): McGill, Montreal, CA; Michigan with laboratory and department, Ann Arbor; Wisconsin + campus Madison
  (without campus also passes; D301 form kept). ok.
- srinivasan2015 (6): one unmarked block, UC + campus Santa Barbara. ok.
- lu2020b (5): 4 blocks; Moille 1, 3; Rao 1, 4; Srinivasan 1, 3. ok.
- wong2010 (8): Stanford EE (Wong, Kim, Liang), IBM Watson (Raoux, Rajendran), Intel (Reifenberg), Stanford ME
  (Asheghi, Goodson). Moving Reifenberg to P1: 5 errors. ok.
- liu2009a (2): MicroMachines Centre / NTU, Singapore, for both; Chollet present address Besançon, FR. ok.

## Fixes

- F1 buscaino2020 note: the whole of statement 2 (both printed lines up to the contact text) has no word spaces, not
  only its first line. In headers.yaml replace

      the first line of statement 2 (authors 3 and 4) is printed without word spaces in both the text and the PDF layer

  with

      statement 2 (authors 3 and 4) is printed without word spaces in both the text and the PDF layer

  (note only; no row change; probe FIX: 0 errors, header_rows.csv, compare.csv and unmapped_orgs.csv identical).

## Observations (no YAML change)

- O1 unmapped_orgs.csv lists the Cork organization of uskov2004 with country RU: `check_batch` keys unmapped strings by
  the block's country (`x.country`, line 1899), not the `more_orgs` member's. header_rows.csv is right (IE), and
  `aggregate` reads header_rows.csv, so org_requests.csv is not affected.
- O2 Names of an all-prose "The authors are with" paper are not verified by the checker: a scrambled Bjorkholm in
  stolen1982 passes with 0 errors. Render checks are needed for such scans.
- O3 An omitted plain "with B" in "with A, with B, and also with C" is not reported (uskov2004, call 6).
- O4 Org round (8 strings): Bell Laboratories (no country), FEMTO-ST/Université de Franche-Comté, Harbin University of
  Science and Technology, National Microelectronic Research Center, Nippon Electric Company, Ltd., P. N. Lebedev
  Physical Institute (the registry has PN Lebedev Physical Institute), bare University of Maryland, Universität Würzburg.
- O5 D412 list: kim2020a slot 5 is "Edo Waks A" in the author list. G1 re-record list: pierrottet2008.

## Probe table

| probe | change | errors |
|---|---|---|
| BASE | none | 0 (derived files byte-identical) |
| FIX | F1 | 0 (rows identical) |
| PI_printed / pdf / listing_order / layout / grouped / glued | pierrottet2008 recorded | 10 / 12 / 11 / 10 / 9 / 10 |
| TS_perauthor | tsybeskov2009 from the biographies | 0 (rejected on the contract, call 2) |
| BU_readable | buscaino2020 authors 3, 4 readable | 4 |
| US_clause / US_omit | uskov2004 Cork as clause / left out | 2 / 0 |
| LU_noslot0 | lu2019d Drake without slot 0 | 1 |
| LI_split / LI_aff | liu2009a split org / role affiliation | 0 / 2 |
| ST_us / ST_unread | stolen1982 country US / scrambled name | 2 / 0 |
| VE_joined | verolet2020 org "CEA LETI" | 0 |
| IS_p1 | ishizaka2013 p.1 header | 10 |
| MI_nocampus | mi2009 Wisconsin without campus | 0 |
| WO_swap | wong2010 Reifenberg on P1 | 5 |

## Verdict

GO. No row, slot, marker, block, role or locator is wrong. Both `unreadable` papers and the `partial` paper are handled
correctly. F1 corrects one note.
