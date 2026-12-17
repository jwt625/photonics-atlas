---
title: Fresh-context audit of the lit author-affiliation batch lit_h131 (16 papers)
date: 2026-12-16
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders, probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected; aggregate and the people build not run; no network; no git writes)
scope: data/_staging/people/lit_headers/lit_h131/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011; committed batches as precedents
verdict: GO with F1 and F2; F1 normalizes one org string (7 rows of rasras2009a), F2 is note-only; 86 of 86 slots recorded; 119 rows; 0 wrong names, slots, markers or places; 0 privacy findings
---

# Lit header batch audit: lit_h131 (2026-12-16)

## Scope and method

- 16 papers, all `ok`; 13 `slots_from_header`; 86 authors / slots, 37 blocks, 119 rows. Paper order equals papers.csv.
- Every paper printed with `ofc_headers.py show ... --pdf`; the author line and the affiliation text of all 16 were also
  read on page renders. Pages 2 and later searched for further statements: none.
- Probes on scratch copies (`h131_audit/probe.py`). BASE: 0 errors, 0 warnings, the three derived CSV files
  byte-identical to the batch; check_stamp matches headers.yaml (sha256 bd03540b...); batch md5 unchanged afterwards.
- Address / contact scan of all batch files: no street, building, postal code, P.O. box, e-mail, phone or URL, notes
  included. Only the type words "street address" / "postal code" appear.

## Counts

| field | ok | to fix |
|---|---|---|
| name / slot / order (86) | 86 | 0 |
| markers (86 authors) | 86 | 0 |
| blocks: unit, more_orgs, campus, locality, country, role, locator (37) | 37 | 0 |
| blocks: org string (37) | 35 | 2 (rasras2009a P1, P2: F1) |
| notes (16) | 14 | 2 (rasras2009a: F1; wang2007: F2) |

- Rows: primary 106, additional 12, present address 1; basis prose 116, single 3; grade A 119; match name 81, alias 17,
  ror 9, unmapped 12 (3 org strings, all in kazmierczak2005).
- Header-slot counts, counted on the page (13 papers, 72 names): rasras2009a 7, cao2005 4, li2013h 5, aalto2006 5,
  doerr2011d 11, hatakeyama2004 4, kazmierczak2005 10, wang2010a 4, ding2011 8, selvaraja2011 3, wang2007 4,
  biberman2010 5, abe2013 2. All agree with the YAML and its notes.

## Findings per paper

- lee2005 (2, list): one statement; University of California + campus Los Angeles, Electrical Engineering Department. ok.
- rasras2009a (7): statement 1 names six authors (Murray Hill), statement 2 author 4 (Holmdel); subjects and places ok;
  org string: F1.
- koonen2012 (4, list): COBRA Institute, Eindhoven University of Technology, Eindhoven, NL. ok.
- cao2005 (4): Shanghai Institute of Microsystem and Information Technology, Chinese Academy of Sciences, Shanghai. ok.
- luo2012a (8, list): statement 1 five authors, statement 2 author 2 plus the Jilin University clause, statement 3
  authors 3 and 4 (HKUST, HK). ok; optional note N1.
- li2013h (5): statement 1 authors 1, 3, 4, 5 with two Ghent units; statement 2 author 2, Nanjing University plus the
  Ghent clause. The two authors named Li are assigned correctly. ok.
- aalto2006 (5): VTT, Espoo, FI. ok.
- doerr2011d (11): Holmdel 7 (authors 1, 2, 3, 7, 8, 9, 10), Murray Hill 4 (authors 4, 5, 6, 11). Printed as Bell
  Laboratories, Alcatel-Lucent (comma form): unit + org is the committed form. ok.
- hatakeyama2004 (4): Yokohama National University, school and department chain, Yokohama, JP; ward only in the note
  (D366). ok.
- kazmierczak2005 (10): five blocks, see ruling 1. ok.
- wang2010a (4): see ruling 2. ok.
- ding2011 (8): statement 1 author 1 (Wuhan plus the Denmark clause), statement 2 author 2, statement 3 authors 3-6,
  statement 4 authors 7-8. ok.
- selvaraja2011 (3): one unmarked block; Ghent University-imec kept as printed (D426), maps to both orgs. ok.
- wang2007 (4): see ruling 3. Rows ok; note F2.
- biberman2010 (5): see ruling 5. ok.
- abe2013 (2): Department of Nanomechanics, Tohoku University, Sendai, JP. ok.

## Rulings on the extractor's calls

1. kazmierczak2005: confirmed. Both laboratories are printed with a UMR CNRS number before the school, so the joint unit
   is the org and CNRS and the school are `more_orgs` (D285; committed IEF, FOTON and INL blocks). The school as org
   with the laboratory as unit fails (KA_unit, 6 errors); leaving out CNRS passes unnoticed (KA_nocnrs, 111 rows), so
   its presence rests on the extractor and is right. Author 4: "was with" is the affiliation of the work and the
   deceased remark goes to the note (lit_h50 and lit_h93 form); moving him to statement 2 fails (KA_moved4).
2. wang2010a: confirmed. The page prints the center name, then Zhejiang University as its own field, then Hangzhou:
   center = unit, university = org. Nearest precedent lit_h56 shi2009 (same print order). The lit_h122 sheng2007 form
   (center as its own org, both universities in `more_orgs`) is for a block that prints no separate university after the
   center; here it passes (WA_own, 127 rows) but would give all four authors a second KTH row placed in Hangzhou.
