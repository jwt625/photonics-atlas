---
title: Fresh-context audit of the lit author-affiliation batch lit_h115 (21 papers)
date: 2026-12-10
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps / page-render crops / probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h115/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts (prose statements and clause blocks D354 / D361 / D366, grouped D368, campus D301, joint units D285, locality D288, present-address cues D442, single-author "The author" precedent); format from the lit_h113 audit
verdict: GO; 135 slots audited, 134 recorded + 1 no_header (mcintyre1972, unreadable by design), 184 rows; 0 wrong slots; 0 wrong fields; 0 gaps to record; 1 optional note fix (F1, masini2001); 0 privacy findings
---

# Lit header batch audit: lit_h115 (2026-12-10)

## Scope

Batch lit_h115: 21 papers. Printed markers for 13 (wang2016f, davies2013, parrain2015, pham2016, yang2014b, chen2015f,
davanco2012, wang2014i, mohsin2014, liu2016d, debnath2017, li2016a, plus the present-address marker of schuck2013a);
single unmarked block for 4 (shao2016, song2019b, mcintyre1972, zeng2014); IEEE prose footnote statements for 3 (hu2009,
hsu2018, masini2001); grouped for 1 (takesue2007); layout + present address for 1 (schuck2013a). 135 slots in
compare.csv, 8 papers `slots_from_header` (exactly the papers.csv rows with `n_authors_meta` 0: davies2013,
parrain2015, hu2009, mcintyre1972, mohsin2014, takesue2007, masini2001, zeng2014), 184 rows. Restricted corpus: this
record names only authors, orgs, units, cities and countries; no contact, street, building, postal, mail-code or box
text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h115 --corpus lit --codes <id>`
  with and without `--pdf`; dumps in the session scratchpad `h115_audit/show/` only. mcintyre1972 (author line in
  neither text layer) checked on a 200 dpi render of the top of page 1 (`h115_audit/render/`).
- Per paper: author line vs YAML (names, order, markers, dropped markers), every block (marker, basis, org, more_orgs,
  campus, unit, locality, country, role, clause, locator), the metadata slot list, and the note.
- Precedents grepped in committed batches: Caswell locality (lit_h109 Bookham), MPQ / LPN joint-unit form (lit_h91
  identical), University of Massachusetts + campus Boston (4 committed), CINTRA CNRS/NTU/THALES (3), UCSD + La Jolla
  with empty country, AMO / AMICA, CREST / JST and NTT laboratory forms, Sun Yat-sen state key laboratory unit chain
  (25), Lincoln Laboratory as MIT unit, the single-author "The author" footnote handled as `single` (lit_h72, h87
  brackett1990, h89, h93), the unmarked-block + present-address shape (hausmann2014 / mueller2010 `single`,
  park2005 / alloatti2016 `layout`), Roma Tre with INFN / CNISM (lit_h112 colace2007), Institut FEMTO-ST (lit_h69
  clemmen2009).
- Address / contact scan of headers.yaml and every derived file (3+-digit tokens, contact sign, mail / e-mail, URL,
  street / road / rue / avenue / drive / box / P.O. / building / block / level / floor / room / suite / plaza / park /
  tel / fax / phone / zip / postal / cedex, every street, site, zone, postal and mail-code token printed in the 21
  headers). Hits: only years inside source ids, the type words "street", "postal", "building", "business park
  name", "mail code", "region code" in notes, and the city names Phoenix and College Park. No street, building,
  postal code, P.O. box or e-mail text anywhere, notes included; INFM-RM3, the UMI number, the mail code and the
  Futian / Westfield site names are not copied.
- Probes on scratch copies (`h115_audit/tools/probe.py`, one string replacement per variant, scratch `LIT_BASE`,
  `RunLog` to `h115_audit/logs/`). BASE: 0 errors, 0 warnings; header_rows.csv, compare.csv, unmapped_orgs.csv and
  check_stamp.txt byte-identical to the batch; check_stamp matches headers.yaml (sha256 a3162b85...). Checker
  `scripts/ofc_headers.py` last modified 2026-12-02 01:41. md5 of every batch file identical before and after the
  audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h115 | 21 / 21 | 135 | 134 | 1 (mcintyre1972 #1) | 0 | 0 (1 note wording, F1) | 0 |

- Papers: ok 20, partial 1 (mcintyre1972), unreadable 0.
- Rows: 184; primary 163, additional 20, present address 1 (schuck2013a Pernice); basis printed 126, prose 27, single
  19, grouped 9, layout 3; grade A 181, B 3 (schuck2013a Yale layout block); org match 126 rows mapped, 58 rows
  unmapped (15 strings).
- compare.csv: 134 `recorded`, 1 `no_header` (mcintyre1972 #1), `order_differs` false on all.
- Per paper (slots / rows): wang2016f 8 / 13; davies2013 10 / 10; parrain2015 10 / 36; shao2016 11 / 11; hu2009 5 / 7;
  hsu2018 11 / 12; pham2016 10 / 10; yang2014b 6 / 8; chen2015f 5 / 5; davanco2012 10 / 12; song2019b 6 / 6;
  mcintyre1972 1 / 0; wang2014i 3 / 3; mohsin2014 6 / 6; schuck2013a 3 / 4; takesue2007 7 / 9; liu2016d 5 / 5;
  debnath2017 6 / 6; masini2001 5 / 8; zeng2014 2 / 2; li2016a 5 / 11.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (135) | 135 | 0 | 0 | 0 |
| markers (134 readable + 1 unreadable) | 135 | 0 | 0 | 0 |
| header position / order | 135 | 0 | 0 | 0 |
| blocks (org / unit / locality / country / campus / clause) (57 blocks, 184 rows) | 57 | 0 | 0 | 0 |
| roles | 184 | 0 | 0 | 0 |
| locators | 57 | 0 | 0 | 0 |
| notes (21) | 20 | 0 | 1 (masini2001, F1) | 0 |

## Findings per paper

- wang2016f (8; printed): author line and markers as printed in both layers; marker 5 (equal-contribution line) on
  authors 1 and 2 in `dropped_markers` (W1: dropping the entry, 2 errors); asterisk = contact line. Blocks: Purdue ECE,
  West Lafayette, US; Universidad Tecnológica de Pereira, Facultad de Ingenierías, Pereira, CO (region code and postal
  code after Pereira not copied); Purdue Birck Nanotechnology Center; Purdue Quantum Center. "Jose" as printed (list
  "José"). ok.
- davies2013 (10; printed in parentheses; header slots): 10 names in printed order; markers (1) x7, (2) Fourte, (3) Mo,
  Xu. Block 1 Oclaro Technology Ltd, Caswell (first printed place, D288; Towcester and the county in the note; lit_h109
  Bookham Caswell precedent; D1 Towcester also passes, so the D288 rule decides), GB; block 2 Paignton, GB (business
  park name not copied); block 3 Shenzhen, CN (street and free-trade-zone name not copied). ok.
- parrain2015 (10; printed; header slots): names incl. "Eduardo Gil Santos" across the line break; block 1 MPQ as org
  with Université Paris Diderot, CNRS, Sorbonne Paris Cité in more_orgs (UMR number not copied; identical to lit_h91);
  block 2 "Laboratoire de Photonique et de de Nanostructures" (doubled "de" as printed) + CNRS, Marcoussis, FR. ok.
- shao2016 (11; single): one unmarked block, Sun Yat-sen University with the state key laboratory + three schools unit
  chain (25 committed rows use the same chain form), Guangzhou, CN. ok.
- hu2009 (5; prose; header slots): statements read in both layers. P1 Hu + Berggren MIT EECS, Cambridge, US; P2
  Holzwarth "Department of Material Science and Engineering" (singular, as printed); P3 Masciarelli "was with" MIT EECS,
  Cambridge, country "" (the MIT clause prints no country; H1 country US, 2 errors) + P4 `clause: true` Politecnico di
  Torino, Dipartimento di Elettronica, III Facoltà di Ingegneria, Torino, IT (H3 without clause 4 errors, H5 without P4
  3 errors); P5 Dauler MIT EECS + P6 pronoun statement "He is also with" MIT, unit Lincoln Laboratory, Lexington, US,
  role affiliation / additional (H2 without P6 3 errors, H4 as present address 2 errors; committed Lincoln Laboratory
  unit form). ok.
- hsu2018 (11; prose): statement 1 (7 authors) NCTU Department of Photonics, Hsinchu, TW; statement 2 (Wu, Tsang)
  CUHK Department of Electronic Engineering, Hong Kong, HK; statement 3 Chow P3 NCTU + P4 `clause: true` "and also with
  The Chinese University of Hong Kong, Hong Kong" (no unit, HK) (HS1 without P4 3 errors, HS2 without clause 4 errors);
  statement 4 Yeh Feng Chia University, Taichung, TW. "Yin-Chieh Lai" as printed (list "Yinchieh Lai", auto-matched).
  ok.
- pham2016 (10; printed): University of Arkansas EE, Fayetteville; ASM, Phoenix; University of Massachusetts + campus
  Boston (printed without comma; committed form x4), Department of Engineering, Boston; Arktonics LLC, Fayetteville; all
  US. ok.
- yang2014b (6; printed): Yang 1,2,3; IME (A*STAR parent not copied, contract), Singapore, SG; NTU with the Novitas /
  NCE / EEE unit chain; CINTRA CNRS/NTU/THALES (committed x3; UMI number and building name not copied). ok.
- chen2015f (5; printed): HUST unit "Wuhan National Laboratory for Optoelectronics & School of Optical and Electronic
  Information", Wuhan, CN; Huawei Technologies, Transmission Technology Research Department, Shenzhen, CN. ok.
- davanco2012 (10; printed, arXiv): markers 1,2 / 3 / 4 / 4 / 1,2 / 5 x3 / 3 / 1 as printed; asterisk and dagger
  contact symbols. NIST CNST Gaithersburg US; University of Maryland + campus College Park, Maryland NanoCenter, US;
  University of California + campus San Diego, La Jolla, country "" (no country printed; committed identical form);
  Politecnico di Milano, Dipartimento di Elettronica e Informazione, Milano, IT; IBM Thomas J. Watson Research Center,
  Yorktown Heights, country "" (New York is the state). "Imad Agha" / "William M.J. Green" as printed. ok.
- song2019b (6; single): IMEC, Leuven, BE; asterisk contact. "Tangla D Kongnyuy", "Roelof Jansen" as printed (list
  forms auto-matched). ok.
- mcintyre1972 (1; partial; header slots): the render prints "ROBERT J. McINTYRE, SENIOR MEMBER, IEEE"; neither text
  layer carries the author line, so `unreadable: true` (MC2 readable: 2 errors) is the lit_h87 brackett1990 handling.
  Footnote statement "The author is with" RCA Ltd., Research Laboratories, Ste. Anne-de-Bellevue (hyphenated across the
  line, as printed), province abbreviation not copied, Canada -> CA; recorded `single`, `p.1 footnote`. No rows by
  design. ok (O2).
- wang2014i (3; printed): McGill ECE, Montreal, CA; Strathclyde EEE, Glasgow, GB ("UK" printed). ok.
- mohsin2014 (6; printed; header slots): AMO GmbH with unit AMICA (printed before the org; committed form), Aachen, DE;
  RWTH University Aachen (as printed), Chair of High Frequency Electronics, Aachen, DE. ok.
- schuck2013a (3; layout + printed present address): one unmarked Yale block (Department of Electrical Engineering, New
  Haven, US) for all; "*" on Pernice points to the "Current address:" line, KIT Institute of Nanotechnology, Karlsruhe,
  DE, role present_address (D442; S2 as affiliation 3 errors). Derived rows give Pernice Yale primary + KIT present
  address (checker `regular_only`, the hausmann2014 primary-row form). Basis `layout` grade B follows the contract
  ("a single unmarked block next to marked blocks stays layout") and the latest precedents park2005 / alloatti2016;
  `single` also passes (S1, O1). ok.
- takesue2007 (7; grouped; header slots, arXiv): group 1 (Takesue, Tokura) above G1 NTT Corporation / NTT Basic
  Research Laboratories, Atsugi, JP and G2 Japan Science and Technology Agency / CREST, Kawaguchi, JP (joined by "and";
  committed CREST form); group 2 (Fukuda ... Itabashi) above G3 NTT Corporation / NTT Microsystem Integration
  Laboratories, Atsugi, JP (prefecture in the note). T1 / T2 (G2 dropped, Fukuda on G1) fail the D368 position check.
  ok.
- liu2016d (5; printed, capitals): Beijing University of Technology with the key-laboratory / ministry / college unit
  chain ("The" as printed), Beijing, CN; George Washington University ECE + SEAS chain, Washington, US. ok.
- debnath2017 (6; printed, capitals): Southampton Faculty of Physical Sciences and Engineering / Optoelectronics Research
  Centre, Southampton, GB; "ABDELRAHMAN AL-ATTILI" rejoined across the hyphenated break. ok.
- masini2001 (5; prose; header slots): statement 1 (Masini, Colace, Assanto) prints "Department of Electronic
  Engineering and National Institute for the Physics of Matter INFM-RM3, Terza University of Rome, Rome, Italy";
  statement 2 (Luan, Kimerling) MIT Department of Materials Science and Engineering, Cambridge, US. The extractor's form
  (org INFM, unit the department, more_orgs Terza University of Rome, acronym and unit code not copied) checked against
  every alternative: university as org + INFM in more_orgs (MA1) or alone (MA2), department + INFM as one unit chain
  (MA5) all fail the unit-org contiguity check (D246); structured more_orgs university + department (MA7) and dropping
  the unit (MA4) fail the statement-start check (D354); copying "INFM-RM3" (MA3) trips the room scan (D244). The
  written form is the only checker-valid one that keeps the department and both organizations, and both orgs get rows
  for all three authors. Caveat: unlike Institut FEMTO-ST (lit_h69 clemmen2009, where the Département d'Optique is a
  sub-unit of the institute), this department belongs to the university (the same group's statement in lit_h112
  colace2007 is recorded with University Roma Tre as org and the department as its unit), so the unit sits on the INFM
  row. Rows accepted; the note's "Institut FEMTO-ST form" label overstates the analogy: F1 (note only, optional). The
  editor sentence carries no marker and is not an affiliation. ok.
- zeng2014 (2; single; header slots): two departments joined by "and" as one unit, University of Colorado + campus
  Boulder, Boulder, US; "Miloš A. Popović" written with the intended letters (detached accents, D282). ok.
- li2016a (5; printed, Laser & Photonics Reviews): author markers 1,2 / 1,2,3 / 3 / 1,2 / 1,2,4 identical in both
  layers; the five blocks are printed below the start of the introduction, recorded `p.1 footnote` (L3 `p.1 header`
  also passes). Ghent University-IMEC (dash-joined, D426), Photonics Research Group, Ghent, BE; Ghent University, Center
  for Nano- and Biophotonics (NB-photonics), locality "" (no city printed), BE; "Hewlett Packards Labs" (misprint kept),
  Palo Alto, US; IMEC, Leuven, BE. Block 5 Luceda Photonics carried by no author in either layer: not recorded (L1
  recording it: "used by no author", L2 adding marker 5 to Bogaerts: 2 errors). ok.

## Extractor calls (verified)

1. mcintyre1972 partial, author unreadable, footnote recorded as `single`: confirmed (render read; lit_h87 brackett1990
   and four "The author" single-author precedents; MC2).
2. hu2009 Masciarelli "was with" MIT, country "", plus the Torino clause block; Dauler additional Lincoln Laboratory
   from the pronoun statement: confirmed (H1-H5).
3. hsu2018 Chow "and also with" CUHK clause block: confirmed (HS1, HS2).
4. masini2001 institute-as-org form: confirmed as the only checker-valid form (MA1-MA7); note wording F1.
5. schuck2013a Yale `layout` grade B, Pernice KIT present address with Yale primary: confirmed (S1 `single` also valid:
   O1).
6. takesue2007 grouped G1-G3: confirmed (T1, T2).
7. li2016a blocks below the introduction start as `p.1 footnote`; Luceda block 5 carried by no author, not recorded:
   confirmed (L1-L3).
8. wang2016f equal-contribution marker 5 dropped on authors 1 and 2: confirmed (W1).
9. davies2013 locality Caswell: confirmed (D288 first printed place; lit_h109 precedent; D1).
10. slots_from_header on exactly the 8 papers with `n_authors_meta` 0: confirmed (each `show` prints "[no author list:
    slots_from_header (D352)]").

## Fixes

F1 (optional, note only; masini2001). In `data/_staging/people/lit_headers/lit_h115/headers.yaml`, item
`- source_id: lit:masini2001`, `note:` line, replace

    the institute recorded as org with the department as unit and the university in more_orgs (Institut FEMTO-ST form, D285), since the acronym and unit code break the department-university segment;

with

    the acronym and unit code break the department-university segment, so the institute is recorded as org with the department as unit (the only checker-valid form that keeps the department and both organizations; unlike Institut FEMTO-ST, the department is not a sub-unit of the institute: the same group statement in lit_h112 colace2007 records it under the university) and the university in more_orgs;

Probe F1: 0 errors, 0 warnings; header_rows.csv, compare.csv and unmapped_orgs.csv byte-identical (only
check_stamp.txt changes on the re-check).

## Observations (no YAML change)

- O1 Unmarked block + present-address-only marker: committed precedents are split (`single` grade A: lit_h29
  hausmann2014, lit_h85 mueller2010; `layout` grade B: lit_h92 park2005, lit_h97 alloatti2016, now schuck2013a). The
  checker accepts both (S1). The contract wording supports `layout`; the h92 audit O1 raised the same split. Owner
  ruling still open.
- O2 mcintyre1972: with the author unreadable, `prose` P1 also passes 0 errors (MC1), so the note's statement that the
  prose check does not read "The author" as naming the author is not exercised here (it is the brackett1990 wording).
  No rows either way.
- O3 Checker gap: the unit-org contiguity check (D246) allows at most 10 letters between unit and org, so a department
  scoped by a university printed after a separate institute with an acronym ("Department ... and Institute X ABBR-N,
  University Y") cannot be recorded with the university as the department's org; a `more_orgs` member between unit and
  org (as `skip_between` for building names) would allow the colace2007 form. Owner list.
- O4 Org round (15 unmapped strings, 58 rows); registry entries that look like targets (names only, for the curation
  stream): Oclaro Technology Ltd -> org_oclaro (GB, CN); Hewlett Packards Labs (misprint) -> org_hewlett_packard_labs;
  Laboratoire de Photonique et de de Nanostructures -> org_cnrs_laboratory_for_photonics_and_nanostructures; RWTH
  University Aachen -> org_rwth_aachen_university; Terza University of Rome -> org_roma_tre_university. No registry
  name seen for National Institute for the Physics of Matter (INFM), MPQ, Université Paris Diderot, Sorbonne Paris
  Cité, ASM, Arktonics LLC, University of Arkansas, Beijing University of Technology, Feng Chia University.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived files byte-identical | batch as written |
| W1 | wang2016f Wang without dropped marker 5 | 2 errors | equal-contribution marker must be accounted for |
| D1 | davies2013 locality Towcester | 0 errors | review-only; D288 first printed place keeps Caswell |
| H1 | hu2009 P3 country US | 2 errors | no country printed in the MIT clause |
| H2 | hu2009 Dauler without P6 | 3 errors | pronoun statement verified |
| H3 | hu2009 P4 without clause | 4 errors | clause flag required |
| H4 | hu2009 P6 as present address | 2 errors | "also with" is additional |
| H5 | hu2009 Masciarelli without P4 | 3 errors | clause block verified |
| HS1 | hsu2018 Chow without P4 | 3 errors | clause block verified |
| HS2 | hsu2018 P4 without clause | 4 errors | clause flag required |
| MA1 | masini2001 org university, more_orgs INFM, unit department | 2 errors | unit-org contiguity (D246) |
| MA2 | masini2001 org university, unit department, no INFM | 2 errors | same |
| MA3 | masini2001 more_orgs "... INFM-RM3" | 8 errors | room scan (D244) + contiguity |
| MA4 | masini2001 no unit | 4 errors | statement start (D354) |
| MA5 | masini2001 unit department + INFM, org university | 2 errors | contiguity (unit code in the gap) |
| MA6 | masini2001 without the university | 0 errors | review-only; drops a printed org |
| MA7 | masini2001 university + department as structured more_orgs | 4 errors | statement start (D354) |
| MC1 | mcintyre1972 prose P1 on the unreadable author | 0 errors | O2; no rows either way |
| MC2 | mcintyre1972 author readable | 2 errors | author line not in the text layers |
| S1 | schuck2013a Yale block `single` | 0 errors | O1 |
| S2 | schuck2013a "*" block as affiliation | 3 errors | present-address cue verified |
| T1 | takesue2007 Takesue without G2 | 2 errors | grouped position check |
| T2 | takesue2007 Fukuda on G1 | 6 errors | grouped position check |
| L1 | li2016a block 5 recorded, no carrier | 1 error | block used by no author |
| L2 | li2016a Bogaerts + marker 5 | 2 errors | marker 5 not printed on Bogaerts |
| L3 | li2016a block 1 locator `p.1 header` | 0 errors | review-only; footnote is the accurate locator |
| F1 | masini2001 note wording | 0 errors; derived files identical | fix as proposed |

## Verdict

GO. 21 papers, 135 slots (134 recorded, mcintyre1972 #1 unreadable with no rows by design), 184 rows; no wrong slot,
marker, field, role or locator; no street, building, postal code, P.O. box or e-mail text anywhere, notes included.
One optional note-only fix (F1, masini2001: the department is the university's, the institute-as-org form is forced
by the contiguity check, not a FEMTO-ST analogue). Open owner items: O1 (single vs layout for an unmarked block with a
present-address marker), O3 (contiguity gap for a separate institute printed between a department and its
university).
