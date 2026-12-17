---
title: Fresh-context audit of the lit author-affiliation batch lit_h130 (16 papers)
date: 2026-12-16
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders, probe copies and probe logs; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h130/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011; committed batches for precedents; format from the lit_h128 audit
verdict: GO once F1 is applied; F1 adds one missing row (chrostowski2019 author 17 is verifiable, not unreadable); F2-F4 are note-only; 143 slots audited, 141 recorded, 2 no_header (1 after F1); 168 rows (169 after F1); 0 wrong rows; 0 privacy findings
---

# Lit header batch audit: lit_h130 (2026-12-16)

## Scope and method

- 16 papers (15 ok, 1 partial: chrostowski2019; 7 `slots_from_header`; 0 `author_list_differs`), 143 author entries,
  143 slots, 63 blocks, 168 rows. Only authors, orgs, units, cities and countries are named here; no contact, street,
  building or postal text is copied.
- Every paper printed with `ofc_headers.py show ... --pdf`. The author line and the affiliation blocks or footnote
  statements of all 16 papers were also read on page renders.
- Probes on scratch copies (`h130_audit/probe.py`). BASE: 0 errors, 1 warning (ramirez2019 order); the three derived
  CSV files and check_stamp.txt are byte-identical to the batch. md5 of every batch file is identical before and after
  the probes.
- Address / contact scan of headers.yaml and the derived CSV files (3+-digit tokens, contact signs, URLs, street /
  building / box words, state and province codes, Canadian postal pattern): only paper ids, years, decision and batch
  numbers, the laboratory number UMI 2958 (part of the printed org name), I2R, and the type words "street addresses" /
  "postal codes" in notes.

## Counts

