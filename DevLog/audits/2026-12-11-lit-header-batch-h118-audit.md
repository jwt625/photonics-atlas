---
title: Fresh-context audit of the lit author-affiliation batch lit_h118 (26 papers)
date: 2026-12-11
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, page renders and probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h118/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011 D285, D287, D301, D352, D354, D361, D366, D368, D369, D742, D1055; format from the lit_h114 audit
verdict: GO after F1-F3 (note wording only; no row changes); 149 slots audited, 143 recorded, 6 no_header (correct); 193 rows; 0 wrong blocks; 3 imprecise notes; 0 privacy findings
---

# Lit header batch audit: lit_h118 (2026-12-11)

## Scope

Batch lit_h118: 26 papers (22 ok, 3 partial dainesi2000 / ladouceur1995 / aoki2006, 1 unreadable mustieles1993;
10 `slots_from_header`: takagi1992, sharma2020, chaisakul2014, mustieles1993, ladouceur1995, tang2002, gao2021b,
yariv2002, orieux2016, aoki2006). 149 slots in compare.csv, 193 rows in header_rows.csv, plus 3 printed mustieles1993
authors without slots (unreadable paper, `authors: []`). Restricted corpus: this record names only authors, orgs,
units, cities and countries; no contact, street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h118 --corpus lit --codes <id>`
  with and without `--pdf` (52 dumps, scratchpad `h118_audit/show/`), plus `--pages 5` for todaro2021 and
  `--pages 11` for aoki2006. Page 1 of mustieles1993, ladouceur1995, takagi1992 and dainesi2000 rendered with
  pdftoppm (scratchpad `h118_audit/render/`) and the footnote areas read on the render.
- Per slot: printed name vs the author line and the `show` author list (or the header order for the header-slot
  papers); markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role; locator;
  note.
- Committed batches grepped for each form question: University of Colorado campus Boulder (20+ earlier blocks);
  EPFL / Swiss Federal Institute of Technology forms (lit_h72 pfeiffer2018a, lit_h104 plain "Swiss Federal Institute
  of Technology", unmapped; no earlier "EPFL, Swiss Federal Institute of Technology"); Tianjin "Key Laboratory of
  Opto-electronic Information Technology, Ministry of Education" as org (3 earlier blocks); LTCI + CNRS / Telecom
  ParisTech more_orgs (1 earlier); HKUST locality Hong Kong / HK (13 earlier); NTT Device Technology Labs as unit of
  NTT Corporation (30+ earlier); single-author "The author is with" as `single` with footnote locator (lit_h64
  dong2016, haus1998 and 9 others); Caltech mail code in `skip_between` (kimble2008, D742 / D1055 ruling).
- Contact markers of dong2022 (6-9) confirmed on the four contact lines by their first character only.
- Address / contact scan of headers.yaml and every derived file (2+-digit tokens, contact sign, mail, URL, street /
  road / avenue / allee / strasse / route / square / building / batiment / campus / box / P.O. / zip / tel / fax /
  room / suite / cedex, and the printed street, district and prefecture words of the 26 headers). Hits: years, decision
  ids and source ids; marker "10"; the type words "street address(es)", "postal box", "campus mail code", "building
  designation", "campus site"; the D301 campus fields; "Neuchatel" (tel); the aoki2006 block G1 `skip_between` value
  (Caltech mail code, kimble2008 form, D742 / D1055: verified, kept only in headers.yaml; absent from every derived
  file). No street, building, postal code, P.O. box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h118_audit/tools/probe.py` + `run.sh`, one string replacement per variant, scratch
  `LIT_BASE`, `RunLog` to `h118_audit/logs/`). BASE: 0 errors, 2 warnings (the two explicit slots); header_rows.csv,
  compare.csv, unmapped_orgs.csv and check_stamp.txt byte-identical to the batch; check_stamp matches headers.yaml
  (sha256 a981d7b3...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41. md5 of every batch file
  identical before and after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h118 | 26 / 26 | 149 (+3 unslotted, mustieles1993) | 143 | 6 no_header (dainesi2000 #10; ladouceur1995 #2; aoki2006 #1, #4, #5, #7) | 0 | 3 notes (F1-F3) | 0 |

- Papers ok 22, partial 3 (dainesi2000, ladouceur1995, aoki2006), unreadable 1 (mustieles1993).
- Rows: primary 159, additional 30, present address 4; basis printed 136, single 34, prose 19, grouped 4; grade A
  193; locator `p.1 header` 171, `p.1 footnote` 20, `p.5 affiliations` 2; org match name 147, alias 12, alias
  without parenthetical 4, ror without parenthetical 4, unmapped 26 (15 strings).
- compare.csv: 143 `recorded`, 6 `no_header`, `order_differs` false on all, present_address true on 4.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (149) | 149 | 0 | 0 | 0 |
| markers (incl. dropped) | 149 | 0 | 0 | 0 |
| header position / order | 26 papers | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (71 blocks) | 71 | 0 | 0 | 0 |
| roles (193 rows) | 193 | 0 | 0 | 0 |
| locators (71 blocks) | 71 | 0 | 0 | 0 |
| notes (26) | 23 | 0 | 3 (dainesi2000 F1, xu2019e F2, mustieles1993 F3) | 0 |

## Findings per paper

- todaro2021 (10): markers 1-4 plus symbol marks in both layers (Todaro 1, 2, asterisk; McCormick 1, 2, dagger;
  Slichter 1, double dagger = contact line, symbol ignored). Blocks 1-4 as printed (NIST Time and Frequency Division /
  Applied Physics Division, Boulder; University of Colorado + campus Boulder, Department of Physics, the D301 form of
  20+ earlier blocks; University of Oregon, Eugene). Page 5 prints "Current address:" footnotes: asterisk = Research
  Laboratory for Electronics, Massachusetts Institute for Technology, Cambridge, USA; dagger = Department of Physics,
  University of Washington, Seattle, USA; both misprints kept as printed, `role: present_address`,
  `p.5 affiliations`. "S. L. Todaro" explicit slot 1 = Susanna Todaro (distinctive family name, missing middle
  initial, D369 / D287; probe T1 without it: 2 errors). Probe T3 (MIT spelled correctly): 2 errors, so the misprint
  is required as printed; T2 (asterisk block as affiliation): 2 errors (cue verified); T4 (Todaro without asterisk):
  1 error. Unmapped "Massachusetts Institute for Technology" goes to the org round (alias to org_mit). ok.
- takagi1992 (3; header slots): one "The authors are with" statement, NTT Opto-electronics Laboratories, Tokai, JP;
  render confirms the footnote; in both text layers the publisher log line falls between the prefecture and the
  postal code / "Japan" line (note accurate). Probe TK2 (country CN): 2 errors, so JP is verified across the log line;
  TK1 (country empty) passes, as empty is never checked. Maps by alias to org_ntt. ok.
- sharma2020 (7; header slots): capitals, markers on the following line, both layers agree (Sharma 1, 2; Wang 1;
  Kaushik 2; Cheng 3, 5, 6; Roshan Kumar 4; Zhao Wei 4; Li 1). Blocks 1-6 as printed; block 4 unit "Department of
  Electronics and Information Technology, Miami College" of Henan University, Kaifeng; block 6 key laboratory with the
  ministry as one org (3 earlier Tianjin blocks in this form). ok.
- zadka2018 (6): blocks Columbia University, Department of Electrical Engineering, New York; Cornell University,
  School of Electrical and Computer Engineering, Ithaca; markers verified. ok.
- dainesi2000 (10; partial): five footnote statements, render read. P1 "are with the EPFL, Swiss Federal Institute
  of Technology, Laboratoire de Métrologie, Lausanne, Switzerland" (Dainesi, Küng, Robert); P2 / P3 Chabloz "was
  with EPFL ..., Institut de Microsystèmes, Lausanne, Switzerland" + "He is now with Mitsubishi Electric Corporation,
  Advanced Technology R&D Center, Microsensors Group, Japan" (no city, present address); P4 / P5 Lagos "was with the
  EPFL ..., Institut de Microsystèmes." (no place) + "He is now with the CSEM, Centre Suisse d'Electronique et de
  Microtechnique, ... Neuchatel, Switzerland" (street not recorded); P6 Flückiger, Renaud (Centre de
  Microtechnologie); P7 Ionescu, Fazan, Declerq (Laboratoire d'Électronique Générale). All fields as printed.
  - Org "EPFL, Swiss Federal Institute of Technology": probes D3 (org without the acronym) and D4 (org "EPFL" with
    the unit) fail 4 errors each: the block must start at the printed acronym, and org "EPFL" leaves the English name
    (more than 10 characters) between org and unit, beyond the checker's unit-org gap (`[a-z]{0,10}`,
    `_window_checks`). D5 (org "EPFL", unit dropped) passes but discards the printed unit. The recorded form is the
    only passing form that keeps every printed field; unmapped (9 rows), org-round alias candidate to org_epfl.
  - Ph. Robert (#10) unreadable: probe D1 (readable): the P1 check reports "author 'Ph. Robert' is not named in the
    statement subject" in both layers; D6 ("P. Robert") fails the same way. Checker gap (new): `_subject`
    (scripts/ofc_headers.py line 1368) splits the subject into names with `(?<=[A-Za-z]{2})\.\s`, meant for a period
    after a full family name ("F. Ferraro. Y. Ban"); a two-letter given-name abbreviation ("Ph.", likewise "Th.",
    "Ch.", "Wm.") also matches, so "Ph. Robert" becomes the candidates "Ph" and "Robert", neither compatible with the
    author. Not a sentence-boundary problem: `PROSE_CUT_RE` does not cut there. Flückiger and Renaud are unaffected
    because the footnote prints them as "P.". A fix must keep two-letter family names ("Wu. Y. Li") splitting, for
    example by exempting a capitalized two-letter token directly followed by a capitalized family name that matches
    an author. Unreadable with P1 kept is the correct handling.
  - Ph. Flückiger explicit slot 5 (list "Philippe Flückiger", D287 / D369 name part; probe D2 without it: 2 errors).
  - Roles verified (D7 P3 as affiliation: 2 errors); P4 empty place verified (D8 Lausanne / CH: 4 errors).
  - Note: the footnote prints "P. Flückiger" with the umlaut in both layers and on the render; the note writes
    "P. Fluckiger": imprecise (F1).
- xu2019e (4): one unmarked block, Shanghai Jiao Tong University, unit chain as printed (three institutes /
  laboratories, then the Department of Electronic Engineering), Shanghai, CN. The note says "four centres and
  laboratories before the department": imprecise (F2).
- komljenovic2018a (2): single block, University of California + campus Santa Barbara, Department of Electrical and
  Computer Engineering. ok.
- aihara2019 (7): single block NTT Corporation, unit NTT Device Technology Labs, locality Atsugi-shi as printed (D366),
  JP; street, prefecture and postal code absent. ok.
- kohno2019 (6): single block The University of Tokyo, School of Engineering, Tokyo, JP (ward not recorded). ok.
- ctyroky2018 (10): 10 names and markers match both layers. Blocks: Institute of Photonics and Electronics (CAS
  acronym after it, parent not copied), Prague, CZ; Universidad de Málaga, Dpto. de Ingeniería Comunicaciones, ETSI
  Telecomunicación (campus site not recorded), Málaga, ES; Czech Technical University in Prague with the faculty /
  department chain printed before it, Prague (district number not recorded); University of Žilina, faculty /
  department chain printed after it (lower-case "multimedia" as printed), Žilina, SK; National Research Council
  Canada, Ottawa, CA. ok.
- nedeljkovic2017 (10): blocks Southampton (county after city noted), NTU Singapore unit chain, SG; Belgrade, RS;
  Littlejohns 1, 2; Mashanovich 1, 3. ok.
- wang2018h (6): markers 1-3; 4 = "Contributed equally" (dropped on Wang and Xie; probe W1 without it: 2 errors);
  Ghent University-IMEC kept joined (D426), locality Gent as printed. ok.
- wu2020d (2): single block, HKUST, unit chain, locality Hong Kong, HK (Hong Kong SAR, China; 13 earlier blocks). ok.
- nagai2018 (2): single block printed with marker 1 (D285), Tohoku University, Department of Finemechanics, Sendai. ok.
- chaisakul2014 (9; header slots): blocks at the foot of page 1. Block 1 Institut d'Electronique Fondamentale with
  more_orgs Université Paris-Sud and CNRS (D285 / D466; UMR number and building not copied), Orsay, FR; block 2
  L-NESS, Dipartimento di Fisica "del" Politecnico di Milano (3-letter gap), campus site "Polo di Como" not recorded,
  Como, IT. Markers per author verified. ok.
- mustieles1993 (unreadable; header slots): render confirms page 1 opens with the end of the preceding letter, the
  author line F. J. Mustieles, E. Ballesteros, P. Baquero, and the single statement "The authors are with Telefónica,
  Investigación y Desarrollo, ... Madrid, Spain". Both text layers print "Telefhnica, Investigacih y Desarrollo".
  The page render allows a clean reading, but the checker verifies only the text layers: probe M1 (render spelling)
  and M3 (org "Telefónica") fail 4 errors each; M2 (OCR spelling) passes 0 errors but would store garbled text as an
  org. Unreadable with nothing recorded is correct (brinkmann1994 precedent). The note says "OCR digit and letter
  substitutions in both words": there is no digit (letter substitutions at the accented syllables), and the render
  reading for re-recording is missing: imprecise (F3).
- dong2022 (11): markers verified in both layers; 6-9 = four contact lines (dropped, confirmed by first character;
  probe DO1 without Gilbert's 7: 2 errors); two MITRE blocks (Bedford, Princeton); MIT, Research Laboratory of
  Electronics; Sandia (postal box before the city, not recorded), Albuquerque; Brookhaven, Upton. ok.
- ladouceur1995 (2; header slots; partial): render reads "P. Labeye is with the Département Optronique, Matériaux et
  Dispositifs pour l'Optronique, CENG/DOPT, Grenoble ..., France"; both text layers print "D6partement",
  "Mat6riaux", "I'Optronique", "CENGIDOPT" (note accurate). Probe L1 (Labeye readable with the OCR block) fails only
  on the partial status, so the checker would accept the OCR strings: `unreadable: true` is what keeps them out of the
  rows (D361 keeps the block so the statement is covered; L2 without P2: 2 coverage errors; L3 with the render
  spelling: 5 errors). Block P1 Australian National University, Optical Sciences Center, Canberra (territory
  abbreviation not recorded), AU. ok.
- sattari2019 (7): EPFL as printed, Lausanne; GIST, Gwangju, KR; KAIST, Daejeon, KR; University of California +
  campus Berkeley, EECS. ok.
- tang2002 (4; header slots): statement 1 Y. Z. Tang, Department of Information and Science Electronic Engineering
  (as printed), Zhejiang University, Hangzhou; statement 2 State Key Laboratories of Transducer Technology (hyphenated
  across a line), Shanghai Institute of Metallurgy, Chinese Academy of Sciences, Shanghai. Membership designation on
  Y. L. Wang ignored. ok.
- gao2021b (12; header slots): blocks 1-9 as printed; 10 = equal contribution (Gao, Zhang); dagger on Lin and
  asterisk on Cheng = contact lines (symbols ignored); Cheng 1, 2, 3, 6, 7, 8, 9 (probe G1 dropping 9: 1 error). ok.
- wang2021d (4): single block SJTU, State Key Lab ..., Department of Electronic Engineering, Shanghai. ok.
- wolf2018 (4): two University of Freiburg units (Laboratory for Optical Systems; Gisela and Erwin Sick Chair of
  Micro-Optics), each with "Department of Microsystems Engineering - IMTEK"; Fraunhofer IPM, Freiburg; markers
  verified. ok.
- yariv2002 (1; header slots): "The author is with the Department of Applied Physics, California Institute of
  Technology, Pasadena, CA ... USA": `single` with `p.1 footnote` (lit_h64 dong2016 form). Probe Y1 (prose P1):
  2 errors, the prose check reads only "authors" as naming everyone, so `single` is the only passing form. ok.
- orieux2016 (2; header slots): single block LTCI with more_orgs CNRS, Télécom ParisTech, Université Paris-Saclay
  (earlier LTCI form), Paris, FR. ok.
- aoki2006 (8; header slots; partial): two author groups above their blocks (grouped G1 / G2, D368): Norman Bridge
  Laboratory of Physics, (mail code, `skip_between`, kimble2008 form; probe A4 without it: 3 errors), California
  Institute of Technology, Pasadena; T. J. Watson Laboratory of Applied Physics, Caltech, Pasadena. The text layer
  glues letters a-d to Aoki, Bowen, Parkins, Kippenberg (the PDF layer shows them as superscripts): probes A1 (Aoki
  readable) and A5 (Kippenberg readable) fail 2 errors each in the md layer, so `unreadable: true` on #1, #4, #5, #7 is
  required (G1 gap, bolotin2008 precedent). Page 11 "Current addresses" lines print the author's initials between the
  letter and the department; probe A2 (Aoki present-address block "a" on p.11) fails 6 errors: not recordable. The
  note's values for re-recording match page 11 (Tokyo / Otago, Dunedin / Auckland / Max Planck Institute of Quantum
  Optics, Garching). Probe A3 (Vahala in G1): 3 errors, group membership verified. ok.

## Fixes

- F1 dainesi2000 note: the footnote prints the umlaut. In headers.yaml replace

      the footnote prints authors 5 and 9 as P. Fluckiger and P. Renaud (author line Ph.)

  with

      the footnote prints authors 5 and 9 as P. Flückiger and P. Renaud (author line Ph.)

  (note only; no row change).
- F2 xu2019e note: three institutes / laboratories precede the department, not four. Replace

      unit chain of four centres and laboratories before the department

  with

      unit chain of three institutes and laboratories before the department

  (note only).
- F3 mustieles1993 note: no OCR digit; give the render reading for re-recording. Replace

      garbles the organization name in both text layers (OCR digit and letter substitutions in both words of the Telefonica research-and-development company name), so the organization cannot be verified as printed; nothing recorded.

  with

      garbles the first two words of the organization name in both text layers (OCR letter substitutions at the accented syllables), so the organization cannot be verified as printed; nothing recorded. The page render prints Telefónica, Investigación y Desarrollo, Madrid, Spain (values for re-recording; the render spelling fails the check and the OCR spelling would store garbled text).

  (note only).

Probe FIX (F1 + F2 + F3): 0 errors, 2 warnings; header_rows.csv, compare.csv and unmapped_orgs.csv byte-identical to
the batch (only check_stamp.txt changes with the YAML hash).

## Observations (no YAML change)

- O1 Checker gap (new, owner list): subject name split after a two-letter given-name abbreviation ("Ph. Robert" ->
  "Ph" + "Robert", `_subject` line 1368). Re-record dainesi2000 #10 Ph. Robert (P1, EPFL Laboratoire de Métrologie,
  Lausanne, CH) once fixed.
- O2 Checker gap: text-layer-only verification leaves render-clean statements unrecordable (mustieles1993; earlier
  brinkmann1994); and an OCR-garbled block passes when its author is marked readable (probe L1, probe M2). The
  `unreadable` flag is the only guard against OCR strings in rows.
- O3 `show` masking leaves the tail of a contact domain on the line after a wrapped contact in tang2002 (display only;
  nothing reached the batch files). Owner list for the contact masker.
- O4 Org round: "EPFL, Swiss Federal Institute of Technology" (dainesi2000, 9 rows) and "Massachusetts Institute for
  Technology" (todaro2021 misprint, 1 row) are alias candidates to org_epfl / org_mit; "CSEM, Centre Suisse
  d'Electronique et de Microtechnique", Institute of Photonics and Electronics (CAS), Fraunhofer IPM, IIT Roorkee,
  Henan University, the Tianjin key laboratory, LTCI, Télécom ParisTech and Shanghai Institute of Metallurgy, CAS are
  the other unmapped strings.
- O5 Country "" is never verified (takagi1992 probe TK1), as noted in the lit_h114 audit O1.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 2 warnings; derived files byte-identical | batch as written |
| FIX | F1 + F2 + F3 | 0 errors | notes only; derived files identical |
| T1 | todaro2021 Todaro without slot | 2 errors | explicit slot required |
| T2 | todaro2021 asterisk block as affiliation | 2 errors | present-address cue verified |
| T3 | todaro2021 MIT / Laboratory of spelled correctly | 2 errors | misprint required as printed |
| T4 | todaro2021 Todaro without asterisk | 1 error | p.5 block carried |
| T5 | todaro2021 block 2 without campus | 0 errors | campus is the D301 choice |
| TK1 | takagi1992 country empty | 0 errors | empty never checked (O5) |
| TK2 | takagi1992 country CN | 2 errors | JP verified across the log line |
| D1 | dainesi2000 Ph. Robert readable | 3 errors | unreadable required (O1) |
| D2 | dainesi2000 Flückiger without slot | 2 errors | explicit slot required |
| D3 | dainesi2000 P1 org without EPFL | 4 errors | acronym starts the block |
| D4 | dainesi2000 P1 org EPFL + unit | 4 errors | unit-org gap over 10 characters |
| D5 | dainesi2000 P1 org EPFL, unit dropped | 0 errors | passes but drops the printed unit |
| D6 | dainesi2000 author "P. Robert" readable | 3 errors | same split gap |
| D7 | dainesi2000 P3 as affiliation | 2 errors | present-address cue verified |
| D8 | dainesi2000 P4 Lausanne / CH | 4 errors | P4 prints no place |
| L1 | ladouceur1995 Labeye readable (OCR block) | 1 error (status only) | unreadable keeps OCR text out of rows (O2) |
| L2 | ladouceur1995 without P2 | 2 errors | D361 coverage requires P2 |
| L3 | ladouceur1995 P2 render spelling, readable | 5 errors | render spelling not verifiable |
| M1 | mustieles1993 P1 render spelling | 4 errors | unreadable required |
| M2 | mustieles1993 P1 OCR spelling | 0 errors | would store garbled text (O2) |
| M3 | mustieles1993 P1 org Telefónica | 4 errors | same |
| A1 | aoki2006 Aoki readable | 2 errors | glued marker, unreadable required |
| A2 | aoki2006 Aoki + p.11 present-address block a | 6 errors | not recordable |
| A3 | aoki2006 Vahala in G1 | 3 errors | groups verified |
| A4 | aoki2006 block G1 without skip_between | 3 errors | mail code span required |
| A5 | aoki2006 Kippenberg readable | 2 errors | glued marker, unreadable required |
| Y1 | yariv2002 prose P1 | 2 errors | `single` required (singular subject) |
| W1 | wang2018h Wang without dropped 4 | 2 errors | equal-contribution marker verified |
| G1 | gao2021b Cheng without 9 | 1 error | block 9 carried |
| DO1 | dong2022 Gilbert without dropped 7 | 2 errors | contact marker verified |

## Verdict

GO after F1-F3 (note wording only; no row changes). Every extractor call named in the brief holds: dainesi2000 #10
Ph. Robert unreadable (new subject-split gap, O1), org "EPFL, Swiss Federal Institute of Technology" (only passing
form that keeps the unit), was-with / He-is-now-with present addresses, #5 Ph. Flückiger slot 5; ladouceur1995 #2
Labeye unreadable with block P2 in OCR strings only (D361); aoki2006 #1, #4, #5, #7 glued letters, p.11 current
addresses in the note; mustieles1993 unreadable (the render reads cleanly, but only the text layers are verifiable);
todaro2021 slot 1 Susanna Todaro, campus Boulder, MIT misprints as printed, p.5 present addresses; yariv2002 single
with footnote locator; takagi1992 JP across the log line. No street, building, postal code, P.O. box or e-mail text
anywhere, notes included (the aoki2006 mail code stays in `skip_between` only, D742 / D1055).
