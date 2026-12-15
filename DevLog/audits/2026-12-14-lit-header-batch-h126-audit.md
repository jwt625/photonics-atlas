---
title: Fresh-context audit of the lit author-affiliation batch lit_h126 (22 papers)
date: 2026-12-15
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders, probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE redirected and RunLog stubbed; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h126/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011 D361, D363, D369, D412, D916; precedents lit_h84 (chen2022f), lit_h103 (yanikgonul2018)
verdict: GO; no required fix; N1 / N2 optional note wording; 131 slots audited, 130 recorded, 1 no_header (correct); 145 rows; 0 wrong rows; 0 privacy findings
---

# Lit header batch audit: lit_h126

## Scope

22 papers, all `ok`; 5 `slots_from_header` (sanchez2015, palmer2013, dong2013, melloni2010, liao2025); 1
`author_list_differs` (chakraborty2020). 130 YAML authors, 131 slots, 61 blocks, 145 rows. Restricted corpus: no
contact, street, building, site or postal text is copied here.

## Method

- All 22 papers printed with `ofc_headers.py show` with and without `--pdf`; page 2 also printed for the 8 IEEE
  Photonics Journal papers; `references/wang2022g/text.md` page 18 read directly.
- Page renders viewed: palmer2013 p.2, melloni2010 p.2, wang2020f p.2, liao2025 p.1 (the last author's
  organization lies below the crop and was read in the text layer).
- "is / are / was with" statements searched in the whole text of the 4 prose papers.
- Precedent forms tallied by script over all other header batches (OFC and lit).
- 18 probes plus BASE on scratch copies. BASE: 0 errors, 2 warnings (hu2020a order, guidry2020 explicit slot);
  the 3 derived CSV files and the stamp are byte-identical to the batch. md5 of the batch files unchanged afterwards.

## Counts

