---
title: Fresh-context audit of the lit author-affiliation batch lit_h114 (21 papers)
date: 2026-12-10
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders and probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h114/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011 D285, D287, D301, D352, D368, D369, D416, D426, D882, D941, D1087; format from the lit_h113 audit
verdict: GO after F1 (one field, wrong org mapping on 2 rows) and F2 (note wording); 148 slots audited, 145 recorded, 3 no_header (correct); 204 rows; 1 wrong block (2 rows); 1 imprecise note; 0 privacy findings
---

# Lit header batch audit: lit_h114 (2026-12-10)

## Scope

Batch lit_h114: 21 papers (19 ok, 1 partial seki1996, 1 unreadable brinkmann1994; 6 `slots_from_header`: brinkmann1994,
dave2015, graham2022, brusberg2015, seki1996, kaur2015). 148 slots in compare.csv, 204 rows in header_rows.csv, plus
5 printed brinkmann1994 authors without slots (unreadable paper, `authors: []`). Restricted corpus: this record names
only authors, orgs, units, cities and countries; no contact, street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h114 --corpus lit --codes <id>`
  with and without `--pdf` (42 dumps, scratchpad `h114_audit/show/`). Page 1 of brinkmann1994, seki1996 and kato2019
  rendered with pdftoppm (scratchpad `h114_audit/render/`, h104 audit method) to confirm the page-render readings.
- Per slot: printed name vs the author line and the `show` author list (or the header order for the 6 header-slot
  papers); markers in both layers; block fields (org, unit chain, more_orgs, city, country); role; locator; note.
- Committed batches grepped for each form question: Jet Propulsion Laboratory blocks (11 earlier blocks record JPL
  as org with the parent not copied, D416 / D882 / D941, lit_h102 F1; the only "California Institute of Technology"
  + unit "Jet Propulsion Laboratory" block in all batches is this batch's wu2024b block 4); NB-Photonics (lit_h49 P6
  records the center as an org of its own); Laboratoire de Photonique et de Nanostructures (earlier block as org);
  Wuhan National Laboratory for Optoelectronics + Huazhong University more_orgs (6 earlier); Joint Quantum Institute
  + NIST / University of Maryland (8 earlier); NTT Corporation with the NTT lab as unit (20+ earlier); air force base
  as locality (Wright-Patterson, Hanscom); render-name unreadable authors (lit_h57 Kuwatsuka / Uchida).
- Contact markers of zhao2016c (2, 3) and mehta2014a (b, c) confirmed on the contact lines by their first characters
  only (no address read into this record).
- Address / contact scan of headers.yaml and every derived file (3+-digit tokens, contact sign, mail, URL, street /
  road / avenue / allee / route / square / building / campus / box / P.O. / zip / tel / fax / room / suite, and the
  printed street, district and business-park words of the 21 headers). Hits: years inside source ids, decision ids,
  and the type words "street addresses", "postal box", "campus" (lit_h02 precedent wording) in notes. No street,
  building, postal code, P.O. box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h114_audit/tools/probe.py` + `run.sh`, one string replacement per variant, scratch
  `LIT_BASE`, `RunLog` to `h114_audit/logs/`). BASE: 0 errors, 2 warnings (the two explicit slots); header_rows.csv,
  compare.csv, unmapped_orgs.csv and check_stamp.txt byte-identical to the batch; check_stamp matches headers.yaml
  (sha256 cfc0714f...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41. md5 of every batch file
  identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h114 | 21 / 21 | 148 (+5 unslotted, brinkmann1994) | 143 | 3 no_header (kato2019 #6, #7; seki1996 #5) | 0 | 1 note (F2) | 2 slots / 1 block (wu2024b #2 additional, #7 primary, F1) |

- Papers ok 19, partial 1 (seki1996), unreadable 1 (brinkmann1994).
- Rows: primary 157, additional 41, present address 6; basis printed 164, single 22, prose 14, grouped 4; grade A 204;
  locator `p.1 header` 187, `p.1 footnote` 17; org match name 104, alias 62, ror 3, name / ror without parenthetical
  7, unmapped 28 (13 strings).
- compare.csv: 145 `recorded`, 3 `no_header`, `order_differs` false on all.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (148 + 1 slot 0) | 149 | 0 | 0 | 0 |
| markers (incl. dropped) | 149 | 0 | 0 | 0 |
| header position / order | 21 papers | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / locality / country / clause) (70 blocks) | 69 | 0 | 0 | 1 (wu2024b block 4) |
| roles (204 rows) | 204 | 0 | 0 | 0 |
| locators (70 blocks) | 70 | 0 | 0 | 0 |
| notes (21) | 19 | 0 | 1 (brinkmann1994, F2) | 1 (wu2024b, F1: JPL parent statement missing) |

## Findings per paper

- fortier2019 (2; grouped): one author group above two unmarked blocks (NIST, Boulder; Department of Physics,
  University of Colorado, Boulder); both authors carry G1, G2. Grouped (D368) is the right basis (two blocks, no
  markers, one group). ok.
- onbasl2014 (5): markers 1, 1-2, 1, 1, 1-*; block 1 MIT, Department of Materials Science and Engineering, Cambridge,
  US; block 2 present address (cue printed), Toyohashi University of Technology, unit as printed, Toyohashi, JP
  (district before the city in the note). "C. A. Ross" auto-matched to "Caroline Anne Ross". ok.
- brinkmann1994 (unreadable; header slots): render confirms the author line (5 names, Sohler "Member, IEEE") and the
  single footnote statement "The authors are with the Angewandte Physik, Universität-GH-Paderborn, ... Paderborn,
  Germany"; both text layers read "Universitat-GH-Paderbom" / "Paderbom". Probe B1 (P1 with the render spelling) fails
  6 errors: unreadable with nothing recorded is required (heismann1994 precedent). The note's render quotation drops
  the umlaut the render prints: imprecise (F2).
- wu2025c (10 + 1 slot 0): 11 printed authors; Victor Torres-Company (marker 2) is not in the 10-name list: slot 0,
  `author_list_differs` (probe W1: 1 error without it; kruckel2017 precedent). Blocks: Purdue, School of Electrical
  and Computer Engineering, West Lafayette, US; Chalmers, Department of Microtechnology and Nanoscience, no city, SE;
  block 3 "Currently with" University of Pittsburgh, Department of Surgery, no city, US (present address; probe W2:
  2 errors as affiliation); King Saud University, Electrical Engineering Department, Riyadh, SA; block 5 "Currently
  with" Torch Technologies, Eglin Air Force Base, US (present address; base as locality, Wright-Patterson precedent).
  Cong Wang 1, 3; Leaird 1, 5; dagger (equal contribution) ignored. ok.
- ishida2017 (7): capitals as printed; blocks 1-3 as printed ("Depertment" misprint kept), all Tokyo, JP. ok.
- umeki2016 (8): capitals; NTT Network Innovation Labs (Yokosuka) and NTT Device Technology Labs (Atsugi) as units of
  NTT Corporation (20+ earlier blocks in this form). Markers checked author by author. ok.
- kato2019 (8; 2 slot 0): single block Fujitsu Limited, Kawasaki, JP, printed with a superscript 1 that no author
  carries (render confirms: no author markers); `single` with marker "" is the only passing form (probe K3 as
  printed "1": 9 errors). Tomohiro Yamauchi explicit slot 3 (list "T. Vamauchi", plain misspelling, initials agree;
  probe K2: 1 error without it). Yu Tanaka (list "Victoria Tanaka") and Yuichi Akiyama (list "V. Akiyama") slot 0 by
  D287 / D369 (different given name, differing first initial). ok.
- wu2024b (9): markers verified; blocks 1-3 and 5 ok. Block 4 is printed "Jet Propulsion Laboratory, California
  Institute of Technology, Pasadena" and is recorded as org California Institute of Technology with unit Jet
  Propulsion Laboratory: wrong under D416 / D882 / D941 (JPL as org, parent not copied; every other JPL block in the
  batches). Effect: Briggs (slot 7, primary) and Ledezma (slot 2, additional) map to org_caltech instead of
  org_jet_propulsion_laboratory. F1.
- dhoore2016 (5): single unmarked block; org Ghent University-imec (dash-joined, D426), unit Photonics Research Group,
  Department of Information Technology, more_orgs Center for Nano- and Biophotonics (NB-Photonics) printed after the
  joined org without a university name; Ghent, BE. The center cannot be a unit (printed after the org, not one
  contiguous segment); a further org is the only form that keeps it, and lit_h49 P6 records it as an org. Maps by
  alias to org_ghent_university. Probe D1 (center dropped): 0 errors, so the more_orgs entry is a coverage choice,
  correct. ok.
- dave2015 (8; header slots): blocks 1-6 as printed; block 2 no city (locality ""); block 3 locality Bruxelles as
  printed; block 5 Laboratoire de Photonique et de Nanostructures with more_orgs "CNRS-UPR20" (printed as a separate
  comma field; D285 French joint-unit rule); Raineri 5, 6. ok.
- graham2022 (25; header slots): 25 names and markers match both layers; blocks 1-5 as printed (ColdQuanta UK,
  Oxford, GB; Riverlane, Cambridge, GB); present-address footnotes "∗", "†", "‡" (cue Present address) on Marra,
  Grinkemeyer, Kwon, each Department of Physics + university, no place printed: locality and country empty,
  `p.1 footnote`. Probe GR1 (Kwon without ‡): 3 errors. ok.
- zhang2014f (8): blocks as printed; Institute of Microelectronics, A*STAR parent not copied; Hochberg 1, 2, 3. ok.
- tang2021a (5): one "The authors are with" statement + "and also with" clause (BNRist, Tsinghua University,
  Beijing, CN); all 5 carry P1, P2; probe T1 (no clause flag): 4 errors. ok.
- mehta2014a (7): parenthesis markers; a = equal contribution (dropped), b and c = contact lines (dropped, confirmed);
  block 2 unit chain as printed; C. D. Bruzewicz explicit slot 3 (list "Colin Bruzewicz", distinctive family name,
  D369; probe M1: 2 errors without it). ok.
- brusberg2015 (4; header slots): blocks Fraunhofer Institute for Reliability and Microintegration, Berlin; ILFA
  Feinstleitertechnik GmbH, Hannover; Technical University of Berlin, Berlin; all DE. ok.
- seki1996 (5; header slots; partial): one "The authors are with" statement, NTT Opto-electronics Laboratories,
  Atsugi, JP (prefecture and postal line not recorded; displaced publisher / body lines in both layers, note
  accurate). Render confirms author 5 "Kiyoyuki Yokoyama"; both layers read "Fhyoyulu Yokoyama". Recorded with the
  render name and `unreadable: true` (lit_h57 Kuwatsuka form). Probe S1 (readable): 0 errors, so the flag is the
  extractor's conservative choice, not a checker requirement (O2). ok.
- zhao2016c (6): one marked block "Wuhan National Laboratory for Optoelectronics & School of ..., Huazhong University
  of Science and Technology, Wuhan, China": WNLO org + Huazhong more_orgs, school between dropped (D288; 6 earlier
  blocks identical). Lu 1 + 2 dropped, Guo 1 + 3 dropped (contact lines). ok.
