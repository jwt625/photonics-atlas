---
title: Fresh-context audit of the lit author-affiliation batch lit_h112 (27 papers)
date: 2026-12-09
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h112/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D412, D426, D442, D466, D699); D246, D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h110 audit
verdict: GO after F1 (note only, no row change); 187 slots audited, 187 recorded; 0 wrong slots; 0 wrong fields; 0 gaps to record; 1 note claim not supported by the source (F1); 0 privacy findings
---

# Lit header batch audit: lit_h112 (2026-12-09)

## Scope

Batch lit_h112: 27 papers. IEEE prose footnote statements for 17 (colace2007, aalto2019, chen2016f, dai2006a,
barrios2004, holmes2005, halir2010a, john2012, huffman2018, kang2014, moreira2013, doerr2011b, zaoui2013,
bogaerts2019, soganc2009, feng2010, doerr2011c); numbered blocks for 10 (zhou2023d,
youngblood2015, saynatjoki2011, liu2021e, nomura2010, clementi2023, runge2012, gardes2022, hu2025c, tu2012).
All blocks on page 1 (`p.1 header` 111 rows, `p.1 footnote` 100 rows). 187 slots in compare.csv, 11 papers
`slots_from_header` (exactly the papers.csv rows with `n_authors_meta` 0: 87 slots; 100 list slots for the other 16).
Restricted corpus: this record names only authors, orgs, units, cities and countries; no paper text is quoted, and no
contact, street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h112 --corpus lit --codes <id> --pdf`
  (all 27); output in the session scratchpad `h112_audit/show/` only. Markers read in the PDF layer for the 10
  numbered-block papers; statement subjects and fields read in both layers for the 17 prose papers.
- Symbol footnotes: the target of each asterisk / dagger / hash checked by the first characters of the footnote line in
  `text.md` only (contact text not copied): contact lines for saynatjoki2011, runge2012, tu2012, clementi2023 (end of
  paper), gardes2022 (Correspondence line), youngblood2015, liu2021e, zhou2023d, hu2025c (equal-contribution and
  corresponding-author lines). nomura2010: the asterisk after M. Nomura has no footnote anywhere in `text.md` (no
  contact line, no correspondence wording; F1).
- Per slot: printed name vs the `show` author list (or the header order for the 11 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subjects, clauses, coverage).
- Committed batches grepped for each form question: Ghent University with IMEC (two-org form lit_h01 / h05 / h43 /
  h110 vs whole dash-joined string lit_h10 / h19 / h26 / h50 / h72 / h111, D426: both forms accepted, same org ids);
  IMB-CNM / CSIC after the institute not copied (lit_h14, h65, h100, h106) vs copied when parenthesized directly in the
  name (h85, h89); INFN section as `more_orgs` (lit_h94); "and the" unit chains (Purdue, Sun Yat-sen, McMaster, Laval,
  MIT, about 8 earlier blocks); Quantum Nanoelectronics Research Center as a Tokyo Tech unit (h29, h59, h81);
  hyphenated country left empty (lit_h09, h20 x2, h59, h104); explicit slots for misspelled family names (h05
  Tieyin / Tieying, h72 Spuessens, h80 Kaertner, h51 Xhao); nickname slots (h111 Alex / Alexander Fang); type word
  "P.O. box" in notes without a number (8 earlier notes); Kotura Inc. (7 earlier blocks).
- All 211 rows of `header_rows.csv` read by paper: roles primary 196, additional 13, present address 2; basis printed
  111, prose 100; grade A 211; org match name 165, ror 16, alias 9, alias:no_parenthetical 2, unmapped 19 (7 strings).
  `compare.csv`: 187 `recorded`, 0 `order_differs`.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail domain, phone, fax, tel,
  street, road, str., avenue, ave, boulevard, drive, highway, suite, room, hall, building, bldg, box, P.O., cedex, zip,
  s/n, campus, park, each street / site token printed in this batch's blocks searched by its printed spelling and not
  repeated here, every 3+-digit token, UK postal format). Hits: type words in notes ("street address", "street
  fragments", "P.O. box", "campus name") and the comment lines; "campus" as the D301 field; "Park" in the name Mi
  Kyoung Park and the city Monterey Park; the date in the comment. No street, building, postal code, P.O. box number
  or e-mail text anywhere, notes included. District named in a note: Meguro (nomura2010, D366).
- Probes on scratch copies (`h112_audit/tools/probe.py` + one edit file per variant in `h112_audit/edits/`; scratch
  `LIT_BASE` holding a copy of lit_h112, `RunLog` redirected to `h112_audit/logs/`). BASE: 0 errors, 2 warnings
  (explicit slots holmes2005 #2, moreira2013 #5), derived files byte-identical to the stamped ones; `check_stamp.txt`
  matches `headers.yaml` (sha256 92fb4e81...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41,
  before the extractor's check (2026-12-09 21:44), unchanged during the audit. md5 of every repo batch file identical
  before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h112 | 27 / 27 | 187 | 187 | 0 | 0 | 0 (1 note, F1) | 0 |

- Papers ok 27, partial 0, unreadable 0. `slots_from_header` 11; `author_list_differs` 0; explicit slots 2 (holmes2005
  #2, moreira2013 #5); dropped-marker entries 1 (liu2021e #6); prose papers 17; clause blocks 1 (bogaerts2019 P2);
  present-address blocks 2; unreadable authors 0; 7 unmapped org strings (19 rows).
- Per paper (slots / rows): colace2007 5 / 11; zhou2023d 10 / 11; youngblood2015 4 / 4; saynatjoki2011 9 / 11;
  liu2021e 6 / 6; aalto2019 9 / 9; chen2016f 4 / 4; dai2006a 2 / 2; nomura2010 5 / 8; clementi2023 8 / 8; runge2012
  8 / 8; barrios2004 5 / 5; gardes2022 14 / 14; holmes2005 2 / 2; halir2010a 3 / 5; john2012 7 / 7; hu2025c 27 / 31;
  huffman2018 6 / 7; kang2014 8 / 8; moreira2013 8 / 8; doerr2011b 2 / 2; zaoui2013 4 / 4; bogaerts2019 3 / 6;
  tu2012 8 / 9; soganc2009 9 / 9; feng2010 7 / 7; doerr2011c 4 / 4.
- Privacy findings: 0. Notes: 26 correct; 1 unsupported claim (F1).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (187) | 187 | 0 | 0 | 0 |
| markers (187 readable authors) | 187 | 0 | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (211 rows) | 211 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 211 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (27) | 26 | 0 | 1 (F1) | 0 |

## Answers to the coordinator's questions

1. holmes2005 #2 explicit slot 2: the statement subject and author line print "D. C. Hutchings"; the list slot 2 is
   "D.C. Hutchin" (family name cut by one syllable, same initials D. C.; two-author paper, slot 1 Barry M. Holmes
   matched automatically). Without `slot:` the checker finds 0 candidates (HO1: 2 errors). D287 plain-misspelling form
   with committed precedents for family-name differences (Tieyin / Tieying, Spuessens / Spuesens, Kaertner, Xhao).
   `slot: 0` + `author_list_differs` also passes (HO2: 0 errors, the D302 check covers only compatible names) but
   would leave the truncated list name as an unmatched slot and the printed author as an extra author; the explicit
   slot is the better form. Correct. The slot name "D.C. Hutchin" is a truncated list form: D412 correction list.
2. moreira2013 #5 explicit slot 5: printed "Jonathon S. Barton", list "Jon S. Barton": D287 nickname / alternate name
   with agreeing initials (lit_h111 Alex / Alexander Fang precedent). MO1 (no slot) 2 errors; MO2 (`slot: 0`) passes
   but is the weaker form. Correct. The same person is printed "Jonathon S. Barton" in john2012 (header slots), so the
   two papers resolve to one printed form.
3. 11 header-slot papers (colace2007, zhou2023d, saynatjoki2011, nomura2010, runge2012, barrios2004, gardes2022,
   john2012, tu2012, soganc2009, feng2010): `show` prints "[no author list: slots_from_header (D352)]" for each, and
   these are exactly the papers.csv rows with `n_authors_meta` 0. Authors listed in printed order in all 11 (gardes2022
   read across the MDPI line breaks: 14 names; tu2012 "Jessie Quah Yiying" as printed across a line break; runge2012
   "Mads Lonstrup Nielsen" with its printed o-slash). Correct.
4. zaoui2013 country empty: "Germany" is split "Ger-" / "many" across a line in both layers. ZA1 (country "DE") fails 2
   errors (md and pdf). Empty country is the only verifiable value; lit_h09, h20 (x2), h59, h104 precedent. Correct;
   checker gap (country not joined across a hyphenated line break) stays on the owner list.
5. Present addresses: saynatjoki2011 block 2 prints the cue "Currently at" before Beneq Oy (Vantaa, FI), carried by
   T. Alasaarela with block 1; zhou2023d block 2 prints "Current Address" (D442) before the Pittsburgh department,
   carried by Nathan Youngblood with block 1. SA1 / ZH1 (role affiliation) fail 2 errors each. Correct; 2
   present-address rows.
6. colace2007 INFN and CNISM: the statement prints "INFN & CNISM" between the department chain and University Roma Tre,
   then the street fragment, Rome, Italy. INFN and CNISM are separate national bodies (two printed organizations in one
   block go to `more_orgs`, contract; lit_h94 INFN section precedent). CO1 (dropping both) also passes 0 errors, so the
   checker does not force the form; recording them is the rule-conformant choice. Correct; 3 orgs x 3 authors = 9 rows.
7. halir2010a P2: "Department of Information Technology (INTEC), Ghent University – Interuniversity Microelectronics
   Center (IMEC)" with the postal code glued to "Gent". Two-org form with IMEC in `more_orgs` matches lit_h01 / h05 /
   h43 / h110; the whole-string D426 form (HA1) also passes; both map to org_ghent_university + org_imec. Locality
   "Gent" as printed (lit_h110 roelkens2010a precedent). HA2 (locality "Ghent") also passes 0 errors only because
   "Ghent" occurs inside the org name in the same block (checker gap O2). Correct as written.
   bogaerts2019 P1 "Ghent University—IMEC" kept whole as printed (lit_h10 / h26 / h111 form; BO1 two-org form also
   passes); same org ids. Consistent with the batch rule set.
8. huffman2018 P2: "Instituto de Telecomunicacoes, University of Aveiro, Aveiro, Portugal" (cedilla and tilde detached
   in the text layer, written with the intended letters, D282). Two orgs (IT is its own institution with a pole at
   Aveiro); HF1 (IT as unit of the university) passes 0 errors but would erase the IT org (it maps by name to
   org_instituto_de_telecomunicacoes). Correct.
9. gardes2022 block 2: "Instituto de Microelectronica de Barcelona, IMB-CNM (CSIC), Campus UAB, ..., Barcelona,
   Spain": acronym and parent printed after a comma, then a campus site; not copied, as lit_h14 / h65 / h100 / h106
   (h85 / h89 copy it only where printed in parentheses directly after the name). GA1 (CSIC in `more_orgs`) passes but
   breaks the parent rule. Correct; maps by alias to org_institut_de_microelectronica_de_barcelona.
10. A*STAR parents: saynatjoki2011 block 3 and tu2012 block 1 (Institute of Microelectronics, ror org_astar_ime) and
    hu2025c block 11 (IMRE, alias to the A*STAR IMRE org) print the agency after the institute; not copied (contract
    parent rule). SA2 (A*STAR in `more_orgs`) passes; not required. Correct.
11. liu2021e #6 Hong X. Tang: printed markers "1, 2"; footnote 2 is the corresponding-author contact line (masked in
    `show`). LI1 (no `dropped_markers`) fails 2 errors (D286d). Reason "contact footnote" per the lit contract. Correct.

## Per-paper findings

- colace2007 (5; prose, header slots): P1 University Roma Tre + more_orgs INFN, CNISM, unit NooEL lab + Department of
  Electronic Engineering, Rome, IT (Colace, Ferrara, Assanto); P2 AdvanceSis Ltd., Coventry, GB (Fulgoni, Nash;
  business-centre name not copied). Membership designation noted. ok.
- zhou2023d (10; printed, header slots): blocks 1-5 Oxford Materials GB / Pittsburgh ECE US (present address) / Exeter
  Engineering GB / Muenster Institute of Physics DE / Heidelberg University + Kirchhoff-Institute for Physics DE; all
  marker runs match the PDF (Youngblood 1,2; Pernice 4,5); dagger equal contribution, asterisk corresponding author.
  ok.
- youngblood2015 (4; single printed marker 1, D285): University of Minnesota ECE, Minneapolis, US. ok.
- saynatjoki2011 (9; printed, header slots): Aalto School of Electrical Engineering Espoo FI; Beneq Oy Vantaa FI
  (present address); Institute of Microelectronics Singapore SG; VTT Oulu FI (alias to VTT); University of Eastern
  Finland Physics and Mathematics Joensuu FI; marker runs match (Alasaarela 1,2; Honkanen 1,5). ok.
- liu2021e (6; printed): Yale Electrical Engineering New Haven US; Tang marker 2 dropped (contact footnote). ok.
- aalto2019 (9; prose "The authors"): VTT Technical Research Centre of Finland, Espoo (hyphenated, joined) FI. ok.
- chen2016f (4; prose): Zhejiang University, unit State Key Laboratory for Modern Optical Instrumentation + Centre for
  Optical and Electromagnetic Research, Hangzhou CN. List slot 4 "Daoxin Dai A" (known D412 artefact). ok.
- dai2006a (2; prose): Zhejiang University, unit Centre ... + State Key Laboratory of Modern Optical Instrumentation,
  Hangzhou CN; campus name Zijingang before the city not recorded (noted). List slot 1 "Daoxin Dai A" (D412). ok.
- nomura2010 (5; printed, header slots): two University of Tokyo blocks (Institute for Nano Quantum Information
  Electronics; Institute of Industrial Science), Tokyo JP; ward named in the note (D366). Marker runs match. Note
  claims the asterisk marks the corresponding author, but no footnote exists (F1).
- clementi2023 (8; printed): EPFL PHOSL / EPFL LPQM Lausanne CH (ror org_epfl), Almae Technologies Marcoussis FR.
  List forms Nitiss (s-caron), Tobias Jan Kippenberg matched automatically. ok.
- runge2012 (8; printed, header slots): Fraunhofer Heinrich-Hertz-Institute Berlin DE; u2t Photonics AG Berlin DE. ok.
- barrios2004 (5; prose, header slots): Cornell (hyphenated, joined) School of ECE, Ithaca US. ok.
- gardes2022 (14; printed MDPI, header slots): Southampton ORC GB ("UK"); IMB Barcelona ES; Pavia Electrical Computer
  and Biomedical Engineering IT; Faneca 2, Lacava 3, rest 1; Dominguez Bucio printed "1," (ORCID mark). ok.
- holmes2005 (2; prose): University of Glasgow, Department of Electronics and Electrical Engineering (hyphenated,
  joined), Glasgow GB; #2 explicit slot (question 1). ok.
- halir2010a (3; prose): P1 Universidad de Malaga, unit Departamento de Ingenieria de Comunicaciones + ETSI
  Telecomunicacion, Malaga ES (accents as printed); P2 question 7. ok.
- john2012 (7; prose, header slots): University of California + campus Santa Barbara, ECE, Santa Barbara US (D301). ok.
- hu2025c (27; printed): 11 blocks checked field by field (Harvard SEAS; Peking University SKL + Frontiers Science
  Center + School of Physics; Harvard Quantum Science and Engineering; Virginia "Electrical and Computing Engineering"
  as printed; MIT EECS; HyperLight Cambridge; Twente group chain Enschede NL; Freedom Photonics Goleta; MIT Mechanical
  Engineering; NUS Materials Singapore; IMRE Singapore); all 27 marker runs match the PDF (Di Zhu 10,11; Franken 1,7).
  List forms (Cornelis A. A. Franken, Ki Youl Yang, Lončar, Magalhaes, Assumpcao, Beling) matched automatically. ok.
- huffman2018 (6; prose): P1 UCSB ECE (campus); P2 question 8; P3 Keysight Technologies, Santa Rosa US. ok.
- kang2014 (8; prose): P1 Tokyo Tech EEE dept (6 authors); P2 "Department ... and the Quantum Nanoelectronics Research
  Center" as one unit chain (Amemiya, Arai); KA1 (department only) fails 2 errors: the chain is required. ok.
- moreira2013 (8; prose "The authors"): UCSB ECE (campus); #5 explicit slot (question 2). ok.
- doerr2011b (2; prose): P1 Alcatel-Lucent + unit Bell Laboratories, Holmdel US; P2 OFS Laboratories, Somerset US. ok.
- zaoui2013 (4; prose): University of Stuttgart, Institute of Electrical and Optical Communications Engineering
  (hyphenated, joined), Stuttgart, country "" (question 4). ok.
- bogaerts2019 (3; prose with also-with clause): P1 Ghent University—IMEC, Photonics Research Group + Department of
  Information Technology, Ghent BE; P2 clause Ghent University, Center for Nano and Biophotonics (NB-Photonics), Ghent
  BE; every author carries both. ok.
- tu2012 (8; printed, header slots): IME Singapore SG; Jilin University SKL on Integrated opto-electronics + College
  of Electronic Science and Engineering, Changchun CN (Song 1,2). ok.
- soganc2009 (9; prose, header slots): P1 University of Tokyo (no article, as printed) RCAST Tokyo JP; P2 Eindhoven
  University of Technology, unit COBRA Research Institute, Eindhoven NL ("The Netherlands"). ok.
- feng2010 (7; prose, header slots): Kotura Inc., Monterey Park US. ok.
- doerr2011c (4; prose): P1 Alcatel-Lucent + Bell Laboratories, Holmdel US (company hyphenated, joined); P2 same org,
  Murray Hill US (Y.-K. Chen; list "Y. Chen" matched automatically). ok.

## Fixes

F1 nomura2010 note (no row change; probe F1: 0 errors, 2 warnings, derived files byte-identical). The asterisk after
author 1 has no footnote in the paper; the note must not name its meaning. In `headers.yaml`, replace

    preprint layout; asterisk marks the corresponding author; both blocks print

with

    preprint layout; asterisk printed after author 1 with no footnote on the page or elsewhere in the paper (symbol, not recorded); both blocks print

## Observations (no YAML change)

- O1 zaoui2013: the country check does not join a word hyphenated across a line break (ZA1); the row loses DE. Owner
  list (same gap as lit_h09 / h20 / h59 / h104).
- O2 The locality check accepts any place string found anywhere in the block: halir2010a "Ghent" passes (HA2) although
  the printed city is "Gent", because "Ghent" is part of the org name. Owner list.
- O3 Org-form alternatives the checker cannot decide (CO1 INFN / CNISM dropped, HA1 / BO1 Ghent-IMEC forms, HF1 IT as
  unit, GA1 / SA2 parents in `more_orgs`) all pass 0 errors; the batch follows the contract and majority precedents.
- O4 saynatjoki2011 note names the type word "P.O. box" (no number), as 8 committed notes; no box text recorded.

## Lists for the coordinator

- D412 author-list correction list: holmes2005 #2 "D.C. Hutchin" (truncated family name; printed D. C. Hutchings);
  moreira2013 #3 "Wenzao Li" carries a trailing invisible U+FEFF in the list name; chen2016f #4 and dai2006a #1
  "Daoxin Dai A" (known artefact).
- Org round (7 unmapped strings, 19 rows): University Roma Tre (Rome, IT; registry has org_roma_tre_university:
  alias), OFS Laboratories (Somerset, US; org_ofs_labs: alias), u2t Photonics AG (Berlin, DE; org_u2t: alias), INFN
  (IT, new), CNISM (IT, new), Almae Technologies (Marcoussis, FR, new), AdvanceSis Ltd. (Coventry, GB, new).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 2 warnings; derived files byte-identical | batch as written |
| ZA1 | zaoui2013 country DE | 2 errors | hyphenated country not verifiable; empty is required |
| HO1 / HO2 | holmes2005 #2 without slot / slot 0 + author_list_differs | 2 / 0 errors | slot needed; explicit slot 2 is the better form |
| MO1 / MO2 | moreira2013 #5 without slot / slot 0 + author_list_differs | 2 / 0 errors | slot needed; D287 nickname slot kept |
| LI1 | liu2021e Tang without dropped marker 2 | 2 errors | dropped_markers required |
| SA1 / ZH1 | saynatjoki2011 / zhou2023d block 2 as affiliation | 2 / 2 errors | present-address cue verified |
| KA1 | kang2014 P2 unit department only | 2 errors | and-the unit chain required |
| CO1 | colace2007 without INFN / CNISM | 0 errors | review-only; more_orgs is the contract form |
| HA1 / BO1 | halir2010a whole dash string / bogaerts2019 two-org form | 0 / 0 errors | both D426 forms pass; same org ids |
| HA2 | halir2010a locality Ghent | 0 errors | checker gap O2; printed Gent kept |
| HF1 | huffman2018 IT as unit of University of Aveiro | 0 errors | review-only; two orgs kept |
| GA1 / SA2 | CSIC / A*STAR in more_orgs | 0 / 0 errors | parent rule: not copied |
| F1 | nomura2010 note edit | 0 errors, 2 warnings; derived files byte-identical | fix safe |

## Verdict

GO after F1 (note only; rows, slots and derived files unchanged). Calls confirmed: holmes2005 slot 2 and moreira2013
slot 5 (D287); 11 header-slot papers; zaoui2013 country empty; saynatjoki2011 and zhou2023d present addresses;
colace2007 INFN / CNISM in `more_orgs`; halir2010a Ghent University + IMEC in `more_orgs` with locality Gent;
huffman2018 IT + University of Aveiro; gardes2022 IMB-CNM (CSIC) not copied; A*STAR parents not copied; liu2021e
marker 2 dropped as contact footnote; all fields and notes free of street, building, postal, box and contact text.
