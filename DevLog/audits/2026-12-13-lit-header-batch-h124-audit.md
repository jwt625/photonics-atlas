---
title: Fresh-context audit of the lit author-affiliation batch lit_h124 (25 papers)
date: 2026-12-13
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps and probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h124/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011 D249, D288, D301, D352, D354, D361, D366, D416, D699, D1182, D1195; format from the lit_h122 audit
verdict: GO as written; no required fix; N1 optional (dong2026 note wording); 149 slots audited, 149 recorded, 0 no_header; 185 rows; 0 wrong rows; 0 privacy findings; dong2026 header prints 14 names, the same 14 in the same order as the brief's arXiv list
---

# Lit header batch audit: lit_h124 (2026-12-13)

## Scope

Batch lit_h124: 25 papers, all `ok` (0 partial, 0 unreadable); 11 `slots_from_header` (fickler2012, love2011,
sakaguchi2012, xu2014b, dong2026, zou2013, padmaraju2014, bois2015, lee2009a, jeong2015, stabile2011). 149 slots in
compare.csv, 149 YAML author entries (no slot 0, no explicit slot), 77 blocks, 185 rows in header_rows.csv.
Restricted corpus: this record names only authors, orgs, units, cities and countries; no contact, street, building,
postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h124 --corpus lit --codes <id>`
  with and without `--pdf` (50 dumps, scratchpad `h124_audit/show/`).
- Per slot: printed name vs the author line and the `show` author list (or the header order for the 11 header-slot
  papers, counted name by name); markers in both layers; block fields (org, unit chain, more_orgs, campus, city,
  country); role and cue; statement subjects; locator; note.
- Committed batches and DevLog-011 grepped for each form question: prefecture / ward-only localities (D699 sato2008,
  lit_h25 maeda2024, matsumoto2018 / abe2025 / ishii2003; Optoquest blocks with empty locality), Furukawa blocks,
  Ningbo Research Institute clause blocks (6 committed P2 clause blocks in the same form), IQOQI blocks (lit_h111
  prints "of the Austrian Academy of Sciences" inside the name; here a comma-separated parent), Bell Labs /
  Alcatel-Lucent (lit_h122 doerr2010a), UC Santa Barbara campus form (D301; 80+ committed blocks), HIT Shenzhen.
- Address / contact scan of headers.yaml and every derived file (3+-digit tokens outside years / decision ids,
  contact sign, URL, domain, mail words, street / road / avenue / drive / suite / building / room / box words, the
  printed street names and postal-code tokens of all 25 headers). Hits: years, decision ids, the type words "street
  addresses", "postal codes" in notes, "College Station" (city), "Lightwave" (unit word). No street, building,
  postal code, P.O. box or e-mail text anywhere, notes included. (The `show` text of padmaraju2014 carries one
  unmasked contact fragment from the source; it appears in no batch file.)
- Probes on scratch copies (`h124_audit/tools/probe.py`: string replacements on a copy of headers.yaml + papers.csv,
  one scratch `LIT_BASE` per probe, `RunLog` to `h124_audit/logs/`). BASE: 0 errors, 0 warnings; header_rows.csv,
  compare.csv, unmapped_orgs.csv and check_stamp.txt byte-identical to the batch; check_stamp matches headers.yaml
  (sha256 59218e33...). Checker `scripts/ofc_headers.py` last modified 2026-12-02 01:41. md5 of every batch file
  identical before and after the audit; the only repo logs for lit_h124 are the extractor's (20:04).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h124 | 25 / 25 | 149 | 149 recorded | 0 | 0 | 1 note (N1, optional) | 0 |

- Papers ok 25, partial 0, unreadable 0.
- Rows: primary 149, additional 27, present address 9; basis printed 91, prose 94; grade A 185; locator
  `p.1 header` 91, `p.1 footnote` 94; org match name 146, alias 22, ror 1, unmapped 16 (7 strings).
- compare.csv: 149 `recorded`, 0 `no_header`, `order_differs` false on all.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (149) | 149 | 0 | 0 | 0 |
| markers (incl. dropped) | 149 | 0 | 0 | 0 |
| header position / order | 25 papers | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (77 blocks) | 77 | 0 | 0 | 0 |
| roles (185 rows) | 185 | 0 | 0 | 0 |
| locators (77 blocks) | 77 | 0 | 0 | 0 |
| notes (25) | 24 | 0 | 1 (dong2026, N1) | 0 |

### Printed-name counts of the header-slot papers

| paper | printed names | recorded | match |
|---|---|---|---|
| fickler2012 | 7 | 7 | yes |
| love2011 | 2 | 2 | yes |
| sakaguchi2012 | 13 (three lines) | 13 | yes |
| xu2014b | 3 | 3 | yes |
| dong2026 | 14 | 14 | yes |
| zou2013 | 5 | 5 | yes |
| padmaraju2014 | 6 | 6 | yes |
| bois2015 | 4 | 4 | yes |
| lee2009a | 6 | 6 | yes |
| jeong2015 | 3 | 3 | yes |
| stabile2011 | 2 | 2 | yes |

Every recorded name is in printed order; every author named in a statement subject carries that statement.

## Findings per paper

- pai2023 (14): markers in both layers 1, 1, 1-2, 1, 3, 1-4, 1-2, 5, 1, 5, 5, 1, 1, 1; Stanford University EE and
  Applied Physics, Stanford, US; blocks 2 (Flexcompute Inc., Belmont, US) and 4 (X Development LLC, Mountain View, US)
  print "now at": present address (probe PAI1 as affiliation: 2 errors); Politecnico di Milano, Milan, IT. Asterisk
  to the contact line. List forms Tae-Won Park, Nathnael S. Abebe, Andrea Ivano Melloni auto-matched. ok.
- fickler2012 (7; header slots): 7 printed names, markers 1-2 x6, 1-2-3. Block 1 University of Vienna with the
  printed group name as unit; block 2 IQOQI with the Austrian Academy of Science printed after it as a separate
  segment: parent not copied (ofc contract parent rule; probe FI1 with the academy in more_orgs also passes, so the
  omission is a call, the same as doerr2010a / winzer2017); block 3 University of Vienna with centre + faculty as
  one unit chain. Vienna, AT throughout. Asterisks to the correspondence line. Probe FI2 (one name removed): 2
  errors. ok.
- love2011 (2; header slots): "The authors are with" Physics Education Centre, The Australian National University,
  Canberra, AU; P1 for both. ok.
- liu2018f (8): author line in capitals; markers 1, 1, 1, 1, 1, 2-4, 1-3-5, 1-3; 4 and 5 contact lines (dropped,
  confirmed); daggers equal contribution (footnote at the end of text.md); block 1 HIT with the full printed chain
  as unit, Shenzhen, CN (committed HIT Shenzhen form); IoS CAS with the SKL; Shanxi University. ok.
- krasnokutska2019a (4): single block printed with marker 1; RMIT University with the laboratory-and-centre and the
  school as unit chain, Melbourne, AU. List "Jean-Luc Tambasco" auto-matched. ok.
- winzer2017 (2): "The authors are with" the department, "Bell Labs, Alcatel-Lucent", Holmdel, US; parent not
  copied (probe WI1 with Alcatel-Lucent in more_orgs also passes: a call, consistent with lit_h122 doerr2010a). ok.
- berglund2022 (5): markers 1, 2-3, 1, 3-4-6, 1-5; 6 contact line (dropped); five blocks as printed (Rice x2,
  Texas A&M College Station, USC x2 Los Angeles); street names not copied. ok.
- soref2018 (3): statement 1 Soref, UMass Boston, Department of Engineering, Boston, US; statement 2 "F. D. Leonardis
  and V. M. N. Passaro" with the Politecnico di Bari unit chain, Bari, IT; header name Francesco De Leonardis kept. ok.
- ye2020 (2): "The authors are with" the centre and two key laboratories, Zhejiang University, Hangzhou, CN, "and
  also with the Ningbo Research Institute, Zhejiang University, Ningbo": P2 `clause: true` (committed form); both
  authors carry P1 and P2 (probe YE1 without P2 on Dai: 2 errors). ok.
- sakaguchi2012 (13; header slots): 13 printed names in three lines; five statements: P1 NICT Photonic Network
  Research Institute, Tokyo, JP (7 authors); P2 and P3 Furukawa Electric Company, Ltd. Fitel Photonics Laboratory
  (two statements, two blocks); P4 clause OFS Laboratories, Somerset, US (K. Mukasa "and also with"); P5 Optoquest
  Company, Ltd. The Furukawa and Optoquest statements print only "Chiba" / "Saitama" plus a postal code that
  belongs to another municipality (not copied): prefecture, locality empty (D288; D699 sato2008, Optoquest
  precedent). Probe SA1 locality Chiba also passes (known gap: checker accepts province / ward as locality). Probe
  SK1 (one P1 subject name removed) passes: see O1. ok.
- yao2020 (8): author line in capitals; markers 1-7, 2-3-7, 4-5, 4-8, 2-3, 2-3-4-5-6, 1, 1; 7 equal contribution,
  8 contact (dropped); asterisk and dagger to contact lines; six blocks as printed; SIOM with the SKL as unit and
  "Chinese Academy of Sciences" kept in the org (ofc contract example form); province of block 6 not copied. ok.
- xu2014b (3; header slots): "The authors are with" the research center + school, Southeast University, Nanjing,
  CN. ok.
- li2018g (2): same Zhejiang statement as ye2020 without the clause; P1 for both. ok.
- yu2019 (5): markers 1, 1, 2, 2, 1; Harvard SEAS, Cambridge; Columbia APAM, New York; neither block prints a
  country (state and postal code only): country "" (probe YU1 with US: 2 errors). ok.
- dong2026 (14; header slots): see below. ok (N1 optional).
- konoike2018 (12): statement 1 AIST, Tsukuba, JP (6 authors); statement 2 Fujitsu Laboratories Ltd., Atsugi, JP;
  statement 3 Fujitsu Optical Components Ltd. and statement 4 Fujitsu Advanced Technologies Ltd. print only a ward
  (Nakahara-ku, Saiwai-ku) and Japan: locality empty (committed ward-only form; probe KO1 with Nakahara-ku passes,
  same checker gap). Both add "on leave from the Fujitsu Laboratories Ltd., Atsugi": not an affiliation (D249),
  not recorded, named in the note; probe KO2 (as a clause block carried by authors 7 and 8): 2 errors, so it is
  also unrecordable as a clause. List "Takeshi MATSUMOTO" auto-matched. ok.
- zou2013 (5; header slots): statement 1 SKL + centre + department, Zhejiang University, Hangzhou, CN (4 authors);
  statement 2 China Jiliang University college, Hangzhou, CN (Lang). ok.
- tait2014 (4): "The authors are with" the laboratory + department, Princeton University, Princeton, US. ok.
- padmaraju2014 (6; header slots): P1 Columbia EE, New York, US (Padmaraju, Bergman); P2 Ranovus Inc., Ottawa, CA;
  P3 Columbia EE for Shiraishi "and also with" P4 clause Fujitsu Laboratories Ltd. Photonics Laboratory, Kanagawa
  only: locality empty (probe PA1 with Kanagawa passes, same gap); P5 McMaster University Engineering Physics,
  Hamilton, CA. ok.
- bois2015 (4; header slots): "The authors are with" COPL + Département, Université Laval, Québec, CA (postal code
  printed twice, not copied). ok.
- han2018b (6): four "was with" statements (UC Berkeley EECS or UC Berkeley alone, campus Berkeley, locality
  Berkeley, D301 comma form) each followed by "He is now with" (KAIST Physics Daejeon, GIST EECS Gwangju, KAIST
  EE Daejeon, EPFL Institute of Microengineering, IMT, Lausanne, CH): present address (probe HA1 as affiliation: 2
  errors); statement 9 Muller and Wu at UC Berkeley EECS. List "R.S. Muller" auto-matched. ok.
- dupuis2016 (9): statement 1 IBM T. J. Watson Research Center, Yorktown Heights, US (7 authors); Rylyakov and Schow
  "was with" IBM + "He is now with" Coriant Advanced Technology Group, New York, US and University of California,
  campus Santa Barbara, locality Santa Barbara (committed UCSB form); present addresses (probe DU1: 2 errors). ok.
- lee2009a (6; header slots): Columbia EE, New York, US (Lee, Biberman, Bergman); Cornell ECE, Ithaca, US
  (Sherwood-Droz, Poitras, Lipson). Probe LE1 (Poitras removed) passes: see O1. ok.
- jeong2015 (3; header slots): "The authors are with" PETRA, Tsukuba, JP. ok.
- stabile2011 (2; header slots): "The authors are with" COBRA Research Institute, Technical University of
  Eindhoven, Eindhoven, NL. ok.

### dong2026 author count

- Text layer and PDF layer print the same author line: Fangxiao Dong (1, 2), Tongyun Li (1), Aakash Patel (3),
  Robert Kleijnen (3), Lingzhi Luo (1, 4), Joshua Klein (3), James Myers (2), Chen Li (5), Hailing Liu (5), Xin Zhang
  (6), Ian White (7), Richard Penty (1), Keren Bergman (8, *), Qixiang Cheng (1, 4, *): 14 names.
- The brief's arXiv-page list contains the same 14 names in the same order (counted: 14, although the brief calls it
  15 authors). No listed name is missing from the header and the header prints no extra name. The local PDF is arXiv
  v1 (references/dong2026/source.json); the repo holds no other author list for this paper.
- The YAML records exactly those 14 names in printed order with the printed markers; eight blocks as printed:
  University of Cambridge Department of Engineering, Cambridge, GB; imec, Cambridge, GB; imec, Leuven, BE (street
  names before the cities not copied); GlitterinTech Limited, Xuzhou, CN; IEIT SYSTEMS (Beijing) Co., Ltd., Beijing,
  CN; IEIT SYSTEMS Co., Ltd., Jinan, CN; University of Bath, Bath, GB; Columbia University EE, New York, US.
  Asterisks to the contact line. Probes DO1 / DO2 (one name removed): 3 / 2 errors.
- The note's "(not 15)" compares against a count that no source in the repo carries and that the cited list itself
  does not support (N1).

## Fixes

No required fix.

- N1 (optional) dong2026 note: drop the unsupported external count. In headers.yaml replace

      the printed author line has 14 names (not 15), checked in the text and PDF layers

  with

      the printed author line has 14 names, checked in the text and PDF layers

  (note only; no field the checker reads; not probed).

## Observations (no YAML change)

- O1 Checker gap: for `slots_from_header` papers with prose statements, an author printed in the header and in a
  statement subject but left out of the YAML is not reported (probes LE1 lee2009a without Poitras and SK1
  sakaguchi2012 without Klaus: 0 errors each). Papers with printed markers catch it through the marker run (DO1,
  DO2, FI2). This batch's counts were verified by hand (table above). Owner item: compare the printed author line
  with the YAML list when there is no metadata list.
- O2 Known gap (D572 G2) confirmed again: prefecture- and ward-only places pass as locality (SA1, KO1, PA1); the
  batch follows the committed empty-locality form.
- O3 Org round strings (7): IEIT SYSTEMS (Beijing) Co., Ltd.; IEIT SYSTEMS Co., Ltd.; Institute for Quantum Optics
  and Quantum Information (Vienna, without the academy in the name; lit_h111 carries the "of the Austrian Academy of
  Sciences" form); OFS Laboratories (alias already requested, D1182); Rice University (two units); X Development
  LLC. Fujitsu Optical Components Ltd. and Fujitsu Advanced Technologies Ltd. resolve by alias to the Fujitsu parent
  org (crosswalk, not this batch).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived files byte-identical | batch as written |
| PAI1 | pai2023 block 4 as affiliation | 2 errors | "now at" cue verified |
| FI1 | fickler2012 academy in more_orgs | 0 errors | parent omission is a call (rule form kept) |
| FI2 | fickler2012 without Plick | 2 errors | marker run catches a missing name |
| WI1 | winzer2017 Alcatel-Lucent in more_orgs | 0 errors | parent omission is a call (doerr2010a form kept) |
| YE1 | ye2020 Dai without P2 | 2 errors | clause carried by all |
| SA1 | sakaguchi2012 P2 locality Chiba | 0 errors | known locality gap (O2) |
| SK1 | sakaguchi2012 without Klaus | 0 errors | O1 gap |
| YU1 | yu2019 block 1 country US | 2 errors | country not printed |
| DO1 | dong2026 without Xin Zhang | 3 errors | marker run catches a missing name |
| DO2 | dong2026 without Tongyun Li | 2 errors | marker run catches a missing name |
| KO1 | konoike2018 P3 locality Nakahara-ku | 0 errors | known locality gap (O2) |
| KO2 | konoike2018 "on leave from" Fujitsu Laboratories as a clause block | 2 errors | not an affiliation and not recordable |
| PA1 | padmaraju2014 P4 locality Kanagawa | 0 errors | known locality gap (O2) |
| HA1 | han2018b P2 as affiliation | 2 errors | present-address cue verified |
| DU1 | dupuis2016 P3 as affiliation | 2 errors | present-address cue verified |
| LE1 | lee2009a without Poitras | 0 errors | O1 gap |

## Verdict

GO as written. All 149 slots are recorded with the printed names, markers and blocks; 0 wrong rows; 0 privacy
findings. Every call in the brief holds: dong2026 14 printed names (identical to the 14 names of the brief's arXiv
list); prefecture- / ward-only blocks with empty locality (sakaguchi2012 Chiba / Saitama, padmaraju2014 Kanagawa,
konoike2018 Nakahara-ku / Saiwai-ku); konoike2018 "on leave from" not recorded; parents not copied (winzer2017,
fickler2012); yu2019 country empty; "and also with" clause blocks (ye2020, sakaguchi2012, padmaraju2014);
han2018b / dupuis2016 "was with" affiliations plus "now with" present addresses; the eleven header-slot papers match
their printed name counts. N1 is an optional note wording.