- kaur2015 (10; header slots): blocks as printed: imec/Ghent University (joined, kept), Ghent University-imec,
  Ghent University (Centre for Nano- and Biophotonics), Ghent University-iMinds-imec (department printed directly
  before it, no comma), Technische Universität München, Walter Schottky Institut, Garching, DE. Markers per author
  verified. ok.
- yu2021 (6): NIST blocks (Boulder; Gaithersburg), University of Colorado; block 4 Joint Quantum Institute + NIST,
  University of Maryland, College Park (8 earlier identical). ok.
- karpov2019 (6): single unmarked block "Swiss Federal Institute of Technology in Lausanne (EPFL), <postal code>,
  Switzerland": org as printed, locality empty (Lausanne printed only inside the name), CH. Probe E1 (locality
  Lausanne): 0 errors, so the checker accepts both; empty follows the "first printed city" rule strictly. ok.
- aflatouni2015a (4): Caltech Department of Electrical Engineering, Pasadena; University of Pennsylvania, Department
  of Electrical and Systems Engineering, Philadelphia; Aflatouni 1, 2. ok.

## Fixes

- F1 wu2024b block 4: JPL as org, parent not copied (D416 / D882 / D941, lit_h102 F1). In headers.yaml replace

      - {marker: "4", basis: printed, org: "California Institute of Technology", unit: "Jet Propulsion Laboratory", locality: "Pasadena", country: "US"}

  with

      - {marker: "4", basis: printed, org: "Jet Propulsion Laboratory", locality: "Pasadena", country: "US"}

  and the wu2024b note

      note: "preprint; asterisk marks the corresponding author; states and postal codes not recorded"

  with

      note: "preprint; asterisk marks the corresponding author; block 4 prints Jet Propulsion Laboratory with its parent California Institute of Technology (parent not copied, D416); states and postal codes not recorded"

  Probe FIX: 0 errors; Briggs (slot 7) and Ledezma (slot 2, additional) move from org_caltech to
  org_jet_propulsion_laboratory (match name); unmapped_orgs.csv unchanged.
