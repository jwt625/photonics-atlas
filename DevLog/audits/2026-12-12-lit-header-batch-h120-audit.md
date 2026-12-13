---
title: Fresh-context audit of the lit author-affiliation batch lit_h120 (25 papers)
date: 2026-12-12
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders and probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h120/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011 D284, D285, D287, D301, D352, D354, D366, D368, D369; format from the lit_h119 and lit_h118 audits
verdict: NO-GO as written; GO after F1 (mitchell2020: 8 printed authors missing, +8 slots, +8 rows) and F2 (dellmann2007 author 5 name as printed on the render, note); N1 optional (dellmann2007 note); 159 slots after F1 (151 audited as written + 8 missing), 146 recorded, 13 no_header (all correct); 0 wrong rows; 0 privacy findings
---

# Lit header batch audit: lit_h120 (2026-12-12)

## Scope

Batch lit_h120: 25 papers (24 ok, 1 partial: dellmann2007; 10 `slots_from_header`: dellmann2007, dimitropoulos2004,
degen2017, shi2003, chung2017a, georgas2011, shimizu2011, huang2021, mitchell2020, mangal2018a). As written: 151
slots in compare.csv, 151 YAML author entries (tombez2017 E. J. Zhang slot 0), 63 blocks, 165 rows in
header_rows.csv. Restricted corpus: this record names only authors, orgs, units, cities and countries; no contact,
street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h120 --corpus lit --codes <id>`
  with and without `--pdf` (50 dumps, scratchpad `h120_audit/show/`). Full page 1 of mitchell2020 rendered at 110 dpi
  and the header of dellmann2007 at 300 dpi with pdftoppm (scratchpad `h120_audit/render/`) and read.
- Per slot: printed name vs the author line and the `show` author list (or the header order for the 10 header-slot
  papers); markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role; locator;
  note.
- Checker logic read where a call depends on it: `analyse` (author location, last-author marker run, block start
  `pos`), `_locate_block` (marker search window before the first field).
- Committed batches grepped for each form question: Hong Kong University of Science and Technology blocks (15
  earlier, all locality Hong Kong / HK); the Institute of Industrial Science, University of Tokyo (14 earlier blocks
  with locality Tokyo); D369 slot 0 for a common family name with an unexplained second initial (lit_h03 M. B. Yu,
  lit_h06 Chicheng Zhang, lit_h13 Zongkai Li, lit_h21 Qian Liu); registry entries for Hamamatsu Photonics, IBM
  Research Zurich, Finetech.
- Address / contact scan of headers.yaml and every derived file (3+-digit tokens, contact sign, URL, street / road /
  avenue / boulevard / box / P.O. / zip / tel / fax / room / suite / building / mail / phone, and the printed street,
  building and postal strings of the 25 headers). Hits: years and decision ids in notes and source ids; "road" inside
  Broadcom; the type words "street address", "contact line", "ORCID line". No street, building, postal code, P.O.
  box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h120_audit/tools/probe.py` + `probes.json`, string replacements on a copy, scratch
  `LIT_BASE`, `RunLog` to `h120_audit/logs/`). BASE: 0 errors, 1 warning (vaidya2020 explicit slot);
  header_rows.csv, compare.csv, unmapped_orgs.csv and check_stamp.txt byte-identical to the batch; check_stamp
  matches headers.yaml (sha256 0c0930b1...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41. md5 of
  every batch file identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h120 | 25 / 25 | 151 written + 8 missing | 138 recorded + 13 correct no_header | 13 no_header (dellmann2007 #1-#10, #13, #14; tombez2017 list #2 Eric Zhang) | 8 (mitchell2020 #6-#13, F1) | 1 name (dellmann2007 #5, F2) + 1 note (N1) | 0 |

- Papers ok 24, partial 1 (dellmann2007), unreadable 0; unchanged by the fixes.
- Rows as written: primary 141, additional 24, present address 0; basis printed 107, single 31, per_author 15,
  prose 12; grade A 165; locator `p.1 header` 153, `p.1 footnote` 12; org match name 110, alias 24,
  name:no_parenthetical 13, ror 6, alias:no_parenthetical 3, name:no_article 1, unmapped 8 (4 strings).
- After F1 + F2 (probe FIX): 0 errors, 1 warning; slots 151 -> 159, recorded 138 -> 146, no_header 13, rows 165 ->
  173 (per_author 15 -> 23), unmapped strings 4 -> 5 (Finetech GmbH & Co, 2 rows).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (151 written + 8 missing) | 150 | 8 (mitchell2020 #6-#13 not recorded, F1) | 1 (dellmann2007 #5 OCR name, F2) | 0 |
| markers (incl. unreadable flags) | 151 | 0 | 0 | 0 |
| header position / order | 25 papers | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (63 blocks) | 63 | 8 (mitchell2020 G6-G13, F1) | 0 | 0 |
| roles (165 rows) | 165 | 0 | 0 | 0 |
| locators (63 blocks) | 63 | 0 | 0 | 0 |
| notes (25) | 23 | 0 | 2 (mitchell2020 with F1, dellmann2007 with F2 / N1) | 0 |

## Findings per paper

- kaushal2016 (2): two "is with" statements; P1 NorthCap University, unit Department of Electrical, Electronics and
  Communication Engineering, Gurgaon, IN; P2 École de technologie supérieure, unit Département
  de génie électrique, Montreal (printed without accent), CA. Membership designation not in the name. ok.
- vaidya2020 (16): three printed blocks; Xanadu, Toronto, CA; Oak Ridge National Laboratory, Oak Ridge, US;
  National Institute of Standards and Technology (NIST), Boulder, US. V.D. Vaidya explicit slot 1 (list Varun
  Vaidya): distinctive family name, only the middle initial missing (D369 / D287); probe VA1 without slot: 2 errors.
  ok.
- dellmann2007 (14; header slots; partial): render: "L. Dellmann^1, C. Berger^1, R. Beyeler^1, R. Dangel^1, M.
  Gmür^4, R. Hamelin^3, F. Horst^1, T. Lamprecht^1, N. Meier^1, T. Morf^1, S. Oggioni^2, Mauro Spreafico^2, R.
  Stevens^3, B. J. Offrein^1"; blocks 1 IBM Research GmbH, Zurich Research Laboratory, Rüschlikon, Switzerland; 2
  IBM Italy, EMEA Packaging Development, Vimercate, Italy; 3 INTEXYS photonics, L'Union, France; 4 Varioprint AG,
  Heiden, Switzerland. The render reads every name, marker and block; both text layers are the same OCR (apostrophe,
  trailing l and V for marker 1 of authors 1-4, 7, 9, 10; apostrophe for the marker of block 1; "31NTEXYS" for block
  3; "Gmtir" for Gmür). Extractor's calls checked one by one:
  - Block 2 with S. Oggioni and Mauro Spreafico: verified, the only recordable rows (2).
  - Block 1 with T. Lamprecht and B. J. Offrein: probes DE5 (Lamprecht readable + block 1 printed) and DE9 (both)
    pass with 0 errors, but only because `_locate_block` accepts a marker found before the block search start: the
    "1" it reads before "IBM Research GmbH" is Offrein's own author marker at the end of the author line; the block
    marker itself is an apostrophe in both layers. A `pdf` basis is rejected for lit (DE5pdf: "basis pdf without a
    local PDF"). Not recording block 1 is correct (O2).
  - Block 3 with R. Hamelin and R. Stevens: org "INTEXYS photonics" fails (DE6, 2 errors); the OCR form "1NTEXYS
    photonics" passes with readable authors (DE7) but would put OCR text into rows (lit_h50 adar1994 / lit_h119
    soole1996 O3 precedent). Unreadable is correct.
  - Author 5: block 4 Varioprint AG, Heiden, CH verifies; the name does not ("M. Gmür" readable: DE4, 2 errors).
    "M. Gmtir" readable with block 4 passes (DE3) but derives a row with an OCR name; unreadable is correct. The
    name of an unreadable author is not checked (D284): "M. Gmür" as printed passes (DE1, 0 errors), as lit_h119
    soldano1994 M. K. Smit (render spelling for an unreadable author). Recording the OCR form "Gmtir" carries it
    into compare.csv and the extra-authors review list: F2. Recording block 4 carried by the unreadable author (DE2,
    0 errors, no rows) is possible but adds no row; the note lists the block (O3).
  - Authors 1-4, 7, 9, 10 (lookalike markers): unreadable required (lookalikes not folded).
  Note: accurate except the Gmtir wording (F2); block 3's printed values are not listed (N1). ok after F2.
- srinivasan2018 (2): single unmarked block, unit Electrical and Computer Engineering Department, University of
  Minnesota, Minneapolis, US; asterisk on Srinivasan (corresponding). ok.
- dimitropoulos2004 (4; header slots): single block, unit chain Optoelectronic Circuit and Systems Laboratory,
  Department of Electrical Engineering (two printed lines), University of California with campus Los Angeles (D301);
  no country printed (country empty). ok.
- morichetti2007 (7): three statements; P1 "Corecom—Consorzio Ricerche Elaborazione Commutazione Ottica Milano"
  (line-break hyphen joined), Milan, IT; P2 Politecnico di Milano, Dipartimento di Elettronica e Informazione, Milan,
  IT; P3 LioniX BV, Enschede, NL. Membership designation outside the name; Andrea Melloni / René G. Heideman
  auto-matched to list forms. ok.
- lu2016c (6): four printed blocks (Rochester x3 with distinct units, NIST Boulder); Lin 3, 4 + asterisk. ok.
- degen2017 (3; header slots): per_author (D368): ETH Zurich, Department of Physics, Zurich, CH; Technische
  Universität München (detached accents folded), unit Walter Schottky Institut and Physik-Department, Garching, DE;
  Massachusetts Institute of Technology, unit Research Laboratory of Electronics and Department of Nuclear Science &
  Engineering, Cambridge, US. Symbol marks point to contact lines (ignored). ok.
- shi2003 (3; header slots): P1 "the General Photonics Corporation" (leading article as printed), Chino, US; P2
  University of Southern California, Department of Electrical Engineering, Los Angeles, US. ok.
- hitaka2023 (4): single block Hamamatsu Photonics K.K., Central Research Laboratory, Hamamatsu (ward printed
  before the city, note), JP. Unmapped: the registry has org_hamamatsu_photonics but not the K.K. form (alias
  request, O4). ok.
- han2020a (6): two blocks of the Hong Kong University of Science and Technology, locality Hong Kong, HK (districts
  in the note; 15 earlier blocks identical); block 2 unit "Department of Physics and William Mong Institute of Nano
  Science and Technology". ok.
- tombez2017 (5 + slot 0): single block IBM Thomas J. Watson Research Center, Yorktown Heights, US. E. J. ZHANG vs
  list "Eric Zhang": the second initial is unexplained and Zhang is a common family name (D369): slot 0 +
  `author_list_differs`, list slot 2 no_header (probe TO1 without slot: 1 error). TO2 (slot 2) passes, the checker
  does not enforce D369 on explicit slots (as lit_h119 O5); the extractor's form follows D369 and its precedents.
  ok.
- chung2017a (3; header slots): single block University of Southern California, Los Angeles; only the state
  abbreviation printed (country empty). ok.
- tang2022 (4): all authors 1, 2; Tsinghua University, Department of Electronic Engineering, Beijing, CN; Beijing
  National Research Center for Information Science and Technology (BNRist), Beijing, CN. ok.
- georgas2011 (5; header slots): single block Massachusetts Institute of Technology, Department of Electrical
  Engineering and Computer Science, Cambridge, no country (country empty). Vladimir Stojanović (detached accent
  folded). ok.
- zhang2016d (5): University of California with campus Santa Barbara, unit "Department of Electrical & Computer
  Engineering"; Morton Photonics, West Friendship; Johns Hopkins University, Department of Electrical and Computer
  Engineering, Baltimore; all US. ok.
- kannan2024 (7): per_author; Broadcom San Jose US (G1, G3, G4), Broadcom Kaohsiung "Taiwan (R.O.C)" TW (G2);
  Siliconware Precision Industries Ltd (SPIL), Taichung, TW (G5-G7). Order agrees with the author list. ok.
- shimizu2011 (9; header slots): render / PDF layer: block 1 PECST printed on its own line with no place; the place
  line follows block 2 (PETRA, Tsukuba). Probe SH1 (block 1 with Tsukuba, JP): 2 errors (the block-1 window ends at
  block 2), so locality and country empty is the only passing form and matches the print. Block 3 AIST, Tsukuba,
  JP; block 4 The University of Tokyo, Institute of Industrial Science, Tokyo (Meguro printed before it, note), JP.
  PECST maps by alias. ok.
- huang2021 (9; header slots): single block Intel Corporation, Santa Clara, no country printed; asterisks equal
  contribution, plus sign a contact line (no block, ignored). ok.
- lee2023 (5): Pusan National University, Busan, KR; Kwangwoon University, Seoul, KR; Sang-Shin Lee 2. ok.
- mitchell2020 (5 recorded of 13 printed; header slots): render (full page 1) prints 13 authors in three columns,
  each above its own block: column 1 Colin J Mitchell, Ali Khokhar, Xiangjun Wang, David J Thomson, James S
  Wilkinson; column 2 Ke Li, Xia Chen, Neil P Sessions, Christoph Daedlow; column 3 Ralph Schachler, Stevan
  Stanković, Katarzyna M Grabska, Graham T Reed. Both text layers list all 13 in this column-by-column order. Blocks:
  Optoelectronics Research Centre, University of Southampton, Southampton, UK for 11 authors; Finetech GmbH & Co,
  Berlin, Germany for Daedlow and Schachler. The YAML stops after Wilkinson (end of column 1): 8 printed authors and
  their blocks are missing, and with header slots the paper loses 8 slots, not only rows. Probe MI1 (all 13,
  G6-G13): 0 errors, +8 slots, +8 rows; MI2 (Ke Li and Xia Chen swapped): 4 errors, so the checker verifies the
  order. F1. Second ORCID line (Stanković) and the his / her wording go into the note.
- mangal2018a (5; header slots): symbol markers on the PDF layer (∗ and †, U+2217 as in both layers); block ∗ unit
  Centre for Microsystems Technology, org imec with more_orgs Ghent University ("imec and Ghent University" as
  printed), Ghent, BE; block † imec, Heverlee, BE. Missinne and Van Steenberge ∗, Van Campenhout and Snyder †,
  Mangal both. MA1 (no more_orgs) also passes but drops a printed organization; the recorded form follows the
  contract (two orgs joined by "and"). ok.
- okawachi2020 (7): four blocks; Columbia University x2 (Department of Applied Physics and Applied Mathematics;
  Department of Electrical Engineering), New York, US; Harvard University, School of Engineering and Applied
  Sciences, Cambridge, US; Linköping University, Department of Physics, Chemistry and Biology, Linköping, SE. Gaeta
  1, 2, 4. ok.
- xiang2018a (5): UC campus Santa Barbara, Morton Photonics West Friendship US, Johns Hopkins University Baltimore
  with no country printed (probe XI1 country US: 2 errors). Jacob Khurgin auto-matched to Jacob B. Khurgin. ok.
- kageyama2011 (10): blocks printed with a period after the marker; 1 QD Laser, Inc., Kawasaki (ward before),
  JP; 2 Fujitsu Laboratories Ltd., Atsugi, JP; 3 "the University of Tokyo", unit Institute for Nano Quantum
  Information Electronics, no place printed (probe KA1 Tokyo / JP: 2 errors); 4 the University of Tokyo, Institute
  of Industrial Science, Tokyo, JP. Markers verified for all 10 (Yamamoto 1, 2, 3; Arakawa 3, 4). ok.

## Fixes

- F1 mitchell2020: record the 8 missing printed authors and their per-author blocks. In headers.yaml, after

      - {marker: "G5", basis: per_author, org: "University of Southampton", unit: "Optoelectronics Research Centre", locality: "Southampton", country: "GB"}

  insert

      - {marker: "G6", basis: per_author, org: "University of Southampton", unit: "Optoelectronics Research Centre", locality: "Southampton", country: "GB"}
      - {marker: "G7", basis: per_author, org: "University of Southampton", unit: "Optoelectronics Research Centre", locality: "Southampton", country: "GB"}
      - {marker: "G8", basis: per_author, org: "University of Southampton", unit: "Optoelectronics Research Centre", locality: "Southampton", country: "GB"}
      - {marker: "G9", basis: per_author, org: "Finetech GmbH & Co", locality: "Berlin", country: "DE"}
      - {marker: "G10", basis: per_author, org: "Finetech GmbH & Co", locality: "Berlin", country: "DE"}
      - {marker: "G11", basis: per_author, org: "University of Southampton", unit: "Optoelectronics Research Centre", locality: "Southampton", country: "GB"}
      - {marker: "G12", basis: per_author, org: "University of Southampton", unit: "Optoelectronics Research Centre", locality: "Southampton", country: "GB"}
      - {marker: "G13", basis: per_author, org: "University of Southampton", unit: "Optoelectronics Research Centre", locality: "Southampton", country: "GB"}

  after

      - {name: "James S Wilkinson", markers: ["G5"]}

  insert

      - {name: "Ke Li", markers: ["G6"]}
      - {name: "Xia Chen", markers: ["G7"]}
      - {name: "Neil P Sessions", markers: ["G8"]}
      - {name: "Christoph Daedlow", markers: ["G9"]}
      - {name: "Ralph Schachler", markers: ["G10"]}
      - {name: "Stevan Stanković", markers: ["G11"]}
      - {name: "Katarzyna M Grabska", markers: ["G12"]}
      - {name: "Graham T Reed", markers: ["G13"]}

  and in the mitchell2020 note replace

      conference layout: each author printed above his own block (per_author, D368); contact lines and an ORCID line not recorded

  with

      conference layout: each author printed above his or her own block (per_author, D368); 13 authors in three columns, read column by column (the text layers give the same order); contact lines and two ORCID lines not recorded

  Probe MI1: 0 errors; mitchell2020 slots 5 -> 13 (all `recorded`), rows +8 (11 University of Southampton, 2
  Finetech GmbH & Co); unmapped_orgs.csv gains "Finetech GmbH & Co" (DE, 2 rows; registry has org_finetech
  "Finetech": alias request).
- F2 dellmann2007 author 5: the render prints "M. Gmür"; the name of an unreadable author is not checked (D284).
  Replace

      - {name: "M. Gmtir", markers: [], unreadable: true}

  with

      - {name: "M. Gmür", markers: [], unreadable: true}

  and in the dellmann2007 note replace

      author 5 family name is OCR-garbled (Gmtir, recorded as extracted) though marker 4 is readable

  with

      author 5 family name is OCR-garbled in both text layers (Gmtir; the page render prints Gmür, recorded as printed, not checked for an unreadable author) though marker 4 is readable

  Probe DE1 / FIX: 0 errors; compare.csv dellmann2007 slot 5 header and slot name "M. Gmür" (still `no_header`); no
  row change.
- N1 (optional) dellmann2007 note: list block 3's printed values with the other unrecorded blocks. Replace

      (block 1 IBM Research GmbH, Zurich Research Laboratory, Switzerland; block 4 Varioprint AG, Heiden, Switzerland)

  with

      (block 1 IBM Research GmbH, Zurich Research Laboratory, Switzerland; block 3 INTEXYS photonics, L'Union, France on the render; block 4 Varioprint AG, Heiden, Switzerland)

  (note only; included in probe FIX).

Probe FIX (F1 + F2 + N1): 0 errors, 1 warning (vaidya2020 explicit slot); slots 159, recorded 146, no_header 13,
rows 173, papers ok 24 / partial 1, unmapped strings 5.

## Observations (no YAML change)

- O1 Missed authors: mitchell2020 stopped at the end of the first column of a three-column per-author header. The
  checker cannot catch a truncated author list on a header-slot paper (no metadata list to compare). A coordinator
  check "header-slot paper: count of printed per-author / grouped name lines vs YAML authors" or an extractor rule
  "read every column" would catch it.
- O2 Checker gap (`_locate_block`): the marker search for a `printed` block looks in the 40 characters before the
  first field without requiring them to lie after the author line end (`pos`), so the last author's own marker can
  stand in for a lost block marker (dellmann2007: Offrein's "1" before "IBM Research GmbH"; DE5 / DE9 pass). The
  extractor's unreadable form for Lamprecht and Offrein is correct; do not adopt DE5 / DE9.
- O3 dellmann2007 block 4 (Varioprint AG, Heiden, CH) verifies but no readable author carries it; DE2 (block
  recorded, Gmür unreadable with marker 4) passes with no rows. Contract form "not recorded, noted" kept.
- O4 Unmapped org strings (4 as written, 5 after F1): "Corecom—Consorzio Ricerche Elaborazione Commutazione Ottica
  Milano" (IT), "Hamamatsu Photonics K.K." (unit Central Research Laboratory; registry org_hamamatsu_photonics, alias
  request), "IBM Italy" (unit EMEA Packaging Development), "NorthCap University"; after F1 "Finetech GmbH & Co"
  (registry org_finetech "Finetech", alias request).
- O5 Author-list correction candidate (D412): tombez2017 list #2 "Eric Zhang" (printed E. J. Zhang).
- O6 Countries empty where none is printed: dimitropoulos2004, chung2017a, georgas2011, huang2021, xiang2018a block
  3, shimizu2011 block 1, kageyama2011 block 3 (all verified: probes XI1, SH1, KA1 fail with a country).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 1 warning; derived files byte-identical | batch as written |
| FIX | F1 + F2 + N1 | 0 errors | slots 151 -> 159, rows 165 -> 173 |
| MI1 | mitchell2020 13 authors, G6-G13 | 0 errors | F1 |
| MI2 | mitchell2020 Ke Li / Xia Chen swapped | 4 errors | per-author order verified |
| DE1 | dellmann2007 "M. Gmür" unreadable | 0 errors | F2 |
| DE2 | + block 4, Gmür unreadable carrying 4 | 0 errors | possible, no rows (O3) |
| DE3 | "M. Gmtir" readable, block 4 | 0 errors | OCR name into a row; not adopted |
| DE4 | "M. Gmür" readable, block 4 | 2 errors | name not in either layer |
| DE5 / DE9 | block 1 printed, Lamprecht (and Offrein) readable | 0 errors | false anchor on Offrein's marker (O2) |
| DE5pdf | block 1 basis pdf | 1 error | pdf basis rejected for lit |
| DE6 | block 3 "INTEXYS photonics", Hamelin readable | 2 errors | org not in the text layers |
| DE7 | block 3 "1NTEXYS photonics", Hamelin readable | 0 errors | OCR org into rows; not adopted |
| DE8 | block 3 OCR form, Hamelin unreadable | 0 errors | possible, no rows |
| SH1 | shimizu2011 block 1 Tsukuba / JP | 2 errors | block 1 prints no place |
| KA1 | kageyama2011 block 3 Tokyo / JP | 2 errors | block 3 prints no place |
| XI1 | xiang2018a block 3 country US | 2 errors | no country printed |
| TO1 | tombez2017 E. J. Zhang without slot | 1 error | slot required; 0 is the D369 rule |
| TO2 | tombez2017 slot 2 | 0 errors | D369 not enforced on explicit slots |
| VA1 | vaidya2020 without slot 1 | 2 errors | explicit slot required |
| MA1 | mangal2018a without more_orgs | 0 errors | drops a printed org; recorded form kept |

## Verdict

NO-GO as written, GO after F1 and F2 (N1 optional). F1 is a real gap: mitchell2020 prints 13 authors and the YAML
records 5 (first column only), so 8 slots and 8 verified rows are missing; the fix passes the checker with 0 errors.
F2 replaces the OCR name "Gmtir" with the printed "Gmür" for an unreadable author (no row change). Every other
extractor call in the brief holds: dellmann2007 kept partial with only the IBM Italy block (block 1 marker lost,
block 3 org garbled, author 5 name garbled in both text layers; the passing alternatives DE5 / DE9 rest on a
checker gap and DE3 / DE7 would put OCR text into rows); vaidya2020 slot 1; tombez2017 slot 0 +
`author_list_differs`; mangal2018a symbol markers with Ghent University in more_orgs; shimizu2011 PECST and
kageyama2011 block 3 with no place; 4 unmapped org strings. No street, building, postal code, P.O. box or e-mail text
anywhere, notes included.
