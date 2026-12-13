---
title: Fresh-context audit of the lit author-affiliation batch lit_h122 (25 papers)
date: 2026-12-12
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps and probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h122/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011 D285, D287, D301, D352, D354, D361, D366, D368, D426 (G6), D442, D466, D565, D659, D779, D882, D1074; format from the lit_h119 / lit_h118 audits
verdict: GO after F1 (holzgrafe2023 authors 1 and 2 readable with the unrecordable block markers under dropped_markers: +2 rows, paper ok) and F2 (zhao2020a note wording); N1 optional (kim2021c / ren2019 symbol wording); 170 slots audited, 166 recorded, 4 no_header (2 correct, 2 to record by F1); 186 rows; 0 wrong rows; 0 privacy findings
---

# Lit header batch audit: lit_h122 (2026-12-12)

## Scope

Batch lit_h122: 25 papers (23 ok, 2 partial: holzgrafe2023, zhao2020a; 12 `slots_from_header`: englund2005,
leviton2006, xiao2008b, mashanovich2005, doerr2010a, luo2012, baudot2014, grillanda2014, shi2012a, poon2004a,
sheng2007, dumon2005). 170 slots in compare.csv, 170 YAML author entries (no slot 0), 60 blocks, 186 rows in
header_rows.csv. Restricted corpus: this record names only authors, orgs, units, cities and countries; no contact,
street, building, mail-stop, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h122 --corpus lit --codes <id>`
  with and without `--pdf` (50 dumps, scratchpad `h122_audit/show/`). Contact lines of holzgrafe2023 (5, 6),
  daveau2017 (6, 7), kim2021c, ren2019, shi2012a, wang2012d, leviton2006, nah2015, xiong2017 checked by their
  leading symbol only; grillanda2014 dagger footnote found at the end of text.md (equal contribution).
- Per slot: printed name vs the author line and the `show` author list (or the header order for the 12 header-slot
  papers); markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role; locator;
  note.
- Checker logic read where a call depends on it: `CUES` / `D442_CUES` (bare "Currently" is not a cue),
  `_window_checks`, `check_provenance` (a paper passes when the PDF layer has no error).
- Committed batches and DevLog-011 grepped for each form question: unrecordable additional / present-address blocks
  with the author's other blocks kept (D565 li2018, D659 zamek2011, D779 shtyrkova2019 / li2018b, D882 dory2019 F1;
  lit_h46 yu2025a reason "current address (cue not supported by the checker)"; two "block 1 not recordable" reasons);
  D426 G6 street / building span inside a block (early cabezon2012 org + more_orgs form vs the later unreadable form:
  du2024, weng2021, yang2018b, levy2011, miller2015, foster2011, rabiei2013, lit_h116 liu2015); Ginzton Laboratory
  blocks elsewhere (always Stanford University + unit); Joint Research Center of Photonics (lit_h56 shi2009 printed
  "of the Royal Institute of Technology (Sweden)" form as a Zhejiang unit; D466 joint unit as own org); Hong Kong
  localities (53 Hong Kong, 22 Kowloon, 3 Shatin blocks; D659 org-round item, D1074 "open Kowloon vs Hong Kong ruling").
- Address / contact scan of headers.yaml and every derived file (3+-digit tokens, contact sign, URL, domain, the
  printed street / road / avenue / drive / suite / square / mail-stop / building words and the printed street names of
  all 25 headers, including the zhao2020a street). Hits: years and decision ids; the type words "street address",
  "postal code", "mail-stop code" in notes. No street, building, mail-stop code, postal code, P.O. box or e-mail text
  anywhere, notes included; "Ginzton Laboratory" (zhao2020a P1) appears in no derived file (authors unreadable).
- Probes on scratch copies (`h122_audit/tools/probe.py`, string replacements on a copy, scratch `LIT_BASE`, `RunLog`
  to `h122_audit/logs/`). BASE: 0 errors, 1 warning (bolk2017 explicit slot); header_rows.csv, compare.csv,
  unmapped_orgs.csv and check_stamp.txt byte-identical to the batch; check_stamp matches headers.yaml (sha256
  2480853c...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41. md5 of every batch file identical
  before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h122 | 25 / 25 | 170 | 166 recorded + 2 correct no_header | 2 no_header (zhao2020a #1, #2: D426 G6) | 2 (holzgrafe2023 #1, #2, F1) | 3 notes (F2, N1 x2) | 0 |

- Papers ok 23, partial 2 (holzgrafe2023, zhao2020a), unreadable 0. After F1: ok 24, partial 1 (zhao2020a).
- Rows: primary 166, additional 19, present address 1; basis printed 105, prose 28, single 35, grouped 15,
  per_author 3; grade A 186; locator `p.1 header` 158, `p.1 footnote` 28; org match name 150, name:no_article 1,
  alias 16, unmapped 19 (7 strings).
- compare.csv: 166 `recorded`, 4 `no_header`, `order_differs` false on all.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (170) | 170 | 0 | 0 | 0 |
| markers (incl. dropped, unreadable flags) | 168 | 2 (holzgrafe2023 #1, #2 unreadable flag not required, F1) | 0 | 0 |
| header position / order | 25 papers | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (60 blocks) | 60 | 0 | 0 | 0 |
| roles (186 rows) | 186 | 0 | 0 | 0 |
| locators (60 blocks) | 60 | 0 | 0 | 0 |
| notes (25) | 21 | 0 | 4 (holzgrafe2023 with F1, zhao2020a F2, kim2021c / ren2019 N1) | 0 |

## Findings per paper

- fontaine2017 (5): markers 1 x4, 2; Nokia Bell Labs, Holmdel, US; The University of Queensland with its school,
  Brisbane, AU. List forms "Roland R. Ryf", "David T. Neilson", "Joel A. Carpenter" auto-matched. ok.
- englund2005 (3; header slots): one block printed under each author (per_author G1-G3), three Stanford University
  departments, Stanford, no country printed (state only). The "all authors contributed equally" line carries no
  marker. ok.
- leviton2006 (2; header slots): single block NASA Goddard Space Flight Center, Greenbelt, no country; asterisk on
  Leviton points to the contact line. ok.
- xiao2008b (4; header slots): statement 1 "S. Xiao was with" the school and the Birck Nanotechnology Center, Purdue
  University (one unit chain), West Lafayette, US; "He is now with" NIST, Boulder, US: present address (probe XI1 as
  affiliation: 2 errors); statement 3 Khan, Shen, Qi with the Birck Nanotechnology Center, Purdue University. ok.
- kim2021c (6): Columbia University, two departments, New York, US; Lipson and Gaeta 1, 2. The asterisk on Gaeta
  points to a bare contact line (no "corresponding author" wording printed; N1). ok.
- holzgrafe2023 (7; partial): markers in both layers 1-2-dagger, 1-3-dagger, 1, 1, 1, 4-5, 1-6; 5 and 6 are the two
  contact lines (dropped, confirmed); dagger equal contribution (ignored symbol). Block 2 prints "Currently" directly
  before HyperLight Corporation: not a checker cue; probes HZ1 (present address) and HZ2 (affiliation) fail on the
  block start (2 errors each). Block 3 prints "Draper Scholar" between the marker and The Charles Stark Draper
  Laboratory, Inc.: probe HZ3 fails on the block start. So neither block is recordable: the extractor's call holds.
  But the authors need not be unreadable: the committed handling for a block that cannot be recorded next to a
  recordable block of the same author is the marker under `dropped_markers` with the author kept readable and the
  paper `ok` (D565, D659, D779, D882 dory2019 F1; lit_h46 yu2025a "current address (cue not supported by the
  checker)"; two "block 1 not recordable" reasons in committed batches). Probe HZ6 / FIX: 0 errors, both authors gain
  the Harvard University row (F1). Without the dropped markers the marker check fails (HZ4, HZ5: 2 errors each).
  Block 4 Draper Laboratory, Cambridge, US (Shankar) recorded. ok after F1.
- mashanovich2005 (8; header slots): three author groups each above its block (grouped G1-G3): University of Surrey,
  Guildford, GB; Politecnico di Bari, Bari, IT (street before the city not copied); University of Southampton,
  Southampton, GB; the asterisk after Ensell points to a fourth block Innos Ltd, Southampton, GB (printed, marker
  "*"; probe MA1 without it: 1 error, block used by no author). Author 1 printed Masanovic. ok.
- doerr2010a (2; header slots): single block "Bell Labs, Alcatel-Lucent", Holmdel, US; parent not copied (parent
  rule; probe DO1 with Alcatel-Lucent in more_orgs also passes, so the omission is a call, consistent with D416 /
  keyvaninia2012). ok.
- luo2012 (9; header slots): single block "Oracle Labs, Oracle", San Diego, no country; parent not copied. ok.
- zhao2020a (2; partial): one footnote statement "Z. Zhao and S. Fan are with the Ginzton Laboratory, <street>,
  Stanford University, Stanford, CA ..., USA". The street span sits between the laboratory and the university:
  Stanford University + unit Ginzton Laboratory fails the contiguity check (Z4: 2 errors; Z2 4 errors), the org alone
  fails the statement anchor (Z3: 5 errors). The recorded P1 (Ginzton Laboratory + more_orgs Stanford University) with
  readable authors passes (Z5: 0 errors, 4 rows: an unmapped "Ginzton Laboratory" org row plus a Stanford row per
  author), the early lit_h17 cabezon2012 form; the extractor follows the later committed G6 handling (authors
  unreadable, no rows: lit_h116 liu2015 and the D426 G6 list), which keeps Ginzton out of the org round. Accepted.
  The note's second reason does not hold: text.md runs the statement into a body sentence, but the PDF layer
  separates it and the subject verifies there (Z1: the only error is the `partial` status itself). F2 rewrites
  the note. No street text in the note or in any derived file. Fan's "Fellow, OSA, Fellow, IEEE" ignored. ok after
  F2.
- nah2015 (6): single block IBM T. J. Watson Research Center, Yorktown Heights, no country (alias org_ibm_watson);
  "Y. Martin", "Sebastian U Engelmann" auto-matched. ok.
- xiong2017 (3): single block McGill University, Department of Electrical and Computer Engineering, Montreal, CA. ok.
- baudot2014 (19; header slots): blocks run-on in two lines: STMicroelectronics, Crolles, FR; SunEdison, St Peters,
  US; Luxtera, Inc., Carlsbad, US; markers verified on the PDF layer (19 authors). ok.
- melati2020 (8): "Authors are with National Research Council Canada, Ottawa", CA; P1 for all. ok.
- daveau2017 (13): markers 1, 2-3, 1, 2-3, 4, 4, 5, 5, 5, 1, 1, 2-6, 1-7; 6 and 7 contact lines (dropped);
  Copenhagen / NIST Gaithersburg / Maryland NanoCenter, University of Maryland with campus College Park (D301) / KIST
  Seoul, KR (printed South Korea) / NIST Boulder. ok.
- ren2019 (10): markers in both layers; Harvard; UESTC school, Chengdu, CN; HyperLight Corporation, Cambridge, US
  (street not copied); City University of Hong Kong with the department and state key lab as one unit, "Kowloon,
  Hong Kong, China": locality Kowloon, country HK. Kowloon follows the majority of committed CityU blocks (22 Kowloon
  vs D366 district rule; open Kowloon vs Hong Kong ruling, D659 org-round item; probe RE1 Hong Kong also passes;
  RE2 CN also passes, known checker gap); HK is the contract code for "Hong Kong, China". Collins Aerospace with unit
  Advanced Technology, Cedar Rapids, US. Asterisk and dagger point to two bare contact lines (N1). ok.
- wang2012d (8): four blocks as printed (UBC ECE, Delaware ECE Newark, Mentor Graphics Corp. Fremont, UBC Physics
  and Astronomy); asterisk on Wang to the contact line. ok.
- papadimitriou2003 (3): "The authors are with the Department of Informatics, Aristotle University, Thessaloniki,
  Greece": P1, unit with its leading article, GR. ok.
- grillanda2014 (10; header slots): Politecnico di Milano DEIB, Milano, IT; The University of Strathclyde Institute
  of Photonics, Glasgow, GB; University of Glasgow School of Engineering, Glasgow, GB; asterisk corresponding, dagger
  equal contribution (footnote at the end of text.md). ok.
- bolk2017 (11): markers printed "(n)" on names and blocks, recorded without parentheses; TU/e, SMART Photonics,
  InPACT SA (Saint Marcel, FR), ASML (Veldhoven). Bitincka explicit slot 7 (list "E Elton Bitincka", doubled
  initial; probe BO1 without slot: 2 errors; D287 name-part variant). ok.
- shi2012a (7; header slots): single block UBC ECE, Vancouver, CA. ok.
- poon2004a (6; header slots): single block California Institute of Technology with the two departments as one unit
  chain, Pasadena, no country; the mail-stop code is not copied anywhere (note names only its type). ok.
- eaton2005 (7): two author groups (grouped G1, G2): University of Toronto, Edward S. Rogers Department of ECE,
  Toronto, CA; IMRA America, Incorporated, Applications Research Laboratory, Fremont, US. ok.
- sheng2007 (3; header slots): "The authors are with the Centre for Optical and Electromagnetic Research, State Key
  Laboratory of Modern Optical Instrumentation, Zhejiang University, Hangzhou, China, and also with the Joint Research
  Center of Photonics, Royal Institute of Technology and Zhejiang University, Hangzhou, China". P1 Zhejiang University
  with the centre and SKL as one unit chain (lit_h56 shi2009 form); P2 `clause: true`, the joint center as its own org
  with both partners in `more_orgs` (D466 joint-unit form; the comma-printed partners differ from shi2009's "of the
  Royal Institute of Technology (Sweden)" unit form), Hangzhou, CN; every author carries P1 and P2 (probe SG2: 2
  errors). Royal Institute of Technology maps by alias to KTH. ok.
- dumon2005 (8; header slots): symbol markers on authors and blocks; "Ghent University - IMEC" kept dash-joined
  (D416 (5) / D426), unit Photonics Research Group, Dept. of Information Technology, no city, BE; IMEC with unit
  Silicon Process Technology Division, Leuven, BE. ok.

## Fixes

- F1 holzgrafe2023 authors 1 and 2: readable with the unrecordable block markers under `dropped_markers` (D565 /
  D659 / D779 / D882 handling). In headers.yaml replace

      - source_id: lit:holzgrafe2023
        status: partial

  with

      - source_id: lit:holzgrafe2023
        status: ok

  replace

      - {name: "JEFFREY HOLZGRAFE", markers: ["1"], unreadable: true}

  with

      - {name: "JEFFREY HOLZGRAFE", markers: ["1"], dropped_markers: [{marker: "2", reason: "current address (cue not supported by the checker)"}]}

  replace

      - {name: "ERIC PUMA", markers: ["1"], unreadable: true}

  with

      - {name: "ERIC PUMA", markers: ["1"], dropped_markers: [{marker: "3", reason: "block 3 not recordable (designation printed between marker and org)"}]}

  and in the holzgrafe2023 note replace

      blocks 2 and 3 not recorded, authors 1 (blocks 1, 2) and 2 (blocks 1, 3) unreadable, no rows (keep marker 1); values

  with

      blocks 2 and 3 not recorded, their markers under dropped_markers (author 1 marker 2, author 2 marker 3; D565 / D779 / D882 handling, lit_h46 yu2025a), both authors keep block 1; values

  Probe FIX: 0 errors, 1 warning; holzgrafe2023 #1 and #2 `no_header` -> `recorded` (Harvard University, John A.
  Paulson School of Engineering and Applied Sciences, Cambridge, US, printed, p.1 header); rows 186 -> 188; papers
  ok 23 -> 24, partial 2 -> 1; holzgrafe2023 goes on the re-record list (block 2 HyperLight present address, block 3
  Draper Laboratory).
- F2 zhao2020a note: the mid-sentence placement is a text.md artefact only. Replace

      and in the text layer it is inserted mid-sentence without a sentence boundary before the subject: both authors unreadable, no rows

  with

      so both authors are unreadable, no rows (G6 handling as lit_h116 liu2015; the text.md layer also runs the statement into a body sentence, but the PDF layer separates it and verifies the subject)

  (note only; no row change; included in probe FIX).
- N1 (optional) kim2021c and ren2019 notes: the symbols point to bare contact lines, no "corresponding author"
  wording is printed. In kim2021c replace `asterisk marks the corresponding author` with `asterisk points to the
  contact line`; in ren2019 replace `asterisk and dagger mark the corresponding authors` with `asterisk and dagger
  point to contact lines`. (Note only; not probed, no field the checker reads.)

## Observations (no YAML change)

- O1 Re-record list (checker gaps): holzgrafe2023 block 2 (bare "Currently" cue; HyperLight Corporation, Cambridge,
  US, present address, author 1) and block 3 ("Draper Scholar" designation before the org; The Charles Stark Draper
  Laboratory, Inc., Cambridge, US, author 2); zhao2020a #1 #2 (D426 G6 street span between Ginzton Laboratory and
  Stanford University; re-record as Stanford University + unit Ginzton Laboratory, Stanford, US).
- O2 G6 handling is split in the committed batches (lit_h17 cabezon2012 org + more_orgs rows vs the later unreadable
  form); a one-line contract rule would settle which form new batches use.
- O3 ren2019 Kowloon: same open ruling as the 22 committed Kowloon CityU blocks (D659 org round); the checker also
  accepts CN where "Hong Kong, China" is printed (RE2).
- O4 sheng2007 records the Joint Research Center of Photonics as an org (unmapped) while lit_h56 shi2009 records the
  same center as a Zhejiang unit; the printed forms differ, both follow their print; org round item.
- O5 Org round strings (7): Aristotle University (unit with leading article), Collins Aerospace (unit Advanced
  Technology), "IMRA America, Incorporated", Innos Ltd, Joint Research Center of Photonics, NASA Goddard Space Flight
  Center (country empty), SunEdison.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 1 warning; derived files byte-identical | batch as written |
| FIX | F1 + F2 | 0 errors, 1 warning | holzgrafe2023 #1 #2 gain a row each (186 -> 188) |
| HZ1 / HZ2 | holzgrafe2023 block 2 as present address / affiliation | 2 errors each | block 2 not recordable |
| HZ3 | holzgrafe2023 block 3 recorded | 2 errors | block 3 not recordable |
| HZ4 / HZ5 | Puma / Holzgrafe readable, no dropped marker | 2 errors each | dropped_markers entry required |
| HZ6 | both readable with dropped markers, paper ok | 0 errors | F1 form |
| Z1 | zhao2020a authors readable, status partial | 1 error (status only) | subject verifies on the PDF layer |
| Z2 / Z4 | zhao2020a Stanford University + unit Ginzton Laboratory | 4 / 2 errors | street span breaks the segment |
| Z3 | zhao2020a Stanford University alone | 5 errors | statement anchor fails |
| Z5 | zhao2020a readable, status ok, recorded block | 0 errors | cabezon2012 form passes; G6 unreadable form kept |
| XI1 | xiao2008b P2 as affiliation | 2 errors | present-address cue verified |
| SG1 | sheng2007 P2 without Zhejiang University in more_orgs | 0 errors | partner list a call; both printed, kept |
| SG2 | sheng2007 Sheng without P2 | 2 errors | clause carried by all |
| DA1 | daveau2017 without campus | 0 errors | campus is the D301 call |
| DO1 | doerr2010a with Alcatel-Lucent in more_orgs | 0 errors | parent omission is the rule, not forced |
| MA1 | mashanovich2005 Ensell without "*" | 1 error | Innos block needs its carrier |
| RE1 / RE2 | ren2019 locality Hong Kong / country CN | 0 errors each | open ruling / checker gap (O3) |
| BO1 | bolk2017 Bitincka without slot | 2 errors | explicit slot required |
| DK1 | daveau2017 author 1 unreadable, status ok | 2 errors | status / flag consistency enforced |

## Verdict

GO after F1 and F2 (N1 optional). F1 records holzgrafe2023 authors 1 and 2 at Harvard (their printed block 1),
with the two unrecordable blocks' markers under `dropped_markers` per the committed D565 / D659 / D779 / D882
handling; the extractor's finding that blocks 2 and 3 cannot be recorded holds. F2 corrects the zhao2020a note: the
G6 street span is the only reason for the unreadable authors. Every other call in the brief holds: zhao2020a no
street or building string in the note or any derived file; xiao2008b NIST present address; sheng2007 joint center as
its own org with KTH and Zhejiang in `more_orgs`; Alcatel-Lucent and Oracle parents not copied; contact markers
dropped (holzgrafe2023 5, 6; daveau2017 6, 7); ren2019 Kowloon / HK; bolk2017 author 7 explicit slot. No street,
building, mail-stop code, postal code, P.O. box or e-mail text anywhere, notes included.
