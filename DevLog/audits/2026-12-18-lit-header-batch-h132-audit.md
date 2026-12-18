---
title: Fresh-context audit of the lit author-affiliation batch lit_h132 (17 papers)
date: 2026-12-18
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders, probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h132/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011; committed batches as precedents
verdict: GO with F1 and F2; F1 adds the D301 campus to one block (1 row of xing2015a now maps to ETH Zurich), F2 is note-only; 99 of 99 slots recorded; 111 rows; 0 wrong names, slots, markers or places; 0 privacy findings
---

# Lit header batch audit: lit_h132 (2026-12-18)

## Scope and method

- 17 papers, all `ok`; 9 `slots_from_header`; 99 authors / slots, 49 blocks, 111 rows. Paper order equals papers.csv.
- Every paper printed with `ofc_headers.py show ... --corpus lit --pdf`. The three 1960s scans (yee1966, welch1967,
  anderson1966) and the morioka2012 magazine byline were read on page renders (150 dpi). Footnote areas of all papers
  searched for further "is with / also with / now with / was with" statements: none beyond the recorded ones.
- Probes on scratch copies (`h132_audit/probe.py`, `plist*.py`). BASE: 0 errors, 0 warnings, the three derived CSV
  files byte-identical to the batch; check_stamp matches headers.yaml (sha256 51c6caa2...); batch md5 unchanged after
  every probe run.