- F2 brinkmann1994 note: the render prints the umlaut. Replace `Angewandte Physik, Universitat-GH-Paderborn` with
  `Angewandte Physik, Universität-GH-Paderborn` (note only; no row change).

## Observations (no YAML change)

- O1 Country not verified on footnote present-address blocks: probe G1 (graham2022 "‡" block country "US", no
  country printed) passes 0 errors. The batch records "" correctly. Owner list (checker gap).
- O2 Render-name authors are handled two ways in committed batches: lit_h57 (given name garbled) `unreadable`,
  lit_h102 ochiai1995 S. Forouhar (family name garbled, render name) readable with rows. seki1996 follows lit_h57;
  the checker accepts either (probe S1). A one-line contract rule would settle it.
- O3 kato2019 list forms "Victoria Tanaka", "V. Akiyama", "T. Vamauchi" are author-list artefacts (render prints Yu
  Tanaka, Yuichi Akiyama, Tomohiro Yamauchi): D412 author-list correction candidates. The explicit-slot check does not
  enforce D287 (probe K1, Yu Tanaka slot 6: 0 errors); slot 0 is the rule.
- O4 Torch Technologies (wu2025c), CNRS-UPR20, Laboratoire de Photonique et de Nanostructures, Université Paris Denis
  Diderot (dave2015), ColdQuanta UK, Riverlane (graham2022) and the other 13 unmapped strings go to the org round.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 2 warnings; derived files byte-identical | batch as written |
