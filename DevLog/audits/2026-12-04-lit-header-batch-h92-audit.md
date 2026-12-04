---
title: Fresh-context audit of the lit author-affiliation batch lit_h92 (25 papers)
date: 2026-12-04
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h92/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 through D941 (D352-D369, D412, D426 G4 / G6, D442, D466, D779, D882, D886, D888, D916); D249, D285, D287, D288, D301, D302 from DevLog-008; format from the lit_h90 audit
verdict: GO after F1-F6 (no wrong name, slot, marker or org; 2 slots under-recorded by two avoidable `unreadable` calls, F3 / F4; 22 imprecise rows, F1 / F2; 2 imprecise notes, F5 / F6); 188 slots audited (203 YAML authors incl. 15 header-only buf2013 authors at slot 0), 186 recorded + 2 no_header now, 188 recorded after F3 / F4; rows 207 -> 210
---

# Lit header batch audit: lit_h92 (2026-12-04)

## Scope

Batch lit_h92: 25 papers. Numbered blocks for 20 (delhaye2011, papon2019, lukens2016, buf2013, binetti2009,
mashayekh2021, baba2008, hulme2017, mercante2016, kim2019b, daudlin2025, zhang2017f, masood2014, farmakidis2019,
shi2019, li2021c, liu2019e, christiansen2020, siew2018, marpaung2015), mixed layout for 1 (park2005: one unmarked block
plus a lettered present address), single unmarked blocks for 3 (notomi2004, johnson2001, beling2016), IEEE prose
footnote statements for 1 (sparacin2005). 188 slots (compare.csv), 8 papers `slots_from_header`; 207 rows.
Restricted corpus: this record names only authors, orgs, units, cities and countries; no paper text is quoted and no
contact, street, building, site, postal or box text is copied (such spans are named by type only).

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h92 --corpus lit --codes <id> --pdf`
  (all 25); output in the session scratchpad `h92_audit/show/` only. Footnote and margin blocks (papon2019,
  binetti2009, sparacin2005, daudlin2025, li2021c, baba2008) read on the full page in both layers.
- Per slot: printed name vs the `show` author list (or the header order for the 8 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes.
- Committed lit batches grepped for each form question: UC campus forms (171 committed `campus: "Santa Barbara"`
  blocks, all with locality Santa Barbara; the identical print
  "University of California Santa Barbara, <state> ..., USA" is recorded with locality Santa Barbara in lit_h75
  hulme2013 / hulme2015, lit_h76 belt2017, lit_h30 huang2016, lit_h07 huang2019 and, by audit fix, lit_h84 guo2013);
  UC campus followed by a department (lit_h12 fang2006, lit_h17 kang2008 / kang2008a, lit_h73 park2007a, lit_h77
  fang2008a: campus form without unit; lit_h76 dai2010 whole-string org with unit); Nature-format page-1 footer blocks
  (15 committed papers, all `p.1 footnote`; notes "blocks printed at the foot of page 1": 12 footnote, 1 header,
  lit_h17 chen2000); unmarked block plus a present-address-only author (lit_h29 hausmann2014, lit_h85 mueller2010:
  author readable, both `single`); D426 G4 papers (keyvaninia2019, yang2010, moscosomartir2017, cheung2015,
  patel2014: all without an unmarked block); the D779 / D659 cue-gap handling (lit_h83 dory2019 after its F1);
  IEMN (committed grouped form with unit IEMN DOAE and the university in more_orgs); University of Sydney blocks
  without a printed city (13 committed, locality ""); swapped name parts with slot set (lit_h04, lit_h30, lit_h36,
  lit_h53); Kgs. Lyngby as printed (14 committed); IISER (lit_h05 Mohali campus form); "Daoxin Dai A" list artefact
  (D412).
- `references/*/text.md` grepped for the masood2014 cue: 1 paper in the corpus (masood2014 only).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, building,
  street, road, drive, blvd, rue, suite, room, box, Postbus, Cedex, every 2+-digit token, and each street / site
  token printed in this batch's blocks searched by its printed spelling and not repeated here). Hits: the file
  comments; type words in notes ("street address(es)", "postal codes", "postal box", "a building number", "a building
  name", "a site name", "website", "phone line", "contact line", "Cedex" as a dropped designation); 4-digit years,
  decision ids and slot numbers. No street, building number, postal code, P.O. box or e-mail text anywhere, notes
  included. Derived files: 0 hits.
- Probes on scratch copies (`h92_audit/probes/probe.py` + `v1.py` / `fix.py`, scratch `LIT_BASE`, `RunLog`
  redirected to `h92_audit/logs/`; 57 runs). BASE_W: 0 errors, 2 warnings (buf2013 slot 18, mashayekh2021 slot 5),
  derived files byte-identical to the stamped ones. Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41,
  unchanged during the audit. md5 of every batch file identical before and after the audit; `check_stamp.txt` matches
  `headers.yaml` (sha256 044b7ad2...).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h92 | 25 / 25 | 188 | 166 | 0 | 2 (park2005 #3, masood2014 #9: F4, F3) | 20 slots / 22 rows (hulme2017 #1-#6, #9 locality: F1; daudlin2025 #1-#13 locator: F2) | 0 |

- Papers as written: ok 23, partial 2 (park2005, masood2014); after F3 / F4: ok 25. Unreadable 0.
  `slots_from_header` 8 (delhaye2011, notomi2004, binetti2009, kim2019b, johnson2001, sparacin2005, christiansen2020,
  marpaung2015: exactly the papers.csv rows with `n_authors_meta` 0); `author_list_differs` 1 (buf2013, 15 header-only
  authors at slot 0); explicit slots 3 (buf2013 #18, mashayekh2021 #5, farmakidis2019 #7); present addresses 2 rows
  (papon2019 †, marpaung2015 3), 3 after F4; additional rows 17; dropped-marker entries 1 (lukens2016 #2 contact
  line), 2 after F3; prose papers 1; 9 unmapped org strings.
- Per paper (slots / rows as written): delhaye2011 5 / 6; park2005 4 / 3; papon2019 10 / 11; notomi2004 5 / 5;
  lukens2016 2 / 2; buf2013 30 / 30 (45 printed); binetti2009 12 / 12; mashayekh2021 9 / 9; baba2008 1 / 2; hulme2017
  9 / 11; mercante2016 6 / 6; kim2019b 13 / 13; johnson2001 2 / 2; daudlin2025 13 / 15; zhang2017f 9 / 13; masood2014
  9 / 8; farmakidis2019 9 / 9; shi2019 6 / 6; beling2016 3 / 3; sparacin2005 3 / 3; li2021c 6 / 10; liu2019e 4 / 4;
  christiansen2020 2 / 4; siew2018 8 / 10; marpaung2015 8 / 9.
- Privacy findings: 0. Notes: 19 correct, 6 changed by fixes (buf2013 F5, marpaung2015 F6 imprecise; hulme2017,
  daudlin2025, masood2014, park2005 follow F1-F4).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (188 + 15 header-only) | all | 0 | 0 | 0 |
| markers (186 readable authors + 2 unreadable) | 186 | 0 | 2 (park2005 #3, masood2014 #9 unreadable where precedent keeps them readable: F4, F3) | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (207 rows) | 200 | 0 | 7 (hulme2017 block 1 locality: F1) | 0 |
| roles (primary / additional / present address) | 207 | 0 | 0 | 0 |
| locators | 192 | 0 | 15 (daudlin2025: F2) | 0 |
| notes (25) | 19 | 0 | 2 (buf2013 F5, marpaung2015 F6) + 4 following F1-F4 | 0 |

## Per-paper findings

- delhaye2011 (5; printed, arXiv, slots from header): Max-Planck-Institut für Quantenoptik, Garching, DE (detached
  umlaut, D282); EPFL, Lausanne, CH. Asterisk = contact line. DE1 (Gavartin on 1) 2 errors. ok.
- park2005 (4; layout + printed present address): unmarked block University of California + campus Santa Barbara,
  locality Santa Barbara (printed on the next line), US; ECE Department printed after the campus: PA2 (unit added) 5
  errors, PA3 (whole-string org + unit) 0 errors; the campus form without unit is the committed majority form for this
  print (fang2006, kang2008, kang2008a, park2007a, fang2008a): confirmed. Block a "Currently at" NTT Corporation + unit
  NTT Photonics Laboratories, Atsugi-shi, JP, present address (PA5 as affiliation 3 errors). Kodama: the extractor's
  D426 G4 call does not apply. G4 is the shape without an unmarked block (all five committed G4 papers); with an
  unmarked block the checker gives an author whose only marker is a present address the unmarked block as primary
  (`regular_only`, "single unmarked block (+ a present-address marker, if any)"), the committed hausmann2014 /
  mueller2010 form. PA7 (status ok, Kodama readable `["a"]`) 0 errors, 0 new warnings; rows: UCSB layout grade B +
  NTT present address. PA1 (readable, status left partial) 1 error (status only); PA4 / PA6 (a dropped / no markers)
  3 / 1 errors. F4.
- papon2019 (10; printed, arXiv): blocks 1-2 University of Copenhagen (unit chain Hy-Q, Niels Bohr Institute / Niels
  Bohr Institute), Copenhagen, DK; block 3 Ruhr-Universität Bochum + chair, Bochum, DE. Dagger on Stobbe = "Present
  affiliation" footnote (D442): Technical University of Denmark + unit "Department of Photonics Engineering, DTU
  Fotonik" (one contiguous printed segment), Kongens Lyngby, DK, `p.1 footnote` (building number and postal code not
  copied). PO1 (as affiliation) 2 errors; PO2 (Stobbe without dagger) 3 errors; PO3 (header locator) 0 errors
  (review-only; footnote is where it is printed). Asterisks equal contribution, double dagger contact (symbols). ok.
- notomi2004 (5; single, slots from header): NTT Corporation + unit NTT Basic Research Laboratories, Atsugi, JP. ok.
- lukens2016 (2; printed, Optica capitals): ORNL Quantum Information Science Group, Oak Ridge, US; marker 2 on the
  last author points to the contact line (LU1 without the dropped entry 2 errors). ok.
- buf2013 (30 list / 45 printed; printed): STMicroelectronics, Crolles, FR (Cedex dropped); Luxtera, Carlsbad, US.
  All 45 marker runs checked in both layers (BU2 Chi on 1, BU6 De Dobbelaere on 1: 2 errors each). "Y.Chi" carries a
  superscript-two glyph in both layers (not an `^{...}` superscript in the PDF view, but the character itself is a
  superscript 2): read as marker 2, accepted (not a lookalike in the D286d sense; BU1 unreadable would need status
  partial). Pelissier-Tanon vs list Pellissier-Tanon: plain misspelling, slot 18 (D287; BU3 without slot 1 error).
  The header prints 45 authors, not 46: authors 31-45 (S. Jan to B. Sautreuil, 15 names) at slot 0, matching the YAML
  (F5). BU5 (Sautreuil left out) 0 errors: the known h86 O3 gap, the YAML is complete. ok.
- binetti2009 (12; printed, parenthesized markers, slots from header): blocks as first-page footnotes: TU Eindhoven
  + unit COBRA Research Institute, Eindhoven, NL; CEA-LETI, Grenoble, FR; TRACIT Technologies, Grenoble, FR; Ghent
  University - IMEC + unit INTEC, Gent, BE (site names, street, box and postal text not copied). BI1 1 error x3. ok.
- mashayekh2021 (9; printed, capitals): RWTH Aachen Institute of Integrated Photonics, Aachen, DE; TOPTICA Photonics
  AG, Gräfelfing, DE; LioniX International BV, Enschede, NL; Miltenyi Biotec, Bergisch Gladbach, DE. THEO VEENSTRA vs
  list T.T. Veenstra: distinctive family name, first initial agrees, second initial missing: explicit slot 5 is the
  D369 / D287 form (MS1 no slot 2 errors; MS2 slot 0 1 error). ok.
- baba2008 (1; printed): the byline and blocks follow the standfirst (no Abstract heading); both blocks found by the
  checker. Yokohama National University ECE, Yokohama, JP; Japan Science and Technology Agency + unit CREST, Tokyo, JP
  (wards, street, postal, phone not copied). BA1 (marker 2 removed) 1 error. ok.
- hulme2017 (9; printed, capitals): block 1 prints the ECE department, then University of California Santa Barbara
  (no comma), then only the state and USA: campus form correct, but locality "" contradicts the committed form for
  this exact print (all 171 committed UCSB campus blocks; lit_h84 F2 fixed guo2013 from "" to Santa Barbara for the same
  print). HU1 (locality Santa Barbara) 0 errors. F1. Blocks 2-4: National Central University EE, Jungli, TW; Beijing
  Jiaotong University Institute of Lightwave Technology, Beijing, CN; Keysight Technologies, Santa Clara, US. HU3 1
  error x3. Otherwise ok.
- mercante2016 (6; printed, capitals): University of Delaware ECE, Newark, US; Phase Sensitive Innovations, Inc.,
  Newark, US. ME1 3 errors. ok.
- kim2019b (13; printed, ISSCC, slots from header): University of California + campus Berkeley, Berkeley; MIT,
  Cambridge; Colleges of Nanoscale Science and Engineering, Albany; each block prints only a state abbreviation, no
  country: country "" is the D249 value (KI1 country US 2 errors). KI2 2 errors. ok.
- johnson2001 (2; single, slots from header): MIT + unit "Dept. of Physics and Center for Materials Science and
  Engineering" (one printed unit line), Cambridge, US. ok.
- daudlin2025 (13; printed, Nature Photonics): the markers after line breaks are in both layers; blocks: Columbia EE,
  New York; AFRL + unit Information Directorate (committed form in lit_h32 / lit_h78), Rome; Dartmouth Thayer School of
  Engineering, Hanover; Cornell ECE, Ithaca; all US. The blocks are printed at the foot of page 1: all 15 committed
  Nature-format papers with page-1 blocks use `p.1 footnote`, and 12 of 13 committed notes saying "foot of page 1" do
  too. DA1 (footnote locators) 0 errors. F2. DA2 / DA3 2-3 errors. Otherwise ok.
- zhang2017f (9; printed, capitals): Ghent University – imec + Photonics Research Group, Gent, BE; Ghent University
  Center for Nano- and Biophotonics, locality "" (no city printed), BE; Tyndall National Institute, Cork, IE (building
  name and parent UCC not copied: loi2019 / D416 form; ZH1 with UCC in more_orgs 0 errors, review-only); X-Celeprint
  Limited, Cork, IE. ZH2 2 errors. Günther / Gunther, O'Callaghan matched. ok.
- masood2014 (9; printed): block 1 Ghent University – imec + unit Photonics Research Group (INTEC), Ghent, BE
  (department and centre after the org not copied: lit_h87 dwivedi2015 form, verified); block 2 imec vzw, Leuven, BE.
  Block 3 opens with "now also with:" after marker 3. Checker: CUE_OPT accepts "now with" and "also with" but not the
  combined "now also with", so MA1 (block 3 as affiliation) and MA2 (as present address) fail 2 errors each
  ("marker + first field not printed"): a new, real checker gap (1 paper in the corpus). Role: "also" makes it an
  additional affiliation (D442 "Also with" rule), not a present address; the extractor's note agrees. Handling: the
  committed precedent for an additional-affiliation block whose cue the checker rejects is lit_h83 dory2019 F1
  (author readable, marker in `dropped_markers`, paper ok; D779 / D659). MA3 (that form) 0 errors; MA4 (marker 3 just
  removed) 2 errors (last-author check, D886); MA5 (no markers, unreadable) 0 errors. Making Bogaerts unreadable loses
  a verified Ghent row: F3.
- farmakidis2019 (9; printed, manuscript): University of Oxford Department of Materials, GB; University of Exeter,
  GB; University of Munster (as printed), DE; no city printed in any block: locality "" (FA3 Oxford 0 errors,
  review-only gap). "David C Wright" vs list "C. David Wright": the same name parts in swapped order, committed "slot
  set" form (lit_h04, lit_h30, lit_h36, lit_h53); FA1 (no slot) 0 errors, FA2 (slot 0) 2 errors (D302: the name is
  compatible with slot 7). The explicit slot is redundant but harmless. ok.
- shi2019 (6; printed, capitals): Ghent University-imec + Photonics Research Group, INTEC Department, Gent, BE; IMEC,
  Heverlee, BE. SH1 2 errors. ok.
- beling2016 (3; single, Optica capitals): University of Virginia ECE, Charlottesville, US. ok.
- sparacin2005 (3; prose, slots from header): P1 Sparacin, Kimerling MIT DMSE, Cambridge, US; P2 Spector MIT +
  unit Lincoln Laboratory (hyphenated across a line), Lexington, US. SP1 5 errors. ok.
- li2021c (6; printed, margin blocks): Zhejiang University with the full five-part unit chain, Hangzhou, CN;
  Zhejiang University Ningbo Research Institute, Ningbo, CN. LI1 2 errors. List "Daoxin Dai A" is the D412 artefact
  (note silent; committed notes are split on mentioning it; list item, no fix). ok.
- liu2019e (4; printed, capitals): Zhejiang University SKL MOI + College chain, Hangzhou, CN (campus name before the
  city not copied); Hewlett Packard Enterprise + unit Hewlett Packard Labs, Palo Alto, US. List "Daoxin Dai A" (D412).
  ok.
- christiansen2020 (2; printed, arXiv, slots from header): DTU Mechanical Engineering, Kongens Lyngby; DTU NanoPhoton,
  "Kgs. Lyngby" as printed (CH1 Kongens Lyngby for block 2 2 errors), DK. ok.
- siew2018 (8; printed, capitals): NUS ECE / Physics, Singapore, SG; University of Hyogo graduate school chain,
  locality "" (only the country printed), JP; block 4 IEMN full name as org, unit IEMN DOAE, University of
  Valenciennes in more_orgs, Valenciennes, FR: the committed IEMN form (grouped G6 block, same unit, university in
  more_orgs; D285 / D466). SI1 / SI2 (university as org / no more_orgs) 0 errors, review-only. ok.
- marpaung2015 (8; printed, capitals, slots from header): University of Sydney CUDOS / IPOS / School of Physics
  chain and ANU CUDOS / Laser Physics Centre: each prints only a state or territory abbreviation: locality "" (D288;
  the 13 committed University of Sydney blocks without a printed city use ""). Block 3 "Present address" IISER, then College
  of Engineering, then Trivandrum glued to its postal code, then the state, India: present address (MP3 as affiliation
  2 errors), org IISER + campus Trivandrum + locality Trivandrum. The campus is not printed directly after the org, so
  this stretches D301, but IISER is a multi-institution name (lit_h05 IISER Mohali uses the campus form) and without
  the campus the row could only map to the homonym; College of Engineering reads as the host site in the address
  position (tsakyridis2020 form, D466). Accepted as a judgment call; the checker does not verify campus placement (MP1
  no campus, MP2 College of Engineering in more_orgs, MP4 campus "Kerala": 0 errors each). The note calls College of
  Engineering "the host campus", which is not printed: F6. ok.

## Extractor calls (verified)

1. park2005 partial, Kodama unreadable under D426 G4: not confirmed. G4 is the no-unmarked-block shape; here the
   unmarked block gives Kodama a primary row (checker `regular_only`, hausmann2014 / mueller2010 form, PA7 0 errors).
   F4. Main block as layout grade B, University of California + campus Santa Barbara, ECE Department not recorded:
   confirmed (PA2, PA3; committed fang2006 / kang2008 / park2007a / fang2008a form). The contract keeps a single
   unmarked block next to a marked block as `layout`; the two committed present-address-only precedents used `single`
   (PA8 single 0 errors): O1.
2. masood2014 "now also with:" cue: a new checker gap (MA1, MA2; CUE_OPT has `nowwith` and `alsowith`, not
   `nowalsowith`). Bogaerts unreadable is valid but not the committed handling: F3 (dory2019 form, MA3).
3. buf2013 author_list_differs: confirmed with a count correction (45 printed, authors 31-45 at slot 0: F5);
   Pelissier-Tanon slot 18 (D287) and "Y.Chi" superscript-two marker 2: confirmed.
4. mashayekh2021 THEO VEENSTRA slot 5 (D287 / D369): confirmed (MS1, MS2).
5. farmakidis2019 "David C Wright" slot 7: confirmed (swapped-order precedent; FA1 shows the checker matches it
   unaided, FA2 shows slot 0 is rejected).
6. marpaung2015 campus Trivandrum with College of Engineering left out: accepted as a judgment call (see paper); note
   wording F6.
7. papon2019 dagger as a D442 present address, DTU Fotonik unit, `p.1 footnote`: confirmed (PO1, PO2).
8. siew2018 IEMN as org, University of Valenciennes in more_orgs: confirmed (committed IEMN form).
9. Empty localities: farmakidis2019 (3 blocks), marpaung2015 blocks 1-2, siew2018 block 3, zhang2017f block 2:
   confirmed (no city printed, D288). hulme2017 block 1: not confirmed (the campus place is the city in all committed
   UCSB rows): F1. kim2019b country "": confirmed (D249; KI1 2 errors).
10. No street, building, postal code, P.O. box or e-mail text anywhere in the batch, notes included. Confirmed.

## Fixes (exact YAML edits)

All in `data/_staging/people/lit_headers/lit_h92/headers.yaml` (line numbers as of sha256 044b7ad2...).

F1 (hulme2017 block 1 locality Santa Barbara, D301, lit_h84 guo2013 F2 form; 7 rows). Line 181, replace

```
    - {marker: "1", basis: printed, org: "University of California", campus: "Santa Barbara", unit: "Electrical and Computer Engineering Department", locality: "", country: "US"}
```

with

```
    - {marker: "1", basis: printed, org: "University of California", campus: "Santa Barbara", unit: "Electrical and Computer Engineering Department", locality: "Santa Barbara", country: "US"}
```

and in the note on line 179 replace

```
block 1 prints University of California Santa Barbara without a comma (org University of California, campus Santa Barbara, D301) and then only the state (no city, locality empty)
```

with

```
block 1 prints University of California Santa Barbara without a comma, followed by the state (org University of California, campus Santa Barbara, locality Santa Barbara, D301, lit_h84 guo2013 form)
```

F2 (daudlin2025 page-1 footer blocks, Nature-format precedent; 15 rows). Lines 247-250, append
`, locator: "p.1 footnote"` before the closing brace of each block:

```
    - {marker: "1", basis: printed, org: "Columbia University", unit: "Department of Electrical Engineering", locality: "New York", country: "US", locator: "p.1 footnote"}
    - {marker: "2", basis: printed, org: "Air Force Research Laboratory", unit: "Information Directorate", locality: "Rome", country: "US", locator: "p.1 footnote"}
    - {marker: "3", basis: printed, org: "Dartmouth College", unit: "Thayer School of Engineering", locality: "Hanover", country: "US", locator: "p.1 footnote"}
    - {marker: "4", basis: printed, org: "Cornell University", unit: "Department of Electrical and Computer Engineering", locality: "Ithaca", country: "US", locator: "p.1 footnote"}
```

and in the note on line 245 replace `blocks printed at the foot of page 1;` with
`blocks printed at the foot of page 1 (locator p.1 footnote);`.

F3 (masood2014: Bogaerts readable with marker 3 dropped, lit_h83 dory2019 handling, D779 / D659; paper partial -> ok;
+1 row). Line 286 (the line right after `- source_id: lit:masood2014`), replace `  status: partial` with
`  status: ok`. Line 287 (note), replace

```
block 3 not recorded and author 9 unreadable (printed markers 1 and 3, no rows);
```

with

```
block 3 not recorded, its marker 3 in dropped_markers of author 9 (Wim Bogaerts), who stays readable with marker 1 (lit_h83 dory2019 handling, D779 / D659);
```

Line 300, replace

```
    - {name: "Wim Bogaerts", markers: ["1"], unreadable: true}
```

with

```
    - {name: "Wim Bogaerts", markers: ["1"], dropped_markers: [{marker: "3", reason: "additional affiliation printed with the cue now also with (not supported by the checker)"}]}
```

F4 (park2005: Kodama readable; the unmarked block is his primary, the lettered block his present address;
hausmann2014 / mueller2010 form; paper partial -> ok; +2 rows). Line 19 (the line right after
`- source_id: lit:park2005`), replace `  status: partial` with `  status: ok`. Line 20 (note), replace

```
block a is a present address (Currently at) and the only block of author 3: the checker requires a regular affiliation per readable author, so author 3 is unreadable (carries marker a, no rows; checker gap: present-address-only author, D426 G4);
```

with

```
block a is a present address (Currently at) and the only marker of author 3, who carries marker a and, like the unmarked authors, gets the unmarked block as primary (lit_h29 hausmann2014 / lit_h85 mueller2010 form; D426 G4 applies only to papers without an unmarked block);
```

Line 27, replace

```
    - {name: "Satoshi Kodama", markers: ["a"], unreadable: true}
```

with

```
    - {name: "Satoshi Kodama", markers: ["a"]}
```

F5 (buf2013 note count). Line 75, replace

```
the header prints 46 authors, the author list has the first 30 (authors 31 to 46,
```

with

```
the header prints 45 authors, the author list has the first 30 (authors 31 to 45,
```

F6 (marpaung2015 note: no unprinted claim). Line 414, replace

```
then College of Engineering (the host campus, not recorded) and Trivandrum
```

with

```
then College of Engineering (printed between the org and the city, not recorded) and Trivandrum
```

Probe of the batch with F1-F6 applied (FIXALL6_W, write run on a scratch copy): 0 errors, 2 warnings (the same
buf2013 / mashayekh2021 slot warnings); papers ok 25, partial 0; rows 207 -> 210 (grade B 3 -> 4, present address
2 -> 3); derived-file changes only: 2 new park2005 rows (Kodama: UCSB layout B primary; NTT present address), 1 new
masood2014 row (Bogaerts: Ghent University – imec), hulme2017 locality Santa Barbara on 7 rows, daudlin2025 locator
`p.1 footnote` on 15 rows; `compare.csv` park2005 #3 and masood2014 #9 `no_header` -> `recorded`;
`unmapped_orgs.csv` unchanged. F5 / F6 change notes only. After applying, re-run
`uv run python scripts/ofc_headers.py check lit_h92 --corpus lit`.

## Observations (no YAML change)

- O1 Basis of an unmarked block next to a present-address-only marked block: the lit contract keeps it `layout`
  (grade B), the two committed precedents (hausmann2014, mueller2010) used `single` (grade A); both pass (PA7, PA8).
  park2005 keeps `layout` here; a one-line contract rule would settle it.
- O2 New checker gap: the combined cue "now also with" between a marker and its first field (masood2014; 1 paper in
  the corpus). Fix: accept `nowalsowith` (and `nowalsoat`) in `ALSO_CUES`, i.e. as an additional-affiliation cue,
  never a present-address cue (`CUE_WORDS` would see " now also " but not " now with ", so the role check stays
  `affiliation`; confirm with a test). Re-record: masood2014 block 3 Luceda Photonics, Dendermonde, BE for author 9.
- O3 Known checker gaps reconfirmed, all review-only: locality not enforced against the block (HU2 "California",
  FA3, SI3); campus content and placement not verified (MP1, MP2, MP4); more_orgs / org splits (ZH1, SI1, SI2, PA3);
  locator header vs footnote (PO3, DA1 both ways); a header-only author can be left out (BU5, h86 O3); an
  unreadable author's marker run only partly checked (MA5).
- O4 buf2013 #12 marker printed as a superscript-two character in both layers: the checker folds it to 2. No
  committed precedent; noted so later batches treat other superscript glyphs the same way.

## Lists for the coordinator

- Re-record list: masood2014 block 3 for #9 (O2).
- D412 author-list correction candidates: li2021c #6 and liu2019e #4 "Daoxin Dai A".
- Org round (9 unmapped strings): Beijing Jiaotong University (Institute of Lightwave Technology); Colleges of
  Nanoscale Science and Engineering (5 rows, country ""); Dartmouth College (Thayer School of Engineering); Indian
  Institute of Science Education and Research, Trivandrum (campus row; registry has only Mohali); Institute of
  Electronic, Microelectronics, and Nanotechnology (IEMN DOAE, 2 rows); Miltenyi Biotec; TRACIT Technologies;
  University of Hyogo; University of Valenciennes (2 rows).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE_W | none | 0 errors, 2 warnings; derived files byte-identical | batch as written |
| PA1 / PA7 / PA8 | Kodama readable (status partial) / readable + status ok / PA7 with single | 1 / 0 / 0 errors | G4 not applicable (F4, O1) |
| PA2 / PA3 | park2005 unit ECE Department on campus form / whole-string org + unit | 5 / 0 errors | campus form cannot carry the unit; committed majority form |
| PA4 / PA5 / PA6 | Kodama a dropped / block a as affiliation / Kodama no markers | 3 / 3 / 1 errors | present address verified |
| MA1 / MA2 | block 3 as affiliation / as present address | 2 / 2 errors | "now also with" cue gap (O2) |
| MA3 / MA4 / MA5 | Bogaerts readable + dropped 3 / readable without entry / unreadable no markers | 0 / 2 / 0 errors | F3 form passes |
| HU1 / HU2 | hulme2017 block 1 locality Santa Barbara / California | 0 / 0 errors | F1; locality review-only |
| DA1 | daudlin2025 `p.1 footnote` | 0 errors | F2 |
| BU1 / BU2 / BU3 / BU4 / BU5 / BU6 | Chi unreadable / Chi on 1 / no slot 18 / slot 0 / Sautreuil removed / De Dobbelaere on 1 | 2 / 2 / 1 / 0 / 0 / 2 errors | superscript-two marker and slot 18 verified; BU4 / BU5 known gaps |
| MS1 / MS2 | Veenstra no slot / slot 0 | 2 / 1 errors | explicit slot required |
| FA1 / FA2 / FA3 | Wright no slot / slot 0 / Oxford locality | 0 / 2 / 0 errors | swapped order matched; slot 0 rejected (D302) |
| MP1 / MP2 / MP3 / MP4 | no campus / College of Engineering in more_orgs / role affiliation / campus Kerala | 0 / 0 / 2 / 0 errors | present address verified; campus review-only |
| PO1 / PO2 / PO3 | dagger as affiliation / Stobbe without dagger / header locator | 2 / 3 / 0 errors | D442 present address verified |
| SI1 / SI2 / SI3 / ZH1 | IEMN alternatives / Hyogo locality / UCC in more_orgs | 0 each | review-only forms |
| KI1 | kim2019b block 1 country US | 2 errors | country not printed |
| CH1 | christiansen2020 block 2 Kongens Lyngby | 2 errors | printed abbreviation required |
| LU1 | lukens2016 without the dropped 2 | 2 errors | contact marker verified |
| BA1 / BI1 / DA2 / DA3 / DE1 / HU3 / KI2 / LI1 / ME1 / SH1 / ZH2 | one marker removed or moved | 1-3 errors each | markers verified |
| SP1 | Spector on P1 | 5 errors | statement subjects verified |
| FIXALL_W / FIXALL6_W | F1-F5 / F1-F6 | 0 errors, 2 warnings each; rows 210 | fixes verified |