- Address / contact scan of all batch files: no street, building, postal code, P.O. box, campus site name, e-mail,
  phone or URL, notes included. Only type words appear ("street address", "postal box", "postal code(s)", "campus
  site name"). The `show` output leaks a partial contact token in xing2015a (show output only, not in any batch file).

## Counts

| field | ok | to fix |
|---|---|---|
| name / slot / order (99) | 99 | 0 |
| markers (99 authors) | 99 | 0 |
| blocks: org, unit, more_orgs, locality, country, role, locator (49) | 48 | 1 (xing2015a P11 campus: F1) |
| notes (17) | 15 | 2 (xing2015a: F1, F2; yee1966: optional N1) |

- Rows: primary 103, additional 8, present address 0; basis prose 75, printed 25, grouped 9, single 2; grade A 111;
  match name 66, alias 27, unmapped 18 (14 org strings). After F1: alias 28, unmapped 17 (13 strings).
- Header-slot counts, counted on the page (9 papers, 38 names): roriz2021 3, wang2015h 11, morioka2012 6, yee1966 1,
  welch1967 1, chang2010 3, immonen2005 3, anderson1966 2, novoselov2005 8. All agree with the YAML and its notes.
- Author-list papers (8, 61 slots): kurczveil2017 5, rhee2020 8, gasse2019a 7, buckley2018 9, yuan2022a 9,
  xing2015a 15, jiang2018c 2, celo2016 6; every name matched by name, no explicit slot, 0 warnings.

## Findings per paper

- roriz2021 (3, header): one "The authors" statement; Centro ALGORITMI, Universidade do Minho, Guimarães, PT. The
  campus site name between the university and the city and the postal code are not recorded (named by type only). ok.
- kurczveil2017 (5): one "The authors" statement; Hewlett-Packard Laboratories, Palo Alto, US (maps by alias to HP
  Labs). Author list "Marco Fiorentino B" is the D412 artefact; matched by name. ok.
- rhee2020 (8): three statements; School of EE (unit), KAIST, Daejeon; National Nanofab Center (NNFC), Daejeon; LG
  Electronics Incorporation (hyphenated across a line break), Seoul; all KR. Assignment of the eight authors checked
  against each subject. ok.
- wang2015h (11, header): four symbol-marked blocks (asterisk, dagger, double dagger, section sign) under the author
  line; markers per author as printed; UBC Vancouver CA, Oracle San Diego US, Technische Universitaet Muenchen Garching
  DE, University of Washington Seattle US. "Djordjecvic" kept as printed. ok.
- morioka2012 (6, header): render shows four byline lines, each group followed by its org (DTU Fotonik; NICT;
  Alcatel-Lucent; University of Southampton); no city or country printed. `grouped` G1-G4 confirmed; swapping an
  author between groups fails (MO_swap); adding a country fails (MO_city). ok.
- yee1966 (1, header): render prints "The author is with the Lawrence Radiation Lab., University of California,
  Livermore, Calif." See ruling 1. ok; optional N1.
- gasse2019a (7): two statements; Ghent University-imec with the Photonics Research Group / Department of Information
  Technology chain, Ghent BE; Eindhoven University of Technology, Phi Group, Department of Information Technology
  (as printed), Eindhoven NL. ok.
- welch1967 (1, header): render prints "The author is with the IBM Research Center, Yorktown Heights, N. Y."; single,
  country empty (a country fails, WE_us). ok.
- chang2010 (3, header): two byline groups (Vitesse Semiconductor Corp.; Mitsubishi Electric Corp.), no place;
  `grouped` confirmed (CH_swap fails). ok.
- immonen2005 (3, header): three statements; Asperation Oy, Espoo; VTT Electronics, Oulu; Laboratory of Electronics
  Production Technology, Helsinki University of Technology, Espoo; all FI. The company descriptor after Asperation Oy
  is a parent-type qualifier and is correctly not copied (as `more_orgs` it would pass and add an unmapped row,
  IM_desc). ok.
- buckley2018 (9): two statements; Freedom Photonics, Santa Barbara (authors 1-4, 8, 9); Department of Electrical
  Engineering, Columbia University, New York (authors 5-7); US. ok.
- yuan2022a (9): one "The authors" statement; Hewlett Packard Laboratories printed before Hewlett Packard Enterprise:
  unit + org, the committed form (lit_h-batches with "Hewlett Packard Labs" unit); Milpitas, US. ok.
- anderson1966 (2, header): see ruling 3. ok.
- novoselov2005 (8, header): three numbered blocks; markers 1/1/2/1/3/1/2/2 as printed (PDF layer); "S.V. Dubonos"
  split across a line break, recorded as one name and verified (NO_swap with marker 1 fails); Manchester GB,
  Chernogolovka RU, Nijmegen NL. Street and postal codes not recorded. ok.
- xing2015a (15): see ruling 4. Rows ok except P11 campus (F1); note wrong (F2).
- jiang2018c (2): one "The authors" statement; Department of Electrical, Computer and Systems Engineering, Rensselaer
  Polytechnic Institute, Troy, US. ok.
- celo2016 (6): two numbered blocks on one line; Huawei Technologies Canada, Ottawa CA (authors 1-4, 6); All-Optics
  Laboratory, Huawei Technologies Co. Ltd., Wuhan CN (author 5). ok.

## Rulings on the extractor's calls

1. yee1966: confirmed as recorded. The printed statement does give the city (Livermore) and the parent (University of
   California), but its second line is extracted before the statement line in both text layers. Every way to record
   Livermore fails: `locality: "Livermore"` (YEE_liv, 2 errors), a prose block with `continued` (YEE_prose_cont, 4
   errors: the continuation must follow the statement, and the singular subject "The author" names no author), so only
   the laboratory is verifiable. The parent is not copied in any case (contract; YEE_parent also fails). Country
   empty is right (no country printed; YEE_us fails). Re-record list: locality Livermore once the checker accepts a
   continuation extracted before the statement line.
2. welch1967: confirmed. IBM Research Center, Yorktown Heights, country empty (only the state is printed).
3. anderson1966: confirmed. Two prose statements, interleaved with the right-column footnote in both layers. P1
   needs `continued: "ray Hill"` (without it Murray Hill is not found, AN_nocont1). P2's `continued: "of Sylvania"`
   is not needed by the checker (AN_nocont2: 0 errors, files byte-identical) but describes the printed split
   correctly; keep. The Sylvania Electric Products parent is not copied (contract; as `more_orgs` it passes and adds
   an unmapped row, AN_parent). Country empty on both (AN_us fails).
4. xing2015a: blocks confirmed except the campus. Ten statements in printed order: 1 Xing, George, Yu (Ghent
   University-imec PRG, Ghent University LCP as structured `more_orgs`, and also with the Center of Nano- and
   Biophotonics); 2 Ako (LCP, and also with the Center); 3 Korn (KIT, and also with Imagine Optic); 4 Verheyen,
   Pantouvaki, Lepage, Absil (imec, Leuven); 5 Ruocco (PRG); 6 Koos (KIT); 7 Leuthold (KIT, and also with ETH); 8
   Neyts (LCP); 9 Beeckman (LCP, and also with the Center); 10 Bogaerts (PRG, the Center as structured `more_orgs`,
   and also with Luceda Photonics). That is 16 blocks: 10 statement blocks and six clause blocks (P2, P4, P6, P11,
   P14, P16), not five; `more_orgs` sit on statements 1 and 10. Leaving out a clause fails D361 (XI_noP6, XI_noP16);
   the comma-joined Center in statement 10 cannot be a clause block (XI_P15clause, 3 errors). The KIT double-institute
   unit matches the committed prose form (four earlier blocks).
   ETH without campus: not confirmed. "Swiss Federal Institute of Technology" is a homonym (ETH Zurich / EPFL), and the
   place printed right after it names the institution: D301 gives `campus: "Zurich"`. The cited precedent (lit_h72
   pfeiffer2018a, lit_h104 leuthold1998, both Lausanne) is the open org-round item of D1087 / h104 O2, where the audit
   recommended the campus form; it is not a ruling against the campus. With the campus the row maps to org_eth_zurich
   by the existing "Swiss Federal Institute of Technology Zurich" alias (XI_campus / F1: 0 errors); without it the row
   is unmapped, because the bare-string alias is ofc2026-scoped to EPFL. F1.
5. "Marco Fiorentino B" in kurczveil2017 and yuan2022a: confirmed as the D412 author-list artefact; both match slot by
   name (compare.csv meta_name "Marco Fiorentino B", header_name "Marco Fiorentino"). The artefact stays on the D412
   correction list.
6. Magazine bylines (morioka2012, chang2010): `grouped` with empty city / country confirmed (D368; probes above).
7. novoselov2005 header slot count 8 including the split S.V. Dubonos: confirmed.
8. Unmapped strings (org round, no YAML change), 14 in the batch: Asperation Oy; Bell Telephone Laboratories, Inc.;
   DTU Fotonik; Helsinki University of Technology; IBM Research Center; Imagine Optic; LG Electronics Incorporation;
   Lawrence Radiation Lab.; Radboud University of Nijmegen; Swiss Federal Institute of Technology (cleared by F1);
   Sylvania Electronic Systems; Technische Universitaet Muenchen (committed batches use the umlaut form; alias
   candidate); Universidade do Minho; VTT Electronics (VTT alias candidate). After F1: 13.

## Fixes

- F1 xing2015a block P11 (1 row). Replace

      - {marker: "P11", basis: prose, clause: true, org: "Swiss Federal Institute of Technology", unit: "Electromagnetic Fields Laboratory", locality: "Zurich", country: "CH", locator: "p.1 footnote"}

  with

      - {marker: "P11", basis: prose, clause: true, org: "Swiss Federal Institute of Technology", campus: "Zurich", unit: "Electromagnetic Fields Laboratory", locality: "Zurich", country: "CH", locator: "p.1 footnote"}

  and in the xing2015a note replace

      Swiss Federal Institute of Technology recorded without a campus (earlier prose precedent)

  with

      Swiss Federal Institute of Technology recorded with campus Zurich (D301 homonym form; the place printed right after the org names ETH Zurich)

- F2 xing2015a note (statement numbers and clause count are wrong). Replace

      affiliations printed as first-page footnote statements (prose); statements 1 and 9 list a second organization after a comma without a second with (structured more_orgs), and statements 1, 2, 3, 8, 9 print a further affiliation in an and also with clause (clause blocks)

  with

      affiliations printed as ten first-page footnote statements (prose); statements 1 and 10 list a second organization after a comma without a second with (structured more_orgs), and statements 1, 2, 3, 7, 9 and 10 print a further affiliation in an and also with clause (six clause blocks)

- N1 (optional) yee1966 note: the line extracted out of order holds the end of the university name, not all of it.
  Replace

      its last line (University of California, Livermore, state) is extracted before the statement line

  with

      its second line (the end of the University of California name, Livermore and the state) is extracted before the statement line

F1 + F2, with or without N1: 0 errors, 0 warnings, 111 rows; one row (Leuthold, P11) changes from unmapped to
org_eth_zurich (alias); unmapped_orgs.csv 14 -> 13 strings. F2 and N1 alone leave the three derived CSV files
byte-identical. After the edit rerun `check lit_h132 --corpus lit` so the stamp and the derived files match.

## Observations (no YAML change)

- O1 The four committed "Swiss Federal Institute of Technology" + Lausanne blocks (lit_h72 pfeiffer2018a P1 / P2 / P4,
  lit_h104 leuthold1998 P3) still lack the campus (D1087 open item); after F1 this batch carries the D301 form for
  Zurich, so the org round should settle Lausanne the same way.
- O2 Checker gap: a statement whose continuation is extracted before the statement line (yee1966; the 1975 precedent
  in an earlier batch) cannot be verified, so a printed city is left empty.
- O3 anderson1966 P2 `continued` is redundant for the checker (the place is reached without it); harmless.
- O4 `show` leaves a partial contact token unmasked in xing2015a statement 4 (show output only).

## Probe table

| probe | change | result |
|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived CSV files byte-identical |
| F1 / F2 / N1 / FIX_ALL | as above | 0 errors, 0 warnings, 111 rows; F2, N1 byte-identical |
| YEE_liv / YEE_us / YEE_parent | locality Livermore / country US / UC in more_orgs | 2 / 2 / 2 errors |
| YEE_prose_cont | prose block with continued "California, Livermore" | 4 errors |
| WE_us | welch1967 country US | 2 errors |
| AN_nocont1 / AN_nocont2 | drop continued on P1 / P2 | 2 errors / 0 errors, byte-identical |
| AN_parent / AN_us | Sylvania parent in more_orgs / country US | 0 errors, +1 unmapped row / 2 errors |
| MO_swap / MO_city | Winzer to G4 / country DK on G1 | 4 / 2 errors |
| CH_swap | Onohara to G1 | 2 errors |
| XI_campus | P11 campus Zurich | 0 errors; row maps to org_eth_zurich |
| XI_noP6 / XI_noP16 | drop the Imagine Optic / Luceda clause | 2 / 2 errors (D361) |
| XI_P15clause | Center in statement 10 as a clause block | 3 errors |
| XI_P1nomore | drop the Ghent University more_orgs on P1 | 0 errors, 108 rows (checker gap: missing more_orgs not detected) |
| NO_swap | Dubonos marker 1 | 2 errors |
| IM_desc | Aspocomp Perlos Company in more_orgs | 0 errors, +1 unmapped row |
| RO_campus | Universidade do Minho campus Guimarães | 0 errors, still unmapped; not a homonym org, no campus |

## Verdict

GO with F1 and F2. Every name, slot, marker, unit, place, country and role matches the page, and the extractor's calls
hold except the ETH campus (F1, D301) and the xing2015a note's statement numbering and clause count (F2).