| batch | papers | slots | recorded | no_header | wrong rows | missing rows | fixes |
|---|---|---|---|---|---|---|---|
| lit_h130 | 16 / 16 | 143 | 141 | 2 (chrostowski2019 #17, #20) | 0 | 1 (#17, F1) | 4 (1 row, 3 note) |

- Rows: primary 146, additional 19, present address 3; basis prose 140, printed 27, single 1; grade A 168; locator
  `p.1 footnote` 141, `p.1 header` 27; match name 105, alias 38, ror 1, unmapped 24 (15 org strings).

### Field counts

| field | ok | wrong |
|---|---|---|
| name / slot / order (143 entries) | 143 | 0 |
| markers (143) | 143 | 0 |
| unreadable flags (143) | 142 | 1 (chrostowski2019 #17: F1) |
| blocks: org, unit, more_orgs, campus, locality, country, role, locator (63) | 63 | 0 |
| notes (16) | 13 | 3 (chrostowski2019: F1, F2; london2019: F3; xie2020b: F4) |

## Findings per paper

- pasquazi2017 (13): all marker runs match, including the printed order b, a for authors 1 and 2; blocks a-l match.
  Rulings 2-4. ok.
- fitsios2014 (11 counted): Aristotle University (Informatics) plus the Information Technologies Institute clause
  (authors 1, 2, 5), the institute alone (3, 4), Technische Universitaet Berlin (6), VTT, Espoo (7-11). ok.
- subramani2010 (4 counted): Southampton ORC (1, 3, 4), Universidad Politecnica de Valencia, Nanophotonics Technology
  Centre (2). ok.
- london2019 (13): Columbia (1, 3, 13), Hewlett Packard Labs, Palo Alto (the other ten); the page prints Geza without
  an accent, as recorded. List artefact of author 12 not noted: F3. ok.
- liu2018e (2): ruling 6. Materials Department and ECE, University of California + campus Santa Barbara. ok.
- ramirez2019 (20): ruling 7. III-V Lab (11 authors), CEA Leti (4), Tyndall, Cork (3), Nokia Bell Labs Ireland,
  Dublin (2; the number printed before the city is left out). ok.
- kwong2014a (7 counted): University of Texas at Austin (5), Omega Optics, Inc. (2, 6). ok.
- felipe2014 (8 counted): one statement for all authors, Fraunhofer HHI, Berlin. ok.
- plant2005 (6 counted): one statement, MIT with unit Lincoln Laboratory, Lexington (the committed form). ok.
- zhang2009a (4 counted): ruling 5. ok.
- chrostowski2019 (30): ruling 1. The 15 blocks match both columns of the page; author 9 "was with" the university has
  no later affiliation printed. ok except F1, F2.
- campbell2021 (1): singular "The author"; a prose block fails (CA_prose: 2 errors), `single` is the committed form. ok.
- ribeiro2020 (6): ruling 6. Ghent University - IMEC, Photonics Research Group, Ghent (the place as printed). ok.
- xie2020b (8): Zhejiang chain plus the Ningbo Research Institute clause (1, 2, 3, 8), Peking (4), McGill (5-7);
  "(Hanining)" is the printed spelling. List artefact of author 8 not noted: F4. ok.
- fang2021a (4): University of Washington ECE; author 4 also Physics (clause). ok.
- lee2013b (6 counted): one statement, IBM Thomas J. Watson Research Center, Yorktown Heights. ok.

## Rulings on the extractor's calls

1. chrostowski2019 authors 17 and 20: half confirmed.
   - Author 20 (Mirwais Aktary): confirmed unreadable. The family name is hyphenated across a line in both text layers;
     recording the author fails in both (CH_20: 2 errors). Same checker gap as in earlier batches.
   - Author 17 (Cameron Horvath): not confirmed. The reason holds only for text.md; the PDF layer has a break before
     the statement and the checker accepts a paper that verifies in either layer. Without the flag: 0 errors, one more
     row (CH_17). The page prints the name first in the Applied Nanotools statement. F1.
   - The paper stays `partial` because of author 20.
2. pasquazi2017 block e, "Optics Department" dropped: confirmed. It is printed after the third organization; as the unit
   of the block it fails, also with `skip_between` (PA_optunit, PA_optskip: 2 errors each). As a unit of CNRS it passes
   (PA_optmo: 0 errors), but the page does not say that it belongs to CNRS; dropping it with a note is the contract form
   for a department that is not contiguous with its institute.
3. pasquazi2017 block f, "Atlanta Mirror Site" in the unit: confirmed. Unit and org must be one contiguous printed
   segment; leaving it out or moving it to `skip_between` fails (PA_mirrornone, PA_mirrorskip: 2 errors each). It is the
   name of the laboratory's site, not a street or building.
4. pasquazi2017 block d: confirmed. Two organizations, the department belongs to the university (D367 structured entry).
   The block prints one place, so the Dodd-Walls Centre takes Auckland. lit_h51 has an empty locality for the centre
   because there the centre's own line prints only the country; an empty locality also passes here (PA_dwempty), so this
   rests on the extractor. Auckland is the printed place, not a statement about the centre's seat.
5. zhang2009a star: confirmed on the render in both statements (authors 3 and 4). "A*STAR Institute of ..." is the
   committed form (lit_h72). Leaving A*STAR out fails (ZH_nostar: 8 errors).
6. Present addresses: all three confirmed ("was with" = primary, "He is now with" = present address): liu2018e #1 Booz
   Allen Hamilton, Arlington, US; ribeiro2020 #1 Brolis Semiconductor, Vilnius, LT; chrostowski2019 #12 Intel Labs,
   Santa Clara, US. A regular affiliation fails (LI_aff, RI_aff, CH_aff: 2 errors each).
7. ramirez2019 order: confirmed. The YAML follows the printed line (Malhouitre 10th, Caillaud 14th); the list has
   Malhouitre 2nd. All 20 names match a slot by name; the warning is expected (D363).
8. Unmapped orgs, 15 strings as printed; org round, no YAML change. Points for curation:
   - Alias candidates: "FEMTO-ST Institute" (the registry has the alias Institut FEMTO-ST); "National Research
     University of Information Technologies, Mechanics and Optics" (org_itmo_university); "Lumerical, Inc."
     (org_lumerical_solutions is the Vancouver entry; org_lumerical is a second entry without a country, possible
     duplicate).
   - Do not alias: "Center for Research and Technology Hellas" to the Foundation for Research and Technology Hellas;
     "Brolis Semiconductor" (LT) to Brolis Sensor Technology BV (BE); "Univ. Bourgogne Franche-Comte" to Universite de
     Franche-Comte without a curation decision.

## Fixes (together 0 errors in probe FIX; the only CSV change is the added row and the outcome of chrostowski2019 #17)

- F1 chrostowski2019, author 17 and note. Replace

      - {name: "Cameron Horvath", markers: ["P7"], unreadable: true}

  with

      - {name: "Cameron Horvath", markers: ["P7"]}

  and in the note replace

      the family name of author 20 is hyphenated across a line break in both text layers and author 17 follows body text without a break in the text layer, so the checker cannot verify these two names in the subject (both unreadable, no rows; the printed statement names them with the Applied Nanotools block)

  with

      the family name of author 20 is hyphenated across a line break in both text layers, so the checker cannot verify this name in the subject (author 20 unreadable, no rows; the printed statement names this author with the Applied Nanotools block); author 17 follows body text without a break in the text layer and is verified in the PDF layer

  `status: partial` stays.

- F2 chrostowski2019 note (the statement is block P4; the note numbers the Applied Nanotools statement 7 = P7): replace

      statement 5 (was with the university

  with

      statement 4 (author 12 was with the university

- F3 london2019 note (list slot 12 is "Marco Fiorentino B"; same fix as lit_h128 F2): replace

      (prose); states and postal codes not recorded

  with

      (prose); the author list form Marco Fiorentino B is a list artefact (D412); states and postal codes not recorded

- F4 xie2020b note (list slot 8 is "Daoxin Dai A"): replace

      statement 1 names two affiliations (clause); province

  with

      statement 1 names two affiliations (clause); the author list form Daoxin Dai A is a list artefact (D412); province

After the edit, rerun `check lit_h130 --corpus lit` (expected: 0 errors, 1 warning, 169 rows, recorded 142, no_header 1).

## Probe table

| probe | change | result |
|---|---|---|
| BASE | none | 0 errors, 1 warning; derived files byte-identical |
| FIX | F1-F4 | 0 errors, 1 warning; 169 rows; unmapped_orgs.csv unchanged |
| NOTES | F2-F4 | 0 errors; the three CSV files byte-identical |
| CH_both | chrostowski2019 #17 and #20 recorded | 3 errors (#17 in the text layer only, #20 in both) |
| CH_17 / CH_20 | only #17 / only #20 recorded | 0 errors / 2 errors |
| CH_aff / CH_drop5 | Intel Labs as affiliation / dropped | 2 / 3 errors |
| CH_P2P3 | #9 on statement 2 | 5 errors |
| CH_nostuart | P1 without the second institute | 2 errors |
| LI_aff / RI_aff | present address as affiliation | 2 errors each |
| LI_joined | liu2018e joined org instead of org + campus | 0 errors; org + campus is the contract form (D301) |
| PA_optunit / PA_optskip / PA_optmo | Optics Department as unit / with skip_between / as a CNRS unit | 2 / 2 / 0 errors |
| PA_mirrorskip / PA_mirrornone | site name in skip_between / left out | 2 errors each |
| PA_dwempty / PA_dwstr | Dodd-Walls without city / university as a plain string | 0 errors each; the batch form keeps the printed place and the department |
| PA_order | author 1 markers a, b | 2 errors |
| ZH_nostar / ZH_prefix | without A*STAR / A*STAR as skip_prefix | 8 / 0 errors; the prefix form would lose a printed org name |
| RA_order | Malhouitre moved to 2nd | 0 errors; not the printed order |
| RA_leti | "CEA Leti" as one org | 0 errors; org CEA + unit Leti is the committed form |
| CA_prose | campbell2021 as a prose block | 2 errors |
| XI_noclause | xie2020b second block without `clause` | 2 errors |

## Verdict

GO once F1 is applied. No recorded row, slot, marker, role, block or locator is wrong; one row is missing because author
17 of chrostowski2019 was flagged unreadable although the PDF layer verifies the name. The seven header-slot counts (11, 4, 7,
8, 6, 4, 6) match the printed author lines. No street, building, postal code, P.O. box or e-mail text appears in the
batch, notes included.
