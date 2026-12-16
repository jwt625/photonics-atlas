---
title: Fresh-context audit of the lit author-affiliation batch lit_h129 (16 papers)
date: 2026-12-15
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders, probe copies and probe logs; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h129/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011; committed batches for precedents; format from the lit_h127 audit
verdict: GO; no fixes; 83 slots audited, 82 recorded, 1 no_header (haurylau2006 author 7, checker gap, correct handling); 83 rows; 0 wrong rows; 0 privacy findings
---

# Lit header batch audit: lit_h129 (2026-12-15)

## Scope and method

- 16 papers (15 ok, 1 partial: haurylau2006; 12 `slots_from_header`; 0 `author_list_differs`), 83 author entries, 83
  slots, 26 blocks, 83 rows. Names only authors, orgs, units, cities and countries here; no contact, street, building
  or postal text is copied.
- Every paper printed with `ofc_headers.py show ... --pdf` (page 2 as well for zhou2015a). The author line of all 16
  papers and the affiliation statement or block of all 16 were also read on page renders.
- Probes on scratch copies. BASE: 0 errors, 0 warnings; the three derived CSV files and check_stamp.txt are
  byte-identical to the batch. md5 of every batch file is identical before and after the probes.
- Address / contact scan of headers.yaml and the derived CSV files (3+-digit tokens, contact signs, URLs, building /
  street / box words, the street name printed in zhou2015a): only paper ids, years, decision and batch numbers, and
  the type words "street address" / "postal code" in notes.

## Counts

