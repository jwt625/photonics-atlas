---
title: Fresh-context audit of the lit author-affiliation batch lit_h121 (25 papers)
date: 2026-12-12
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders and probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h121/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011 D285, D287, D301, D352, D366, D380, D466, D522, D742, D916, D1055; format from the lit_h119 / lit_h118 audits
verdict: GO after F1 (shi2025a block locator p.1 footnote, 21 rows) and F2 (nagata2007 note); N1 optional (masood2012 note wording); 160 slots audited, 160 recorded; 207 rows; 0 wrong rows; 0 privacy findings
---

# Lit header batch audit: lit_h121 (2026-12-12)

## Scope

Batch lit_h121: 25 papers (24 ok, 0 partial, 1 unreadable: masood2012; 11 `slots_from_header`: scarani2009,
burr2010, johnson2001a, nagata2007, masood2012, soller2005, malik2013b, povinelli2005a, ye2008, sauvan2005,
sakamaki2007). 160 slots in compare.csv (all `recorded`), 160 YAML author entries, 51 blocks, 207 rows in
header_rows.csv (one row per org of a block). Restricted corpus: this record names only authors, orgs, units, cities
and countries; no contact, street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h121 --corpus lit --codes <id>`
  with and without `--pdf` (50 dumps, scratchpad `h121_audit/show/`). Page 1 of masood2012, nagata2007 and burr2010
  rendered with pdftoppm at 150 dpi (scratchpad `h121_audit/render/`) and read at full resolution (header and
  footnote areas).
- Per slot: printed name vs the author line and the `show` author list (or the printed order for the 11 header-slot
  papers, read by hand: the checker does not compare order or completeness of header-slot papers); markers in both
  layers; block fields (org, more_orgs, unit chain, campus, skip_between, city, country); role; locator; note. Contact
  markers of govdeli2024 (4, 5) confirmed on the contact lines by their first character only; lodahl2015, lukin2020,
  burr2010 (a) footnotes are contact lines (render / layer).
- Precedents grepped in committed batches: C2N blocks (19 earlier blocks; the only other university-first print,
  Université de Paris + C2N, is recorded university first); JILA (none earlier); Naval Research Laboratory (6
  earlier blocks; frantz2006 prints a Code after the org, not recorded); Caltech mail code in `skip_between`
  (yariv2007 D916, kimble2008 D1055); foot-of-page-1 printed blocks (19 of 22 earlier carry `locator: "p.1
  footnote"`, D522 F1 form).
- masood2012: pymupdf (checker and show) loses the right part of every header line; `pdftotext` (poppler) on the
  same file reads the whole header; turning off pymupdf's mediabox clip does not restore it.