| batch | papers | slots | recorded | no_header | wrong | missing |
|---|---|---|---|---|---|---|
| lit_h126 | 22 / 22 | 131 | 130 | 1 (chakraborty2020 #5, correct) | 0 | 0 |

- Rows: primary 130, additional 13, present address 2; basis printed 86, single 24, prose 19, per_author 16; all
  grade A. Locators: p.1 header 70, p.2 header 52, p.1 footnote 20, p.18 affiliations 3.
- Unmapped strings (org round): EmbedWay, Fondazione Politecnico di Milano, Guangxi University (1 row each).

## Findings per paper

| paper | authors / blocks | result |
|---|---|---|
| sanchez2015 | 5 / 1 | ok; cover and p.2 names agree; unmarked single block, unit then university |
| bandyopadhyay2021 | 3 / 2 | ok; "MIT" is the printed org; company before its laboratories; arXiv copy (N1) |
| wang2020f | 4 / 2 | ok; render confirms markers 1, 1, 2, 2; both unit chains complete |
| palmer2013 | 12 / 3 | ok; render confirms comma-separated markers; 1,2 on Palmer, Freude, Koos, Leuthold |
| jayatilleka2019 | 4 / 2 | ok; block 2 prints a current-address cue, carried by author 1 only |
| wang2022g | 2 / 3 | ok; p.18 prints blocks 1-3; author markers on p.1 are 1,2 and 3 |
| jiang2019a | 9 / 1 | ok; marker 1 on every author |
| chakraborty2020 | 7 / 2 | ok; slots 1-4 and 6-8 matched; slot 5 not printed |
| hu2020a | 5 / 3 | ok; printed order kept, slots by name (D363) |
| dong2013 | 7 / 1 | ok; cover and p.2 names agree |
| gonzalezandrade2019b | 7 / 4 | ok; author 6 carries 2 and 4; site name left out |
| melloni2010 | 9 / 4 | ok; render confirms Morichetti 1,2 |
| guo2021a | 3 / 2 (prose) | ok; statement 1 names authors 1 and 3, statement 2 author 2 |
| zhang2017g | 3 / 2 | ok |
| guidry2020 | 7 / 1 | ok; slot 4 explicit |
| chang2019b | 4 / 4 | ok; author 4 carries 1, 2, 3; dagger on author 3 |
| nisar2016 | 5 / 1 | ok; no comma printed before the university, as the note says |
| xu2021g | 5 / 1 (prose) | ok; "The authors" = all 5 |
| song2022a | 7 / 1 (prose) | ok; "The authors" = all 7 |
| lee2022a | 4 / 3 (prose) | ok; three statements, three places; suffix III only in the author line |
| wang2010 | 2 / 2 | ok; parent printed first (call 4) |
| liao2025 | 16 / 16 (per_author) | ok; render and the printed reference line give the same names and order |

## Extractor's calls

1. Authors from the header (5 papers): confirmed, 5 / 12 / 7 / 9 / 16 names.
2. chakraborty2020: confirmed. Gerald Gilbert is absent from the header and named in the acknowledgments of this
   version. The flag is required (probe C1: 1 error without it).
3. hu2020a order and guidry2020 slot 4: confirmed. "Ashot Markosyan" / "A.S. Markosyan" is a distinctive family name
   with a missing middle initial (D369); without the slot 2 errors (G1).
4. wang2010 block 1: keep org Agency for Science, Technology and Research + unit Data Storage Institute.
   Recommended single rule: follow the printed order. Parent first = parent as org, institute as unit (chen2022f,
   lit_h84 audit, D916); institute first = institute as org, parent not copied (contract; yanikgonul2018 in lit_h103,
   whose blocks print the parent after the institute). The two batches therefore do not conflict and lit_h103 needs
   no change. The institute alone fails the checker (W1, W2: 2 errors each). Two other forms pass but are worse: both
   as organizations (W3) gives author 1 two primary rows for one place; institute as org with the parent as unit
   (W4) inverts the hierarchy and is unmapped.
5. wang2022g p.18: confirmed; blocks 2 and 3 are not on p.1 (WG1: 4 errors). The institute + academy org form is the
   majority form in earlier batches; the bare institute also passes (WG2).
6. Wuhan National Laboratory in the unit chain (dong2013, nisar2016, zhang2017g): confirmed. Earlier batches: 61
   blocks with it in the unit of Huazhong University of Science and Technology, 10 with it as org (6 of those with
   more_orgs). The org form also passes (D1), so precedent decides.
7. Empty countries: confirmed. chang2019b prints states only (CH1 with US: 8 errors). liao2025 prints no place;
   "Hong Kong" is inside the university name (D249).
8. Present addresses: confirmed for jayatilleka2019 #1 (Intel) and chang2019b #3 (NIST); as plain affiliations both
   fail (J1, CH2: 2 errors each).
9. Prose papers: confirmed; every statement on p.1 that names an author is recorded, subjects match. The only other
   hit is in a song2022a biography near the end of the paper, not an affiliation statement of the header.

## Privacy

headers.yaml and the derived files scanned for contact signs, URLs, postal-code shapes (US / CN / UK / CA), and the
street, site and building words printed in these headers: none, except the campus name in the song2022a note. That is
not a street or building and the same wording is committed in earlier batches (lit_h01, lit_h10, lit_h33, lit_h42,
lit_h44-lit_h46). Generic phrases such as "street address not recorded" carry no data.

## Fixes

No required fix (no F items). Optional, notes only, no row change (not probed):

- N1 bandyopadhyay2021 note: replace `note: "author line printed in capitals; asterisk marks the corresponding
  author; block 1 prints the acronym MIT` with `note: "preprint; author line printed in capitals; asterisk marks the
  corresponding author; block 1 prints the acronym MIT` (p.1 carries an arXiv stamp; the batch's other arXiv copies
  say so).
- N2 wang2010 note: replace `(recorded as organization and unit, in printed order)` with `(parent printed first:
  recorded as organization and unit, in printed order)`.

If either is applied, re-run `check` so the stamp matches.

## Observations (no YAML change)

- O1 Org round: Data Storage Institute has no registry row (yanikgonul2018, 3 rows unmapped). Adding it with parent
  `org_astar` would put those rows and wang2010 (mapped to `org_astar`) under one root.
- O2 "Daoxin Dai A" (wang2020f #3, song2022a #7) and "Jelena Vuckovic A" (guidry2020 #7) are D412 list artefacts;
  the printed names are correct in the YAML.

## Probe table

| probe | change | result |
|---|---|---|
| BASE | none | 0 errors, 2 warnings; derived files identical |
| W1 / W2 | wang2010 institute as org, alone / with the parent in more_orgs | 2 / 2 errors |
| W3 / W4 | wang2010 both as orgs / institute org with parent as unit | 0 / 0 errors |
| C1 | chakraborty2020 without author_list_differs | 1 error |
| G1 | guidry2020 without slot 4 | 2 errors |
| CH1 / CH2 / CH3 | chang2019b country US / dagger as affiliation / dagger dropped | 8 / 2 / 3 errors |
| J1 | jayatilleka2019 block 2 as affiliation | 2 errors |
| L1 | liao2025 country HK on every block | 10 errors (the 5 blocks without Hong Kong in the name) |
| WG1 / WG2 | wang2022g locator p.1 / bare institute | 4 / 0 errors |
| D1 | dong2013 laboratory as org | 0 errors |
| P1 / P2 | lee2022a #4 / guo2021a #3 on the wrong statement | 4 / 4 errors |
| M1 / R1 | palmer2013 Freude / melloni2010 Morichetti without marker 2 | 2 / 3 errors |

L1 also shows that the checker accepts HK when the words stand only inside the university name; D249 decides there,
not the checker.

## Verdict

GO. 0 wrong rows, 0 missing rows, 0 privacy findings. N1 and N2 are optional.
