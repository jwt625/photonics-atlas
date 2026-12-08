---
title: Fresh-context audit of the lit author-affiliation batch lit_h106 (25 papers)
date: 2026-12-07
mode: read-only on the batch (wrote only this record and scratchpad show dumps / page renders / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h106/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts; DevLog-011 (D352-D369, D380, D410, D426 G6, D742, D779, D916, D1055); D282, D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h102 / lit_h103 audits
verdict: GO with note-only fixes F1-F2 (optional N1); 163 slots audited, 163 recorded, 0 no_header; 25 / 25 papers ok; 0 wrong slots; 0 wrong fields; 0 missed rows; 2 imprecise notes; 0 privacy findings
---

# Lit header batch audit: lit_h106 (2026-12-07)

## Scope

Batch lit_h106: 25 papers. Numbered blocks for 11 (sinobad2018, miscuglio2019, faneca2021, takesue2008, he2018b,
chiles2018, baehrjones2012b, preston2009, barrios2007, yu2022c, noordegraaf2009); IEEE prose footnote statements
for 8 (wu2006, ellis2009, hill2003, srinivasan2020a, bahadori2017, saeedi2015, daldosso2004a, barwicz2006a); single
unmarked blocks for 6 (nozaki2007, geis2009, sun2009a, hughes2018a, lee2008c, and campbell2007 from a footnote). 163 slots, 10 papers `slots_from_header` (exactly the papers.csv rows
with `n_authors_meta` 0), 187 rows. Restricted corpus: this record names only authors, orgs, units, cities and
countries; no paper text is quoted, and no contact, street, building, room, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h106 --corpus lit --codes <id> --pdf`
  (all 25); output in the session scratchpad `h106_audit/show/` only. Page 1 of lee2008c and noordegraaf2009 rendered
  with pdftoppm (110 / 130 dpi, scratchpad `h106_audit/render/`) and looked at (header region).
- lee2008c country: `text.md` searched only for the country word after the city (the contact token itself not
  copied anywhere): the country word is printed fused to the contact address with no separator, in both text layers
  and on the page.
- Per slot: printed name vs the `show` author list (or the header order for the 10 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subject names; no also-with / now-with / was-with statement on any searched page).
- Committed batches grepped for each form question: `skip_between` (44 entries: building names, postal-box sentinel,
  secretariat / mail / division / location codes); Tyndall National Institute and University College Cork forms
  (D288 department-between-orgs drop; locality empty when the city only appears inside the org name, 2 earlier
  printed blocks); Université de Lyon + INL + Ecole Centrale de Lyon (5 earlier blocks, UMR numbers not copied);
  Instituto de Microelectrónica de Barcelona (5 earlier blocks, Bellaterra); Steve / Stephen Madden (lit_h86
  morrison2017 explicit slot 10, same nickname case); single-author "The author is with" recorded as single + p.1 footnote
  (lit_h46 / lit_h64 / lit_h104 moller2001 and 7 more).
- All 187 rows of `header_rows.csv` read by paper: roles primary 176, additional 11, present address 0; basis
  printed 115, prose 50, single 22; grade A 187; locators `p.1 header` 136, `p.1 footnote` 51; org match name 165,
  ror 6, alias 5, unmapped 11 (5 strings). `compare.csv`: 163 `recorded`.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, tel, street,
  road, avenue, rue, suite, room, hall, building, box, P.O., cedex, campus box, every street / box / building / ward /
  district token printed in this batch's blocks searched by its printed spelling and not repeated here, every
  3+-digit token). Hits: the file comment; type words in notes ("street address", "postal code(s)", "a room code",
  "a campus mail box", "a building address", "a postal box", "a ward", "a campus site name", "Cedex" as dropped
  designation); D-numbers and years. The hill2003 room code appears only in `skip_between` in `headers.yaml` and in no
  derived file. No street, building name or number, postal code, P.O. box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h106_audit/probes/probe.py` + one edit file per variant; scratch `LIT_BASE` holding a
  copy of lit_h106, `RunLog` redirected to `h106_audit/logs/`). BASE: 0 errors, 2 warnings (sinobad2018 slot 5,
  takesue2008 slot 6), derived files byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml`
  (sha256 9a3af40e...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41, before the extractor's
  check (2026-12-07 23:38), unchanged during the audit. md5 of every repo batch file identical before and after.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h106 | 25 / 25 | 163 | 163 | 0 | 0 | 0 slots; 2 notes (lee2008c, noordegraaf2009) | 0 |

- Papers ok 25, partial 0, unreadable 0. `slots_from_header` 10; `author_list_differs` 0; explicit slots 2
  (sinobad2018 #5, takesue2008 #6, both required); dropped-marker entries 4 (sinobad2018 #1 7, #13 6; yu2022c #9 6,
  #10 7; all contact footnote); prose papers 8 (+ campbell2007 footnote as single); 5 unmapped org strings (11 rows).
- Per paper (slots / rows): wu2006 3 / 3; ellis2009 3 / 6; hill2003 4 / 4; sinobad2018 13 / 24; miscuglio2019 4 / 4;
  faneca2021 7 / 8; nozaki2007 3 / 3; takesue2008 7 / 9; he2018b 10 / 11; geis2009 6 / 6; sun2009a 2 / 2;
  srinivasan2020a 10 / 10; bahadori2017 8 / 8; hughes2018a 4 / 4; saeedi2015 4 / 4; daldosso2004a 9 / 9;
  chiles2018 12 / 12; campbell2007 1 / 1; barwicz2006a 6 / 6; baehrjones2012b 15 / 15; lee2008c 6 / 6;
  preston2009 5 / 5; barrios2007 7 / 7; yu2022c 10 / 14; noordegraaf2009 4 / 6.
- Privacy findings: 0. Notes: 23 correct, 2 imprecise (F1, F2), 1 optional precedent addition (N1).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (163) | 163 | 0 | 0 | 0 |
| markers (163) | 163 | 0 | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (187 rows) | 187 | 0 | 0 | 0 |
| roles (primary / additional) | 187 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (25) | 23 | 0 | 2 (F1, F2) | 0 |

## Per-paper findings

- wu2006 (3; prose): three single-author statements in printed order: University of California + campus Berkeley,
  unit the center (with its acronym) and the EECS department joined by "and" as one printed segment, Berkeley, US;
  Stanford University, E. L. Ginzton Laboratory, Stanford, US; University of California + campus San Diego,
  Department of Electrical and Computer Engineering, San Diego, US (D301; campus and city coincide as printed, h103
  liu2002 form). Membership designations not in names. ok.
- ellis2009 (3; prose, slots from header): "The authors are with" Tyndall National Institute and the Department of
  Physics of University College Cork, country Ireland. Recorded org Tyndall National Institute + `more_orgs`
  University College Cork, department dropped (D288: a department printed between a joint institute and a second
  organization is dropped; noted), locality empty (the only "Cork" is inside the org name; city-inside-org is a
  known review-only gap), IE. Probes EL1 (locality Cork) and EL2 (structured more_orgs with the department as unit)
  both pass, review-only; the extractor's form is the D288 rule. ok.
- hill2003 (4; prose, slots from header): "The authors are with" COBRA Research Institute, Department of Electrical
  Engineering, then a room code (building abbreviation plus room number), then Eindhoven University of Technology,
  postal code, Eindhoven, The Netherlands. Recorded unit chain + org with the room code in `skip_between`, NL.
  Ruling on the extractor's call: correct, paper ok. The code sits in the unit-org gap (not inside the unit chain) and
  is the D742 / D916 class (lit_h65 koos2007 secretariat code, lit_h86 besse1994 building abbreviation + floor + room,
  lit_h84 yariv2007 / lit_h94 kimble2008 mail codes, lit_h75 division number): verified, never stored in derived
  files (0 hits in `header_rows.csv`, `compare.csv`, `unmapped_orgs.csv`). It is not the D426 G6 / D779 levy2011
  case, which is a street-style building number with a building name and stays withheld. Without the field the
  unit-org pair fails (HI1, 2 errors). The closest precedent (besse1994) is not cited in the note: optional N1.
  Names as printed (Martin T. Hill, X. J. M. Leijtens, G. D. Khoe, M. K. Smit). ok.
- sinobad2018 (13; printed): block 1 Université de Lyon + `more_orgs` Institut des Nanotechnologies de Lyon, Ecole
  Centrale de Lyon (the parenthetical acronym with the UMR number not copied, as the 5 committed blocks), Ecully, FR;
  2 RMIT University, CUDOS and School of Engineering, Melbourne, AU; 3 Australian National University, CUDOS, Laser
  Physics Centre, Canberra, AU; 4 Swinburne University of Technology, Centre for Microphotonics, Hawthorn, AU; 5
  CEA-Leti, Grenoble, FR (campus site name, street, postal code and Cedex not recorded). Markers 6 and 7 are the two
  contact lines (line starts seen in `show`); Sinobad 1,2,7 and Grillet 1,6 in both layers; SB1 (Grillet without 6)
  2 errors. Stephen / list Steve Madden: nickname with agreeing initials, distinctive family name (D287; lit_h86
  morrison2017 same pair); explicit slot 5 required (SI1, 2 errors). ok.
- miscuglio2019 (4; printed): George Washington University, Washington, US (street, state, postal code not
  recorded); University of California + campus San Diego, locality Lo Jolla as printed, US (printed "US"). The
  misprint must stay: La Jolla is not printed (MI1, 2 errors). Dagger (equal contribution) and asterisk (contact) are
  symbols, no entries needed. ok.
- faneca2021 (7; printed): University of Southampton, unit Optoelectonics Research Center (misprint as printed; the
  correct spelling fails, FA1 2 errors), Southampton, GB; Instituto de Microelectrónica de Barcelona (acronym with the
  CSIC parent and the campus site not copied; committed form), Bellaterra, ES, with Barcelona as second place in the
  note (D288). Faneca 1,2. ok.
- nozaki2007 (3; single, slots from header): Yokohama National University, Department of Electrical and Computer
  Engineering (printed after the org: one segment), Yokohama, JP; street, ward and postal code not recorded. ok.
- takesue2008 (7; printed): NTT Corporation with NTT Basic Research Laboratories / NTT Microsystem Integration
  Laboratories, Atsugi, JP; Japan Science and Technology Agency, CREST, Kawaguchi, JP (prefecture in the note). Author
  6 is listed in Japanese script only (都倉 康弘 = Tokura Yasuhiro): transliteration (D287), explicit slot 6 required
  (TA1, 2 errors). Takesue and Tokura 1,3 in both layers. ok.
- he2018b (10; printed): University of Rochester, Department of Electrical and Computer Engineering, Rochester,
  country empty (block prints state and postal code only); Caltech, T.J. Watson Laboratory of Applied Physics,
  Pasadena, US; University of Rochester, Institute of Optics, Rochester, country empty. Empty countries confirmed
  (HE1 with US: 2 errors). Lin 1,3; asterisk = equal contribution, dagger = contact (symbols). Kerry Vahala / Kerry
  J. Vahala auto-matched. ok.
- geis2009 (6; single): Massachusetts Institute of Technology, Lincoln Laboratory, Lexington, US. Initial forms
  auto-matched to the full list names. ok.
- sun2009a (2; single): The Ohio State University, Electroscience Laboratory, Department of Electrical and Computer
  Engineering, Columbus, US. ok.
- srinivasan2020a (10; prose): P1 IMEC, 3D and Silicon Photonics Technologies Department, Leuven, BE (street not
  recorded), seven authors; P2 Ghent University-IMEC (dash-joined kept as printed, D426), IDLab, Department of
  Information Technology, Ghent, BE, three authors. The equal-contribution sentence is not an affiliation. Xin Yin /
  list Xin Liang Yin: dropped middle name, auto-matched by the checker; same person by context (IDLab, Ghent, the
  only Yin in the list); slot 0 would be rejected (SR1, D302). ok.
- bahadori2017 (8; prose): "The authors are with" Columbia University, Department of Electrical Engineering, New
  York, US. K. Bergman / Keren Bergman auto-matched. ok.
- hughes2018a (4; single): Stanford University, Ginzton Laboratory, Stanford, country empty (state and postal code
  only; HU1 with US: 2 errors). ok.
- saeedi2015 (4; prose): P1 California Institute of Technology, Pasadena, US (Saeedi, Emami); P2 CEA-Leti, Grenoble,
  FR (Menezo, Pares; statement article "the" not copied). ok.
- daldosso2004a (9; prose, slots from header): P1 University of Trento, Department of Physics, Trento, IT (five
  authors); P2 ITC-IRST with its parenthesized expansion kept as printed (hyphenation across the line joined),
  Microsystem Division, Trento, IT (four authors; unmapped). ok.
- chiles2018 (12; printed): NIST, Applied Physics Division / Time and Frequency Division, Boulder, country empty
  (street, state, postal code only; CH1 with US: 2 errors). Asterisk on Chiles (corresponding author, symbol). Scott
  Diddams / Scott A. Diddams auto-matched. ok.
- campbell2007 (1; single, locator p.1 footnote): "The author is with" University of Virginia, Department of
  Electrical and Computer Engineering, School of Engineering and Applied Science, Charlottesville, US. Prose with P1
  fails (CA1, 2 errors: singular subject not read), so single + footnote locator is the committed form (lit_h104
  moller2001 and earlier). ok.
- barwicz2006a (6; prose, slots from header): "The authors are with" MIT, Research Laboratory of Electronics,
  Cambridge, US. Popović written with the intended letters (D282). ok.
- baehrjones2012b (15; printed, slots from header): University of Washington, Department of Electrical Engineering,
  Seattle, US (campus box not recorded); Institute of Microelectronics, Singapore, SG (A*STAR parent not copied;
  ror match org_astar_ime); University of Delaware, Department of Electrical and Computer Engineering (a period
  printed between department and university; checker folds punctuation), Newark, US (building address not recorded).
  Asterisk on Baehr-Jones (symbol). ok.
- lee2008c (6; single, slots from header): ICCL, Electronics and Telecommunications Research Institute, Daejeon,
  country empty. Checked as asked: a country word is printed after the city, but fused to the contact address as one
  token in both text layers and on the page render (no separator), so it is masked in `show` and the checker cannot
  verify it (LE1 with KR: 2 errors, md and pdf). Country empty is the only passing form and correct; the note's
  reason ("masked ... in this view") is imprecise: F1. ok.
- preston2009 (5; printed, slots from header): Cornell University, School of Electrical and Computer Engineering /
  School of Applied and Engineering Physics, Ithaca, country empty (state and postal code only; PR1 with US: 2
  errors). Lipson 1* (asterisk symbol). ok.
- barrios2007 (7; printed, slots from header): 1 Universidad Politécnica de Madrid, unit ISOM, Madrid, ES (the school
  printed after the university cannot join the unit: not contiguous with ISOM; BR1 with the school as unit: 2
  errors; noted); 2 Universidad Politécnica de Valencia, NTC, Valencia, ES; 3 KTH – Royal Institute of Technology,
  Microsystem Technology Laboratory, School of Electrical Engineering, Stockholm, SE; 4 Universidad Politécnica de
  Madrid, Centro Láser, Madrid, ES. Streets and postal codes not recorded. ok.
- yu2022c (10; printed): Zhejiang University with the state key laboratory / college / research center chain,
  Hangzhou, CN; South China Normal University with the provincial key laboratory / academy chain, Guangzhou, CN; South
  China Normal University, National Center for International Research on Green Optoelectronics, Guangzhou, CN; Sun
  Yat-Sen University, state key laboratory / school chain, Guangzhou, CN; Zhejiang University with the Jiaxing key
  laboratory / research center / Jiaxing Research Institute chain, Jiaxing, CN. Markers 6 and 7 contact lines (line
  starts seen); Guo 2,3,6 and Liu 1,5,7 in both layers; YU1 (Liu Liu without 7) 2 errors. Yu Xue printed vs list
  "Xue Yu": order swap, auto-matched to slot 1; the list form as author name fails (YU2, 2 errors). Daoxin Dai / list
  "Daoxin Dai A" (D412 artefact) auto-matched. ok.
- noordegraaf2009 (4; printed, slots from header): Crystal Fibre A/S, Birkerød, DK (street, postal code not
  recorded); Technical University of Denmark, DTU Photonics, locality empty (postal code only), DK; University of
  Sydney, School of Physics, locality empty (state abbreviation and postal code only; "Sydney" only inside the org
  name; NO1 locality Sydney passes, review-only gap), AU; Anglo-Australian Observatory, Epping, AU (postal box not
  recorded). Noordegraaf 1,2; Bland-Hawthorn 3,4. The note says the asterisk marks the corresponding author, but no
  author name carries an asterisk in either text layer or on the page render (only the footnote line prints it): F2.
  ok.

## Fixes

Note-only; no field, marker or slot changes; derived rows, `compare.csv` and `unmapped_orgs.csv` unchanged (probe
FIX). Each replaced string occurs once in `headers.yaml`.

- F1 lee2008c note (line 302): the country word is printed but fused to the contact token in both layers and on the
  page; "masked in this view" understates it. Replace
  `the text after the city is masked with the contact line in this view, so no country is verifiable (country empty)`
  with
  `the country word after the city is printed fused to the contact address as one token in both text layers and on the page render, so the checker cannot verify it (country empty)`
- F2 noordegraaf2009 note (line 369): no author carries the asterisk. Replace
  `slots from the header, D352); asterisk marks the corresponding author; block 2 prints only a postal code`
  with
  `slots from the header, D352); a corresponding-author footnote is printed with an asterisk that no author name carries (page render); block 2 prints only a postal code`
- N1 (optional) hill2003 note (line 30): cite the closest precedent (building abbreviation + room number). Replace
  `lit_h65 koos2007 / lit_h94 kimble2008 precedent`
  with
  `lit_h65 koos2007 / lit_h86 besse1994 / lit_h94 kimble2008 precedent`

## Observations (no YAML change)

- O1 hill2003: one more room-class code kept verbatim in `skip_between` (D742 / D916 owner-list item for a
  D410-style sentinel so such tokens can leave the YAML). Not stored in any derived file.
- O2 lee2008c: a printed country is unverifiable because it is fused to a contact token; no checker route offline.
  If the masking ever splits a leading country word off a fused contact token, re-record with KR.
- O3 Known review-only checker gaps reconfirmed: city inside the org name accepted as locality (EL1 Cork, NO1
  Sydney); a structured more_orgs alternative to the D288 department drop passes (EL2).
- O4 srinivasan2020a Xin Yin / list Xin Liang Yin is an auto-match with a dropped middle name (D426 review list for
  dropped-part matches, if the coordinator keeps one).

## Lists for the coordinator

- Re-record list: lee2008c country (only if O2 is ever solved).
- D426 review list: srinivasan2020a #8 (dropped middle name, auto-matched); sinobad2018 #5 Stephen / Steve and
  takesue2008 #6 script transliteration are D287 explicit slots.
- Org round (5 unmapped strings, 11 rows): Crystal Fibre A/S, DK (3); ITC-IRST with expansion + unit Microsystem
  Division, IT (4); Universidad Politécnica de Madrid + units ISOM (1) and Centro Láser (2), ES (registry alias
  candidate); Anglo-Australian Observatory, AU (1).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 2 warnings; derived files byte-identical | batch as written |
| SI1 / TA1 | sinobad2018 #5 / takesue2008 #6 without explicit slot | 2 / 2 errors | explicit slots required |
| HI1 | hill2003 without `skip_between` | 2 errors | unit-org gap needs the verified skip |
| EL1 / EL2 | ellis2009 locality Cork / UCC as structured more_orgs with the department | 0 / 0 errors | review-only alternatives; D288 form kept |
| CA1 | campbell2007 as prose P1 | 2 errors | singular subject not read; single + footnote locator correct |
| MI1 / FA1 | miscuglio2019 La Jolla / faneca2021 corrected centre spelling | 2 / 2 errors | misprints must stay as printed |
| HE1 / CH1 / PR1 / HU1 | country US on he2018b block 1 / chiles2018 block 1 / preston2009 block 1 / hughes2018a | 2 errors each | no country printed; empty correct |
| LE1 | lee2008c country KR | 2 errors | fused country not verifiable; empty correct |
| NO1 | noordegraaf2009 block 3 locality Sydney | 0 errors | review-only gap (city inside org) |
| SR1 | srinivasan2020a Xin Yin slot 0 + author_list_differs | 1 error (D302) | auto-match is the only passing form |
| SB1 / YU1 | sinobad2018 Grillet without 6 / yu2022c Liu Liu without 7 | 2 / 2 errors | last-author contact markers checked |
| YU2 | yu2022c author 1 written as the list form Xue Yu | 2 errors | printed order Yu Xue required |
| BR1 | barrios2007 block 1 unit = the school printed after the org | 2 errors | ISOM-only unit correct |
| FIX | F1, F2, N1 applied (scratch copy) | 0 errors, 2 warnings; derived rows / compare / unmapped byte-identical; 3 note lines differ | fixes safe |

## Verdict

GO. Apply F1-F2 (note text only; only the stamp changes on re-check); N1 optional. Extractor calls in the brief
ruled: hill2003 room code in `skip_between` is the D742 / D916 unit-org-gap class, not D426 G6 (paper ok, correct);
ellis2009 Tyndall + more_orgs University College Cork with the department dropped (D288) and locality empty, correct;
lee2008c country empty correct (a country word is printed but fused to the contact token and unverifiable; note
reason F1); empty countries on he2018b blocks 1 / 3, chiles2018, preston2009, hughes2018a and empty localities on
noordegraaf2009 blocks 2-3, correct (none printed); sinobad2018 Stephen / Steve Madden and takesue2008 Yasuhiro
Tokura explicit slots, required and allowed (D287); yu2022c Yu Xue vs list Xue Yu, auto-matched, correct;
srinivasan2020a Xin Yin vs Xin Liang Yin, auto-matched, correct; faneca2021 and miscuglio2019 misprints kept as
printed, required. No street, building, postal code, P.O. box or e-mail text anywhere, notes included.