- Address / contact scan of headers.yaml and every derived file (3+-digit tokens, contact sign, URL, street / road /
  avenue / box / P.O. / zip / fax / room / suite / building / mail / phone, and the printed street, site and ward
  words of the 25 headers). Hits: years and decision ids; type words in notes ("street address", "postal box",
  "building number", "mail code"); "Telephone" inside the NTT unit name; the ward name Bunkyo-ku in the ye2008 note
  (district before the city goes to the note, D366); the Caltech mail code only in the ye2008 `skip_between` of
  headers.yaml (D742 / D916 form; in no derived file); "Code 5613" as the spott2016 block-2 unit (5 rows, see O2). No
  street, building, postal code, P.O. box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h121_audit/tools/probe.py`, string replacements on a copy, scratch `LIT_BASE`, `RunLog`
  to `h121_audit/logs/`). BASE: 0 errors, 1 warning (gehl2017a explicit slot); header_rows.csv, compare.csv,
  unmapped_orgs.csv and check_stamp.txt byte-identical to the batch; check_stamp matches headers.yaml (sha256
  0c8af5569546...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41. md5 of every batch file
  identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h121 | 25 / 25 | 160 | 160 recorded | 0 (masood2012: 8 printed authors, no slots, unreadable) | 0 | 21 rows locator (F1), 2 notes (F2, N1) | 0 |

- Papers ok 24, partial 0, unreadable 1 (masood2012).
- Rows: primary 193, additional 14, present address 0; basis printed 143, single 60, prose 4; grade A 207; locator
  `p.1 header` 203, `p.1 footnote` 4 (after F1: 182 / 25); org match name 125, alias 49, unmapped 33 (11 strings).
- compare.csv: 160 `recorded`, 0 `no_header`, `order_differs` false on all.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (160) | 160 | 0 | 0 | 0 |
| markers (incl. dropped) | 160 | 0 | 0 | 0 |
| header position / order | 24 papers | 0 | 0 | 0 |
| blocks (org / more_orgs / unit / campus / skip_between / locality / country) (51 blocks) | 51 | 0 | 0 | 0 |
| roles (207 rows) | 207 | 0 | 0 | 0 |
| locators (51 blocks) | 50 | 0 | 1 (shi2025a, F1) | 0 |
| notes (25) | 23 | 0 | 2 (nagata2007 F2, masood2012 N1) | 0 |

## Findings per paper

- lodahl2015 (3): single unmarked block University of Copenhagen, unit Niels Bohr Institute, Copenhagen, DK;
  asterisk on Lodahl points to the contact line. ok.
- scarani2009 (6; header slots): blocks 1-9 as printed (block 1 two NUS units as one chain; block 3 Pavia with the
  Italian department name; block 4 UCCI.IT, Rovagnate, province abbreviation not recorded; block 5 ULB with the
  Ecole Polytechnique in the unit chain; block 8 Max Planck Research Group chain under Erlangen-Nuremberg; block 9
  Austrian Research Centers GmbH ARC, Vienna). Markers 1,2 / 3,4 / 5 / 6 / 7,8 / 9 in both layers. ok.
- burr2010 (13; header slots): IBM Almaden Research Center, San Jose (state, no country) and IBM T.J. Watson
  Research Center, Yorktown Heights (state abbreviation, no country): country empty on both (probe BU1 country US: 2
  errors). Marker a on Burr: the render prints one footnote, a contact line (no letter printed on it). Author order as
  printed. ok.
- johnson2001a (9; header slots): single block OmniGuide Communications, Cambridge, state only, country empty. ok.
- nagata2007 (5; header slots): blocks 1-4 as printed (block 2 Japan Science and Technology Agency with the district
  before and the prefecture after Kawaguchi-shi, note; blocks 3 and 4 two University of Bristol units). The render
  shows no asterisk after any author name; only the footnote starts with one: the note's "asterisk marks the
  corresponding author" is not what is printed (F2). ok after F2.
- masood2012 (8 printed authors; header slots; unreadable): the render prints a complete header (author line, block
  1 with the INTEC group chain and Ghent University - imec, block 2 imec vzw, Leuven); both checker layers (text.md
  and the pymupdf PDF layer) end every header line at one horizontal position, so no author name after the third
  initial and no block field past the first words is in a searchable layer: unreadable is the only passing status.
  Author grouping in the note matches the render (1: Masood, Van Thourhout, Bogaerts; 2: Pantouvaki, Goossens,
  Lepage, Verheyen, Absil). Note wording: the cut falls inside the first unit and inside the org name "imec vzw",
  and block 1 prints the group before the university (N1). Poppler reads the whole header (O1).
- lukin2020 (3): single block Stanford University, unit E. L. Ginzton Laboratory, Stanford, US; list name "Jelena
  Vuckovic A" auto-matched. ok.
- soller2005 (4; header slots): single block Luna Technologies Incorporated, Blacksburg, state only, country empty.
  ok.
- gehl2017a (10): capitals; single block Sandia National Laboratories, unit Applied Photonic Microsystems,
  Albuquerque, US. DOUG TROTTER vs list "Douglas C. Trotter": nickname, initials agree (D287 class of Drew / Andrew);
  probe GE1 without slot: 2 errors, the explicit slot 3 is required. ok.
- malik2013b (6; header slots): blocks 1-5 as printed (Ghent University-imec as one printed org; block 2 no city,
  locality empty, BE; block 3 COBRA under Eindhoven University of Technology; block 4 imec, Leuven; block 5 KU Leuven
  institute). Markers 1,2 / 1,2,3 / 4,5 / 4 / 4 / 1,2,3. ok.
- govdeli2024 (8): capitals; blocks 1-3 as printed (Toronto with the province not recorded; Advanced Micro Foundry,
  Singapore); 4 and 5 are contact lines (dropped, confirmed). "ALPEREN GOVDELI" auto-matched to "Alperen Gövdeli". ok.
- zhang2023l (5): capitals; single block Shanghai University with the two laboratories as one unit chain, Shanghai,
  CN. ok.
- spott2016 (13): blocks 1 and 3 org University of California / University of Wisconsin with campus Santa Barbara /
  Madison (D301); block 2 prints "Code 5613" before Naval Research Laboratory, Washington (DC), US. Recording the code
  as unit is the only passing form: probe SP1 (no unit) 2 errors (block must start with unit or org), SP2 (unit
  truncated) 2 errors; `skip_between` needs a unit before it. The code is an organizational designation, not a
  street, building, postal or box number (O2). Markers verified (probe SP3 Bowers 3: 2 errors). ok.
- srinivasan2020b (3): single block printed with "(1)" (D285), Hewlett Packard Enterprise, San Jose, US. ok.
- povinelli2005a (3; header slots): single block Massachusetts Institute of Technology with the department and
  center as one unit, Cambridge, state only, country empty. ok.
- shi2025a (21): Nature; block 1 Meta Platforms, Inc., unit Reality Labs Research, Redmond, US printed at the foot of
  page 1 together with the equal-contribution note (2, authors 1-3, dropped) and the contact line. The block carries
  the default `p.1 header` locator; earlier foot-of-page-1 printed blocks use `p.1 footnote` (19 of 22; lit_h27 D522
  F1). Probe SH1: 0 errors (F1). ok after F1.
- benedikovic2020a (15): block 1 printed university first, then CNRS, then C2N: org Université Paris-Saclay with CNRS
  and Centre de Nanosciences et de Nanotechnologies in `more_orgs` (all three map by name). The C2N-first form of
  19 earlier blocks fails here (probe BE1: 2 errors, the block must start with its first printed field), so the
  recorded order is required. Block 2 University Grenoble Alpes with CEA (unit LETI, Grenoble, FR) as a structured
  `more_orgs`; block 3 STMicroelectronics, Silicon Technology Development, Crolles. ok.
- nair2008 (8): blocks 1-3 as printed (Manchester Centre for Mesoscience & Nanotechnology unit; Graphene Industries
  Ltd, Manchester; University of Minho, Department of Physics, Braga). ok.
- zhang2016c (4): capitals; single block University of California, campus Santa Barbara, Department of Electrical &
  Computer Engineering, US. ok.
- ye2008 (3; header slots): block 1 JILA with NIST and the University of Colorado in `more_orgs` (D466 joint-unit
  form), Boulder, US; block 2 Caltech, unit Norman Bridge Laboratory of Physics, with the mail code in
  `skip_between` (D742 / D916 / D1055 form; probe YE1 without it: 2 errors), Pasadena, US; block 3 The University of
  Tokyo, department and school chain, Tokyo, JP (ward in the note). Each block is followed by a contact line. The
  University of Colorado row stays unmapped (no campus field in `more_orgs`, O4). ok.
- yang2016 (4): capitals; daggers (equal contribution) and asterisk need no entry; single block Caltech, T. J. Watson
  Laboratory of Applied Physics, Pasadena, US. ok.
- pendry2006 (3): author line and blocks follow the first body column in both layers; Imperial College London,
  Department of Physics, The Blackett Laboratory, London, GB; Duke University, Department of Electrical and Computer
  Engineering, Durham, US (box and state not recorded). ok.
- barclay2005 (3): single block Caltech, Department of Applied Physics, Pasadena, US; list forms "Kartik A.
  Srinivasan", "Oskar J. Painter" auto-matched. ok.
- sauvan2005 (4; header slots): single block Laboratoire Charles Fabry de l'Institut d'Optique with Université Paris
  Sud and the CNRS in `more_orgs`, Orsay (postal designation dropped, D366), FR; building number not recorded. ok.
- sakamaki2007 (4; header slots): "The authors are with" statement: P1 NTT Corporation, unit Nippon Telegraph and
  Telephone (NTT) Photonics Laboratories, Atsugi, JP, `p.1 footnote`; membership designations ignored. ok.

## Fixes

- F1 shi2025a: the block is printed at the foot of page 1 (D522 F1 form). In headers.yaml replace

      unit: "Reality Labs Research", locality: "Redmond", country: "US"}

  with

      unit: "Reality Labs Research", locality: "Redmond", country: "US", locator: "p.1 footnote"}

  21 rows `p.1 header` -> `p.1 footnote`; no other change.
- F2 nagata2007 note: no author name carries the asterisk. Replace

      arXiv preprint; asterisk marks the corresponding author; block 2

  with

      arXiv preprint; an asterisk footnote prints a contact line, but no author name carries the asterisk (page render); block 2

- N1 (optional) masood2012 note: replace

      (author line after the third author's initial, block 1 after its first unit, block 2 after the org)

  with

      (author line after the third author's initial, block 1 inside its first unit, block 2 inside the org name)

  and replace

      Printed on the page render (not recorded): 1 Ghent University - imec, Photonics Research Group (INTEC), Department of Information Technology,

  with

      Printed on the page render (not recorded): 1 Photonics Research Group (INTEC), Ghent University - imec, Department of Information Technology,

Probe FIX (F1 + F2 + N1): 0 errors, 1 warning (gehl2017a explicit slot); header_rows.csv differs only in the 21
shi2025a locators; compare.csv and unmapped_orgs.csv byte-identical.

## Observations (no YAML change)

- O1 masood2012 re-record candidate: poppler (`pdftotext`) reads the full header from the local PDF while pymupdf
  (checker, `show --pdf`) and text.md lose the right part of each line (not the mediabox clip). A poppler fallback
  layer would let the 8 authors and 2 blocks be recorded.
- O2 spott2016 "Code 5613" is stored as a unit (5 rows). It is printed as the block's first field, so no other
  passing form exists; earlier numeric designations between unit and org (papp2014 division number, Caltech mail
  codes) stay in `skip_between` and are never stored. Owner list with the D742 sentinel question: whether a
  code-only first field may be skipped (a printed-block `skip_prefix`).
- O3 Checker gaps seen in probes: nagata2007 last author Takeuchi with markers ["1"] instead of ["1", "2"] passes
  (NA1, 0 errors; the same change on Okamoto, not last, fails: NA2), the last-author marker window again;
  sauvan2005 with the CNRS left out of `more_orgs` passes (SA1, 0 errors), `more_orgs` completeness is not checked.
  Author order / completeness of the 11 header-slot papers checked by reading only.
- O4 Org round strings (11): IBM Almaden Research Center (7 rows, country empty), OmniGuide Communications, Luna
  Technologies Incorporated, Laboratoire Charles Fabry de l'Institut d'Optique, JILA, University of Colorado (Boulder;
  in `more_orgs`, so no campus), Graphene Industries Ltd, University of Minho, University of Waterloo, UCCI.IT,
  Austrian Research Centers GmbH ARC.
- O5 `show` masking: the sakamaki2007 contact line is split across two lines and the mask leaves the domain fragment
  on the second line visible in the `show` output (not in any batch file).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 1 warning; derived files byte-identical | batch as written |
| FIX | F1 + F2 + N1 | 0 errors, 1 warning | only shi2025a locators change |
| SH1 | shi2025a locator p.1 footnote | 0 errors | F1 |
| GE1 | gehl2017a DOUG TROTTER without slot | 2 errors | explicit slot required |
| SP1 | spott2016 block 2 without unit | 2 errors | code must be the unit |
| SP2 | spott2016 block 2 unit "Code" | 2 errors | whole printed field required |
| SP3 | spott2016 Bowers marker 3 | 2 errors | markers verified |
| YE1 | ye2008 without skip_between | 2 errors | mail code gap must be declared |
| BE1 | benedikovic2020a C2N first | 2 errors | university-first order required |
| BU1 | burr2010 block 2 country US | 2 errors | country empty required |
| NA1 | nagata2007 Takeuchi ["1"] | 0 errors | last-author marker gap (O3) |
| NA2 | nagata2007 Okamoto ["1"] | 2 errors | markers verified for non-last authors |
| NA3 | nagata2007 Takeuchi ["2"] | 2 errors | first marker verified |
| SA1 | sauvan2005 more_orgs without CNRS | 0 errors | more_orgs completeness unchecked (O3) |

## Verdict

GO after F1 (shi2025a block locator `p.1 footnote`) and F2 (nagata2007 note); N1 optional (masood2012 note wording).
The extractor's calls hold: masood2012 unreadable (the render prints the full header, but both checker layers cut
every header line, so nothing can be verified; values and grouping in the note match the render); benedikovic2020a
university-first block with CNRS and C2N in `more_orgs` (the only passing order); ye2008 JILA with NIST and the
University of Colorado in `more_orgs` and the Caltech mail code in `skip_between`; spott2016 unit "Code 5613" (the
only passing form, O2); the five state-only blocks (burr2010 x2, johnson2001a, soller2005, povinelli2005a) with
country empty; gehl2017a DOUG TROTTER explicit slot 3; dropped contact markers (burr2010 a, govdeli2024 4 and 5) and
equal-contribution markers (shi2025a 2). No street, building, postal code, P.O. box or e-mail text anywhere, notes
included.