| batch | papers | slots | recorded | no_header | wrong rows | fixes |
|---|---|---|---|---|---|---|
| lit_h129 | 16 / 16 | 83 | 82 | 1 (haurylau2006 #7) | 0 | 0 |

- Rows: primary 82, present address 1; basis prose 70, single 13; grade A 83; locator `p.1 footnote` 71, `p.1 header`
  8, `p.2 header` 4; match name 68, alias 11, ror 2, name:no_article 1, unmapped 1.

### Field counts

| field | ok | wrong |
|---|---|---|
| name / slot / order (83) | 83 | 0 |
| markers and unreadable flags (83) | 83 | 0 |
| blocks: org, unit, campus, locality, country, role, locator (26) | 26 | 0 |
| notes (16) | 16 | 0 |

## Findings per paper

- chen2011e (5 counted): statement 1 names authors 1-4 (University of Virginia, Charlottesville, US), statement 2
  author 5 (Princeton Lightwave Inc., Cranbury, US). "Bora. M. Onat" is printed on the page; the footnote prints
  "B. M. Onat", so the period is a misprint and "Bora M. Onat" is right, with the printed form in the note. The
  checker accepts both (CH_dot). ok.
- wun2017 (3): one statement for all authors; National Central University, Taoyuan, TW. ok.
- soares2019 (8 counted): one unmarked block, Fraunhofer Heinrich Hertz Institute, Berlin, DE; the asterisk points to
  the correspondence line. ok.
- dai2010b (5 counted): authors 1-3 University of California + campus Santa Barbara (the committed form, 223 blocks),
  authors 4-5 Intel Corporation, Santa Clara, US. ok.
- yagi2014 (10 counted): one statement; Transmission Devices R&D Laboratories, Sumitomo Electric Industries, Ltd.,
  Yokohama, JP. ok.
- nguyen2013 (5 counted): author 1 "was with" Yokohama National University (affiliation of the work) and "He is now
  with" Alnair Labs Corporation, Tokyo, JP: `present_address` is right (NG_aff: 2 errors; NG_drop: 3 errors). Authors
  2-5 have their own statement with the same org: two blocks, as the contract asks. ok.
- zhou2015a (4 counted): page 1 is a repository cover (family name first, no affiliation); the author line and the one
  unmarked block are on page 2, so `p.2 header` is right (ZH_p1: 10 errors). Unit chain, Technical University of
  Denmark and Kgs. Lyngby, DK as printed; street and building not copied. ok.
- soma2012 (2 counted): author 1 Graduate School, author 2 Faculty of Science and Technology, both Keio University,
  Yokohama, JP. Not swapped (SO_yoko: 5 errors). ok.
- zheng2006 (3 counted): author 1 Hong Kong Applied Science and Technology Research Institute Company, Ltd.; authors
  2-3 Hong Kong University of Science and Technology. Both statements print Hong Kong, China as the place: HK (D249).
  The checker also accepts CN (ZG_CN), so this rests on the rule. The first org has no registry entry and no
  crosswalk line: unmapped is correct (O2). ok.
- tong2019 (4): the author line prints "Wen Zhou" and the funding footnote "W. Zhou"; the author list has "Wen You
  Zhou". The name match is automatic, and slot 0 is rejected (TO_slot0: 1 error, D302). Dropped-syllable case (O1).
  The Chinese University of Hong Kong, HK. ok.
- heideman2012 (3 counted): LioniX B.V., Enschede, NL; accent restored on author 1 (D282). ok.
- morichetti2014 (8 counted): authors 1-5 and 8 Politecnico di Milano, Milano, IT; author 6 Institute of Photonics,
  The University of Strathclyde, Glasgow; author 7 School of Engineering, University of Glasgow, GB. The Strathclyde
  statement prints no country on the page either, so the empty country is right (MO_GB: 2 errors). ok.
- haurylau2006 (8 counted; partial): statement 1 prints author 7's family name split by a hyphen at the line end. A
  reader can assign him to University of Rochester, but the checker does not join the name (HA_read: 2 errors).
  Unreadable with P1 and no rows is the committed handling (sun2015a in lit_h67, also lit_h17 and lit_h98; D426 G1).
  Author 6 Cornell University, Ithaca, US. ok.
- sharma2021 (11): the statements split the authors 7 (Hillsboro) and 4 (Santa Clara), both Intel Corporation, US; the
  assignment of all 11 was checked against the page. "James Jaussi" vs list "James E. Jaussi" and "Meer N. Sakib" vs
  "Meer Sakib" match. ok.
- okamoto2014 (1): "The author is with" does not pass as prose (OK_prose: 2 errors); `single` with `p.1 footnote` is the
  committed form. Only the prefecture Ibaraki is printed, so the empty locality follows D288 and the earlier
  Ibaraki-only statements. The checker accepts "Ibaraki" as a city (OK_loc), so this rests on the rule. AiDi
  Corporation, JP. ok.
- bogaerts2014 (3): the statement prints the group, then Ghent University—IMEC, then the Department of Information
  Technology. A joined unit is not contiguous and fails (BO_unit: 4 errors); "Photonics Research Group" alone, with
  the department in the note, is right. The dash-joined org is kept as printed (D426) and maps to both organizations;
  "Gent" as printed. ok.

## Fixes

None.

## Observations (no YAML change)

- O1 tong2019 author 2 (Wen Zhou vs Wen You Zhou) belongs on the dropped-syllable review list (D426, D442).
- O2 For the org round: Hong Kong Applied Science and Technology Research Institute Company, Ltd. (1 row) needs a
  registry entry.
- O3 Checker gap D426 G1 (subject name hyphenated across a line) is still open; haurylau2006 author 7 can be recorded
  with University of Rochester once it is fixed.

## Probe table

| probe | change | result |
|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived files byte-identical |
| HA_read | haurylau2006 author 7 readable | 2 errors |
| HA_nomark | haurylau2006 author 7 without P1 | 0 errors, identical CSV files; P1 is the committed form |
| NG_aff | nguyen2013 P2 as a plain affiliation | 2 errors |
| NG_drop | nguyen2013 author 1 without P2 | 3 errors |
| OK_prose | okamoto2014 as prose | 2 errors |
| OK_loc | okamoto2014 locality Ibaraki | 0 errors; against D288 |
| ZH_p1 | zhou2015a default page-1 locator | 10 errors |
| BO_unit | bogaerts2014 group and department joined | 4 errors |
| BO_split | bogaerts2014 as two organizations | 0 errors; the dash-joined form is the ruling (D426) |
| TO_slot0 | tong2019 author 2 slot 0 | 1 error |
| CH_dot | chen2011e "Bora. M. Onat" | 0 errors; either form passes |
| MO_GB | morichetti2014 P2 country GB | 2 errors |
| ZG_CN | zheng2006 country CN | 0 errors; against D249 |
| DA_nocampus | dai2010b joined org string | 0 errors; campus is the committed form |
| SO_yoko | soma2012 author 2 on P1 | 5 errors |

## Verdict

GO. No row, slot, marker, block, role, locator or note is wrong, and all nine calls in the brief hold. No street,
building, postal code, P.O. box or e-mail text appears in the batch, notes included.
