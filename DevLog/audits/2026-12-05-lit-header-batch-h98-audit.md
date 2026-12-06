---
title: Fresh-context audit of the lit author-affiliation batch lit_h98 (22 papers)
date: 2026-12-05
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h98/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D416, D426, D442, D653/D659, D756, D941, D1055); D249, D285, D287, D288, D301 from DevLog-008; format from the lit_h95 audit
verdict: GO, no required fix; 175 slots audited, 172 recorded + 3 no_header (szelag2019 #7, kim2003 #2, yang2015 #8: correct partial handling, checker gaps); 0 wrong fields; 0 missed rows; 2 optional note edits (N1, N2)
---

# Lit header batch audit: lit_h98 (2026-12-05)

## Scope

Batch lit_h98: 22 papers. Numbered blocks for 7 (zhang2022j, xiao2013a, zhu2011, ibrahim2011, akca2013, atabaki2013,
xiao2013b); IEEE prose footnote statements for 13 (szelag2019, doerr2009a, halir2014a, chen2008, lamponi2011,
yang2015, kim2003, liu2009, nakamura2016, little2004, martens2014, shibata2003, lee2008a); single unmarked blocks for
2 (popovic2007, miller2012a). 175 slots in compare.csv, 16 papers `slots_from_header` (exactly the papers.csv rows
with `n_authors_meta` 0), 214 rows. Restricted corpus: this record names only authors, orgs, units, cities and
countries; no paper text is quoted, and no contact, street, building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h98 --corpus lit --codes <id> --pdf`
  (all 22; page 1 is enough for every paper, no cover pages); output in the session scratchpad `h98_audit/show/` only.
- Per slot: printed name vs the `show` author list (6 papers) or the printed header order (16 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subject names, was / is now / pronoun statements, clause blocks, coverage of
  every statement that names an author, funding and equal-contribution statements that carry no affiliation).
- Committed batches grepped for each form question: Commissariat + University Grenoble Alpes + CEA as three orgs
  (one committed block with the same structure, CEA there structured with LETI); Bell Labs as unit of Alcatel-Lucent
  / Lucent Technologies (lit_h50, h64, h82, h86, h87, h90, h93, h97); NTT laboratories as units of Nippon Telegraph and
  Telephone Corporation (lit_h55, h59, h60); III-V Lab parents not copied (D426); City University of Hong Kong unit
  "Department of Electrical Engineering & State Key Laboratory of Terahertz and Millimeter Waves" and its Dongguan /
  Shenzhen research institutes as orgs (identical committed blocks); CINTRA CNRS/NTU/THALES and National Metrology
  Centre (identical committed blocks); Bionand Center (committed as its own org in printed and clause blocks);
  Kowloon locality (20 committed blocks use "Kowloon", several later notes use Hong Kong under D366 / D659: mixed).
- All 214 rows of `header_rows.csv` read by paper: roles primary 202, additional 11, present address 1 (shibata2003
  P3); basis prose 157, printed 53, single 4; grade A 214; locators `p.1 footnote` 157, `p.1 header` 57; org match
  name 121, alias 50, ror 12, unmapped 31 (8 strings).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, tel, street,
  road, drive, avenue, rue, route, suite, room, hall, box, P.O., cedex, building, park, plaza, mall, each street /
  site token printed in this batch's blocks searched by its printed spelling and not repeated here, every 3+-digit
  token and postal-code shapes). Hits: type words in notes ("street addresses", "postal codes", "building name",
  "building code", "technology park name", "Cedex" as the dropped designation, "N.T." as the named district in
  chen2008), "Telephone" (phone), the file comment ("011", the extraction date). No street, building number, postal
  code, P.O. box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h98_audit/probes/probe.py` + `variants.py` / `runfix.py`, scratch `LIT_BASE`, `RunLog`
  redirected to `h98_audit/logs/`; 28 runs). BASE_W: 0 errors, 2 warnings (explicit slots popovic2007 #3, yang2015
  #8), derived files byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml` (sha256
  7e54717f...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41, before the extractor's check
  (2026-12-05 19:58). md5 of every batch file identical before and after the audit; no repo log written by the probes.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h98 | 22 / 22 | 175 | 172 | 3 (szelag2019 #7, kim2003 #2, yang2015 #8) | 0 | 0 slots; 2 notes (N1 yang2015, N2 zhang2022j, optional) | 0 |

- Papers ok 19, partial 3 (szelag2019, kim2003, yang2015), unreadable 0. `slots_from_header` 16;
  `author_list_differs` 0; explicit slots 2 (popovic2007 #3, yang2015 #8, both required: PO1 / YA2); dropped-marker
  entries 1 (xiao2013b #1 marker 2, contact); prose papers 13; unreadable authors 3; 8 unmapped org strings (31 rows).
- Per paper (slots / rows): szelag2019 16 / 40; zhang2022j 7 / 9; doerr2009a 6 / 6; popovic2007 3 / 3; halir2014a
  9 / 14; xiao2013a 5 / 8; zhu2011 9 / 9; chen2008 3 / 3; lamponi2011 11 / 12; ibrahim2011 14 / 14; akca2013 7 / 7;
  yang2015 8 / 11; kim2003 25 / 24; liu2009 7 / 7; nakamura2016 6 / 6; atabaki2013 4 / 4; little2004 10 / 10;
  xiao2013b 2 / 2; miller2012a 1 / 1; martens2014 7 / 8; shibata2003 10 / 11; lee2008a 5 / 5.
- Privacy findings: 0. Notes: 20 correct, 2 imprecise or incomplete (N1, N2, optional).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (175) | 175 | 0 | 0 | 0 |
| markers (172 readable authors) | 172 | 3 unreadable (checker gaps, see findings) | 0 | 0 |
| org / more_orgs (53 blocks incl. clauses) | 53 | 0 | 0 | 0 |
| unit | 53 | 0 | 0 | 0 |
| locality | 53 | 0 | 0 | 0 |
| country | 53 | 0 | 0 | 0 |
| role / locator | 53 | 0 | 0 | 0 |

## Per-paper findings

- szelag2019 (16 list slots, prose, partial): author line in full names, list partly initials; all 16 match. Statement
  1 (12 authors incl. Brianceau) Commissariat à l'Energie Atomique et aux Energie Alternatives + University Grenoble
  Alpes + CEA, Grenoble, FR (P1; the first word pair is hyphenated across a line, the printed name spells "Energie"
  without s, copied as printed); statement 2 Ghegin: same three orgs (P2) and an and-also-with clause
  STMicroelectronics, Crolles, FR (P3, clause); statement 3 Carrara / Cavalié / Franchin: Almae Technologies,
  "Marcousis" as printed, FR (P4). Author 7 Brianceau: family name hyphenated across a line break in the statement
  subject in both layers; SZ1 (readable) fails with "not named in the statement subject" in md and pdf: unreadable
  is required (D426 G1 / D756 sun2015a precedent); carrying P1 keeps the statement consistent (SZ4 without P1 also
  passes; the extractor's form is the documented one). Locality "Marcoussis" fails (SZ2): as printed is required.
  Postal designations not recorded. Note accurate. OK.
- zhang2022j (7 header slots, printed 1-3): order and markers match both layers; dagger (equal contribution) and
  asterisk ignored as symbols. Block 1 unit chain + City University of Hong Kong, Kowloon, HK (Hong Kong printed as
  the place, D249; ZH1 with CN also passes, HK is the rule); blocks 2 / 3 the Dongguan and Shenzhen research
  institutes as orgs, CN. Identical committed blocks. Note does not mention the second place Hong Kong (N2, optional).
- doerr2009a (6 header slots, prose): statements Doerr / L. Chen -> Bell Laboratories, Alcatel-Lucent, Holmdel, US;
  Rasras / Y.-K. Chen / Weiner / Earnshaw -> same, Murray Hill, US. Precedent form. OK.
- popovic2007 (3 list slots, single): one unmarked block (Research Laboratory of Electronics, MIT, Cambridge, state
  only, no country): country "" required (PO2 with US fails). Kärtner vs list Käertner: explicit slot 3 required
  (PO1 fails). OK.
- halir2014a (9 header slots, prose): statement 1 (Halir, Ortega-Moñux, Alonso-Ramos, Wangüemert-Pérez,
  Molina-Fernández) unit chain Departamento de Ingeniería de Comunicaciones, ETSI Telecomunicación, Universidad de
  Málaga, Málaga, ES, then Bionand Center for Nanomedicine and Biotechnology joined by "and the" without a second
  "with", own place Málaga, ES (a technology park name between, not recorded). Structured more_orgs is the right
  form: a clause block fails (HA1, no "with"); a plain string also passes (HA2) but loses nothing here (same place),
  the structured entry is the more exact record. Statement 2 (Schmid, Lapointe, Xu, Janz) National Research Council
  of Canada, Ottawa, CA. OK.
- xiao2013a (5 header slots, printed 1-4): markers match the PDF layer; block 1 OPTIMUS + school chain, NTU; block 2
  Institute of Microelectronics (parent printed in full with its acronym, not copied); block 3 CINTRA CNRS/NTU/THALES
  (UMI number and a building name not copied); block 4 National Metrology Centre (parent not copied); all Singapore,
  SG. Adding the parent as more_orgs also passes (XA1): parent rule decides, not the checker. OK.
- zhu2011 (9 header slots, printed): OFS Labs, Somerset, US; Bell Labs as unit of Alcatel-Lucent, Holmdel, US. OK.
- chen2008 (3 list slots, prose): "The authors are with" -> P1 on all three; single basis fails (CH1, D361 coverage).
  The Chinese University of Hong Kong, Department of Electronic Engineering, locality Hong Kong (district N.T. named
  in the note), HK. OK.
- lamponi2011 (11 list slots, prose): P1 Lamponi: Institut d'Electronique Fondamentale (IEF) + CNRS (UMR number not
  copied), "ORSAY" as printed, FR; P2 Keyvaninia / Roelkens / Van Thourhout: Photonic Research Group, INTEC, Ghent
  University-IMEC, Ghent, no country printed (LA1 with BE fails); P3 Jany / Poingt / Lelarge / de Valicourt / Duan:
  III-V Laboratory, Palaiseau, FR; P4 Messaoudene / Fedeli: III-V Laboratory, "GRENOBLE" as printed, FR. Joint-lab
  parents not copied (D426). Equal-contribution statement carries no affiliation. OK.
- ibrahim2011 (14 header slots, printed 1-3): order and markers match ("Hill, 2" spacing only). Block 1 University
  of California + campus Davis, locality Davis (D301 form); BAE Systems North America, Manassas, US; AiDi
  Corporation, Tsukuba, JP (the street part and prefecture not recorded). OK.
- akca2013 (7 header slots, printed 1-2): University of Twente with the group + MESA + institute chain, Enschede, NL;
  Medical University of Vienna, Center for Medical Physics and Biomedical Engineering, Vienna, AT (hospital site name
  and building code not recorded). OK.
- yang2015 (8 header slots, prose, partial): statement 1 Yang: NTU school, Singapore (P1), clause Institute of
  Microelectronics (P2), clause CNRS + Thales Group + NTU (P3, the CINTRA members printed as three orgs); statement 2
  Hu + Rusli: NTU school (P4); statement 3 Song / Fang / Yu / Tu / Lo: Institute of Microelectronics (P5); all SG.
  Rusli (single name): readable fails (YA1, not named in the subject), and without slot 8 the slot is unmatched (YA2):
  unreadable + explicit slot 8 required. Dropping P3 from Yang fails (YA3). Note wording on the parent (N1, optional).
- kim2003 (25 list slots, prose, partial): statement 1 (23 authors) Bell Laboratories, Lucent Technologies, Murray
  Hill, US; statement 2 Ryf / Neilson, Holmdel, US. Authors 1-2 printed without a comma in the subject; Nuzman
  readable fails (KI1): unreadable required. Kim matches; Ryf on P1 fails (KI2). C. A. Bolle vs list Cristian Bolle
  and the other initial forms match without explicit slots. OK.
- liu2009 (7 header slots, prose): Photonics Technology Laboratory, Intel Labs, Intel Corporation, Santa Clara, US;
  Numonyx Corporation, Qiryat Gat, IL. OK.
- nakamura2016 (6 list slots, prose): NEC Corporation, Green Platform Research Laboratories, Tsukuba / Kawasaki, JP. OK.
- atabaki2013 (4 header slots, printed): "Ali. A. Eftekhar" as printed (the form without the period also passes,
  AT1; as printed is the rule). Georgia Institute of Technology school, Atlanta, US; Sinoora Inc., Atlanta, US. OK.
- little2004 (10 header slots, prose): "The authors are with" -> all ten on P1 (LI1 fails without). Little Optics,
  Inc, Annapolis Junction, US. OK.
- xiao2013b (2 header slots, printed 1): marker 2 on author 1 points to a fully masked contact line; dropped as
  contact footnote (XB1 fails without the entry). Edith Cowan University, Electron Science Research Institute,
  Joondalup, AU. OK.
- miller2012a (1 header slot, single): Stanford University, Ginzton Laboratory, Stanford, US. OK.
- martens2014 (7 header slots, prose): six authors Center for Nano-Biophotonics, Ghent University-imec, Ghent, BE
  (P1); Bogaerts the same (P2) plus clause Luceda Photonics, Dendermonde, BE (P3); MA1 fails. OK.
- shibata2003 (10 header slots, prose): P1 six authors NTT Photonics Laboratories; Goh "was with" P2 (affiliation of
  the work) and "He is now with" P3 NTT Network Innovation Laboratories (present address; SH1 / SH2 fail); P4 Yasu /
  Sugita / Himeno NTT Electronics Corporation. All statements print only a prefecture: locality "" correct (D288);
  country JP. OK.
- lee2008a (5 header slots, prose): Columbia University, Department of Electrical Engineering, New York, US; Cornell
  University, School of Electrical and Computer Engineering, Ithaca, US; funding statements carry no affiliation. OK.

## Fixes

No required fix (F-list empty). Optional note edits, verified together on a scratch copy (FIX_W: 0 errors, 2
warnings; header_rows.csv, compare.csv and unmapped_orgs.csv byte-identical to the stamped files):

- N1 yang2015 note (line 198): the parent is printed spelled out without the acronym, in the statement 1 clause and
  in statement 3. Replace
  `the parent A*STAR printed after the Institute of Microelectronics is not copied`
  with
  `the parent Agency for Science, Technology and Research printed after the Institute of Microelectronics (statement 1 clause and statement 3) is not copied`
- N2 zhang2022j note (line 33): block 1 prints two places (OFC contract: the second goes to the note). Replace
  `no author list in the literature cache (slots from the header, D352); dagger marks equal contribution`
  with
  `no author list in the literature cache (slots from the header, D352); block 1 prints Kowloon before Hong Kong (locality Kowloon as printed first, earlier City University of Hong Kong blocks); dagger marks equal contribution`

## Observations (no YAML change)

- O1 Checker gaps reconfirmed (re-record candidates once fixed): a family name hyphenated across a line break in a
  statement subject (szelag2019 #7, D426 G1); two subject names without a separating comma (kim2003 #2, new form);
  a single-name author in a statement subject (yang2015 #8, also needs an explicit slot even with
  `slots_from_header`).
- O2 Review-only forms the checker cannot decide: a parent added as more_orgs passes (XA1); a structured vs plain
  more_orgs entry both pass (HA2); CN instead of HK passes when "China" is printed after Hong Kong (ZH1); a
  punctuation-only name variant passes (AT1); an unreadable author with or without its prose marker passes (SZ4).
- O3 Kowloon vs Hong Kong locality is mixed across committed batches (20 "Kowloon" blocks; D659 ahmmed2020 and some
  later notes use Hong Kong under D366). zhang2022j follows the City University of Hong Kong majority; a corpus-wide
  ruling would settle it.

## Lists for the coordinator

- Re-record list: szelag2019 #7, kim2003 #2, yang2015 #8 (O1).
- D412 candidates: none.
- Org round (8 unmapped strings, 31 rows): Almae Technologies, FR (3, szelag2019); BAE Systems North America, US (4,
  ibrahim2011); Edith Cowan University, AU (2, xiao2013b); III-V Laboratory, FR (7, lamponi2011); Little Optics, Inc,
  US (10, little2004); Medical University of Vienna, AT (3, akca2013); Sinoora Inc., US (1, atabaki2013); Thales
  Group, SG (1, yang2015).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE_W | none | 0 errors, 2 warnings; derived files byte-identical | batch as written |
| SZ1 / SZ2 / SZ3 / SZ4 | Brianceau readable / Marcoussis / Ghegin without P3 / Brianceau unreadable without P1 | 3 / 2 / 3 / 0 errors | unreadable required; as-printed city required; clause verified; O2 |
| KI1 / KI2 | Nuzman readable / Ryf on P1 | 3 / 4 errors | unreadable required; statements verified |
| YA1 / YA2 / YA3 | Rusli readable / without slot 8 / Yang without P3 | 3 / 2 / 3 errors | unreadable and explicit slot required; clause verified |
| PO1 / PO2 | Kärtner without slot / country US | 2 / 2 errors | explicit slot and empty country required |
| LA1 / LA2 | P2 country BE / locality Grenoble (case) | 2 / 0 errors | empty country required; case folded (as printed kept) |
| HA1 / HA2 | Bionand as clause block / plain more_orgs string | 3 / 0 errors | no clause without "with"; O2 |
| SH1 / SH2 / SH3 | P3 as affiliation / Goh without P3 / prefecture as locality | 2 / 3 / 0 errors | present address verified; empty locality is the D288 rule |
| XB1 | no dropped marker 2 | 2 errors | contact drop required |
| ZH1 | block 1 country CN | 0 errors | O2; HK is the D249 rule |
| CH1 | chen2008 as single | 2 errors | prose required (D361) |
| AT1 / XA1 | Eftekhar without the period / parent as more_orgs | 0 / 0 errors | O2 |
| MA1 / LI1 | Bogaerts on P1 / Trakalo without P1 | 5 / 3 errors | subjects verified |
| FIX_W | N1 + N2 applied | 0 errors, 2 warnings; derived files byte-identical | note edits safe |