3. wang2007: both confirmed. "University of Maryland, Baltimore County" is the campus name, and only the state
   follows, so `locality` is empty. "Baltimore" passes the checker (WM_balt) only because it is part of the county
   name; do not use it. Without the campus both rows are unmapped. ITRI: Chutung is printed first, Hsinchu second (D288);
   Hsinchu would pass (WT_hsinchu). Leaving out "of Taiwan" keeps the org mapped (WT_taiwan: 2 rows unmapped).
4. luo2012a: confirmed. The parent agency after the institute is not copied (contract; lit_h17, h44, h72, h87, h103).
   Copying it passes but leaves those rows unmapped (LU_astar).
5. biberman2010 author 2: confirmed. "was with" Columbia (primary), "He is now with" the IBM center
   (`present_address`). Role affiliation fails (BI_aff); merging him into statement 1 fails (BI_merge).
6. Unmapped strings (org round, no YAML change): "Laboratory of Electronics, Optoelectronics and Microsystems" (8 rows),
   "Materials Physics Laboratory" (2), "Institut National des Sciences Appliquées" (2, printed with Villeurbanne). The
   registry holds the INSA institutes of Lyon and Rennes separately, so the bare INSA name must not become a global alias.

## Fixes

- F1 rasras2009a (7 rows). Both statements print the slash-joined name "Alcatel-Lucent/Bell Laboratories". The note
  justifies the split with "as earlier lit batches", but those blocks print the comma form ("Bell Laboratories,
  Alcatel-Lucent"). The two committed slash-joined blocks (lit_h13 leonsaval2014, lit_h89 huang2015) keep the name as
  printed. The split is not a wrong employer, but it maps to org_alcatel_lucent where the slash-joined blocks map to
  org_alcatel_lucent_bell_labs. Replace the two blocks with

      - {marker: "P1", basis: prose, org: "Alcatel-Lucent/Bell Laboratories", locality: "Murray Hill", country: "US", locator: "p.1 footnote"}
      - {marker: "P2", basis: prose, org: "Alcatel-Lucent/Bell Laboratories", unit: "Bell Laboratories", locality: "Holmdel", country: "US", locator: "p.1 footnote"}

  and in the note replace

      (both recorded as Alcatel-Lucent with unit Bell Laboratories, as earlier lit batches)

  with

      (the slash-joined name kept as printed, as the earlier Bell Laboratories/Alcatel-Lucent blocks; statement 2 with unit Bell Laboratories)

- F2 wang2007 note ("township" is not printed on the page): replace

      the township Chutung before Hsinchu

  with

      Chutung before Hsinchu

- N1 (optional) luo2012a note: the author list has "Andrew W. O. Poon" for author 4, the page prints "Andrew W. Poon".
  The checker matches slot 4 without help; earlier notes usually mention a missing middle initial. Insert before
  "membership designations in the author line":

      author 4 printed Andrew W. Poon, author list Andrew W. O. Poon (missing middle initial); 

F1 + F2, with or without N1: 0 errors, 0 warnings, 119 rows, unmapped_orgs.csv unchanged; the 7 rasras2009a rows change
from org_alcatel_lucent to org_alcatel_lucent_bell_labs (existing alias). After the edit rerun
`check lit_h131 --corpus lit` so the stamp and the derived files match.

## Observations (no YAML change)

- O1 The comma form ("Bell Laboratories, Alcatel-Lucent") and the joined forms resolve to two registry orgs for the same
  laboratory, so for example C. R. Doerr gets org_alcatel_lucent from doerr2011d and, after F1,
  org_alcatel_lucent_bell_labs from rasras2009a. Org-round question across all lit batches, not for this batch alone.
- O2 The 13 `slots_from_header` papers have no metadata author list; the merge treats such slots as flagged (D352).

## Probe table

| probe | change | result |
|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived CSV files byte-identical |
| FIX / FIX_N1 | F1 + F2 / and N1 | 0 errors, 0 warnings, 119 rows |
| NOTEONLY | the two note texts only | 0 errors; the three CSV files byte-identical |
| RA_joined | F1 blocks only | 0 errors; 7 rows to org_alcatel_lucent_bell_labs |
| KA_unit | school as org, laboratory as unit | 6 errors |
| KA_nocnrs | without CNRS on blocks P1, P3, P4 | 0 errors, 111 rows; D285 keeps CNRS |
| KA_campus | Villeurbanne added to the INSA name | 0 errors, still unmapped |
| KA_moved4 | author 4 on statement 2 | 5 errors |
| WA_own | center as its own org | 0 errors, 127 rows; see ruling 2 |
| WA_nounit | without the center | 14 errors |
| WM_balt / WM_nocampus | locality Baltimore / no campus | 0 errors / 0 errors, 2 rows unmapped |
| WT_hsinchu / WT_taiwan | locality Hsinchu / "of Taiwan" in the org | 0 errors / 0 errors, 2 rows unmapped |
| LU_astar | parent agency copied on P1 | 0 errors, 5 rows unmapped |
| BI_aff / BI_merge | present address as affiliation / author 2 on statement 1 | 3 / 6 errors |
| SE_split | Ghent University and imec as two orgs | 0 errors, 122 rows; D426 keeps the printed form |
| LI_noclause | li2013h P4 without `clause` | 4 errors |

## Verdict

GO. Every name, slot, marker, unit, place, country and role matches the page, and each listed extractor call holds. F1
brings one org string in line with the committed slash-joined blocks; F2 removes a word the page does not print.