| J1 | wu2024b block 4 JPL as org | 0 errors | F1 form passes; maps to org_jet_propulsion_laboratory |
| FIX | F1 + F2 | 0 errors | only wu2024b rows #2 / #7 change |
| B1 | brinkmann1994 P1 with render spelling, 5 authors | 6 errors | unreadable required |
| S1 | seki1996 Yokoyama readable | 0 errors | flag is a choice (O2) |
| K1 | kato2019 Yu Tanaka slot 6 | 0 errors | D287 not enforced (O3) |
| K2 | kato2019 Yamauchi without slot | 1 error | explicit slot required |
| K3 | kato2019 block as printed marker 1 | 9 errors | `single` required |
| W1 | wu2025c Torres-Company without slot 0 | 1 error | slot 0 required |
| W2 | wu2025c block 3 as affiliation | 2 errors | present-address cue verified |
| W3 | wu2025c block 5 locality empty | 0 errors | base as locality is a choice (precedent) |
| E1 | karpov2019 locality Lausanne | 0 errors | empty kept (first printed city rule) |
| G1 | graham2022 ‡ block country US | 0 errors | country unchecked on footnote blocks (O1) |
| FO1 | fortier2019 Baumann G1 only | 2 errors | grouped blocks verified |
| D1 | dhoore2016 without NB-Photonics more_orgs | 0 errors | more_orgs is coverage, kept |
| D2 | dave2015 block 5 without CNRS-UPR20 | 0 errors | same |
| M1 | mehta2014a Bruzewicz without slot | 2 errors | explicit slot required |
| T1 | tang2021a P2 without clause | 4 errors | clause flag required |
| O1 | onbasl2014 block 2 as affiliation | 2 errors | present-address cue verified |
| Z1 | zhao2016c Huazhong org + school unit | 2 errors | WNLO first field as printed |
| KA1 | kaur2015 block 1 imec + more_orgs Ghent University | 0 errors | joined form kept as printed (D426) |
| GR1 | graham2022 Kwon without ‡ | 3 errors | symbol present-address markers verified |

## Verdict

GO after F1 and F2. F1 (wu2024b block 4 Jet Propulsion Laboratory as org, parent not copied, note line) corrects the
org mapping of 2 rows; F2 is note wording. Every extractor call named in the brief holds: brinkmann1994 unreadable
(render Universität-GH-Paderborn, OCR Paderbom, nothing recorded); seki1996 partial with the render name and
`unreadable: true`; 6 header-slot papers; wu2025c Torres-Company slot 0; kato2019 Yamauchi slot 3, Yu Tanaka and
Yuichi Akiyama slot 0, `single`; mehta2014a Bruzewicz slot 3; fortier2019 grouped; graham2022 place-less present
addresses; wu2025c Currently-with present addresses with Eglin Air Force Base; joined orgs as printed; NB-Photonics
and CNRS-UPR20 in more_orgs; karpov2019 empty locality. No street, building, postal code, P.O. box or e-mail text
anywhere, notes included.
