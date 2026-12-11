---
title: Fresh-context audit of the lit author-affiliation batch lit_h116 (19 papers)
date: 2026-12-10
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps / probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; one read-only `git status` listing, no other git)
scope: data/_staging/people/lit_headers/lit_h116/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011 D285, D301, D352, D354, D361, D368, D369, D412, D426 (G6), D546, D565, D756; format from the lit_h113 audit
verdict: GO after F1 (note wording only); 116 slots audited, 115 recorded + 1 no_header (liu2015, correct G6 handling); 122 rows; 0 wrong slots; 0 wrong fields; 0 gaps to record; 1 imprecise note; 0 privacy findings
---

# Lit header batch audit: lit_h116 (2026-12-10)

## Scope

Batch lit_h116: 19 papers (Optics Express, IEEE journals, arXiv preprints, IEEE Micro), 4 with no metadata author
list (warner2025, ma2015a, pino2021, batten2009: `slots_from_header`). 116 slots in compare.csv, 122 rows in
header_rows.csv (115 primary, 3 additional, 4 present address; basis printed 57, single 34, prose 17, grouped 14; all
grade A). Restricted corpus: this record names only authors, orgs, units, cities and countries; no contact, street,
building, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h116 --corpus lit --codes <id>`
  with and without `--pdf` (session scratchpad `h116_audit/show/`); later pages printed with `--pages` where a
  footnote legend sits there (nitiss2022 p.20, pino2021 p.5 / p.11). Author line, blocks, markers and footnote
  statements read in both text layers (identical on every paper apart from superscript markup).
- Per slot: printed name vs the author line and the metadata list; markers and `dropped_markers`; block fields (org,
  unit, campus, locality, country, role, locator); note.
- Precedents grepped in committed batches: "Andrew W. Poon" (lit_h14, h43, h58, h60, h90), Harbin Institute of
  Technology at Shenzhen whole (lit_h46, D565), University of Massachusetts + campus Boston (lit_h34, h74, h104,
  h115), Caltech "Division of Physics, Mathematics and Astronomy, and Alliance for Quantum Technologies (AQT)" unit
  (lit_h73, h84), Nanjing University with the Collaborative Innovation Center in the unit chain (lit_h43, h64, h65,
  h79), the identical liu2015 block in lit_h66 and the G6 partial form (lit_h31, lit_h43 chen2022d, lit_h90
  rabiei2013), names in capitals as printed (lit_h43 chen2022d), UC Berkeley campus forms (lit_h53 / lit_h30 / lit_h76
  comma form with locality from the campus name; lit_h81 behroozpour2017 "at Berkeley" form with locality empty).
- Address / contact scan of headers.yaml and every derived file (3+-digit tokens, street / road / avenue / building /
  room / suite / box / zip / postal / mail / URL / tel / fax / phone, every printed street, site, building and
  district string of this batch, "c/o", "No. <n>"). Hits: only decision ids, years in source ids, the type words
  "street address", "postal code", "building number", "campus-area name" in notes, "Broomfield" (substring "room") and
  the org name Alcatel Alsthom Recherche in the renaud1996 note. No street, building, postal code, P.O. box or e-mail
  text anywhere, notes included.
- Probes on scratch copies (`h116_audit/tools/probe.py`, one string replacement per variant, scratch `LIT_BASE`,
  `RunLog` to `h116_audit/logs/`). BASE: 0 errors, 0 warnings; header_rows.csv, compare.csv, unmapped_orgs.csv and
  check_stamp.txt byte-identical to the batch; check_stamp matches headers.yaml (sha256 a4307545...). Checker
  `scripts/ofc_headers.py` last modified 2026-12-02 01:41. md5 of every batch file identical before and after the
  audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h116 | 19 / 19 | 116 | 115 | 1 (liu2015) | 0 | 0 | 0 |

- Papers: 18 ok, 1 partial (liu2015, D426 G6). `slots_from_header` 4. Prose papers 4 (emmons1992, guo2016d, li2018e,
  renaud1996). Grouped 1 (batten2009). Present-address blocks 4 (warner2025).
- compare.csv: 115 `recorded`, 1 `no_header`; `order_differs` false on all; 3 slots with two rows (Tseng, Pan Ma,
  Sinclair), 4 with a present address (Holzgrafe, Yankelevich, Barton, Colangelo).
- unmapped_orgs.csv: 4 strings (Alcatel Alsthom Corporate Research Centre; Harvard John A. Paulson School for
  Engineering and Applied Sciences; Honeywell Quantum Solutions; Rigetti Computing).

### Per-field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (116) | 116 | 0 | 0 | 0 |
| markers incl. dropped (116) | 116 | 0 | 0 | 0 |
| header position / order | 116 | 0 | 0 | 0 |
| blocks (org / unit / campus / locality / country) (35 blocks) | 35 | 0 | 0 | 0 |
| roles (35) | 35 | 0 | 0 | 0 |
| locators (35) | 35 | 0 | 0 | 0 |
| notes (19) | 18 | 0 | 1 (pan2015) | 0 |

## Findings per paper

- pan2015 (2; printed): National Cheng Kung University, Department of Photonics (1) and Advanced Optoelectronic
  Technology Center (2), Tainan, TW ("Taiwan" printed). Pan 1; Tseng 1, 2 (asterisk ignored). Fields ok. Note says
  "postal codes not recorded" but neither block prints a postal code (only "[contact removed]" follows): imprecise
  (F1).
- warner2025 (18; printed, slots from header): five numbered blocks as printed; block 1 org "Harvard John A. Paulson
  School for Engineering and Applied Sciences" (printed alone, "for" as printed; Harvard University not printed, so
  not added); block 3 unit chain with AQT before Caltech (lit_h73 / h84 form); RLE + MIT; Pritzker + University of
  Chicago. Four "Now at" footnotes at the foot of p.1 recorded as present-address blocks with their symbol markers
  (asterisk Holzgrafe -> Hyperlight Corporation, Cambridge; dagger Yankelevich -> RLE, MIT, Cambridge; double dagger
  Barton -> Department of Materials Science and Engineering, Northwestern University, Evanston; section Colangelo ->
  Electrical and Computer Engineering Department, Northeastern University, Boston), locator `p.1 footnote`. Sinclair
  1, 3. Every run of markers matches both layers. Street addresses (block 2, section footnote) not recorded. ok.
- donzella2015 (6; single): Department of Electrical and Computer Engineering, University of British Columbia,
  Canada; no city printed, locality "" (DO1 Vancouver 2 errors). ok.
- ma2015a (9; printed, slots from header): block 1 unit chain (CUDOS, Laser Physics Centre, Research School of Physics
  and Engineering) + The Australian National University, Canberra, AU ("Canberra ACT" -> city only); block 2 school +
  Beihang University, Beijing, CN (street and district not recorded); block 3 RMIT, Melbourne, AU. Pan Ma 1, 2; the
  rest as printed (glued "Yu,1Zhiyong" read as two names). ok.
- nitiss2022 (4; printed): EPFL + Photonic Systems Laboratory (PHOSL), Lausanne, CH; LIGENTEC SA, Ecublens, CH. The
  asterisk (equal contribution) and dagger (contact) legends are printed on p.20, confirming the note. School / institute
  code, site designation and the innovation-park / building text not recorded. ok.
- bruch2020 (7; printed): Yale EE, New Haven, US; USTC Department of Optics and Optics Engineering, Hefei, CN. Tang
  prints 1, 3; marker 3 heads the corresponding-author contact line -> `dropped_markers` contact footnote (BR1 without
  it 2 errors). ok.
- pino2021 (12; single, slots from header): Honeywell Quantum Solutions, Broomfield, US; street and postal code not
  recorded; asterisk on Pino (contact line p.5). ok.
- su2020a (6; printed single block with marker 1, D285): E. L. Ginzton Laboratory, Stanford University, Stanford, US.
  "Jan A. Petykiewicz" auto-matched to list "Jan Petykiewicz"; "Jelena Vučković" to the list artefact "Jelena
  Vuckovic A" (D412). SU1 (unmarked single) 6 errors. ok.
- emmons1992 (2; prose P1): "The authors are with the Institute of Optics, University of Rochester, Rochester, NY":
  unit without the leading article, Rochester, country "" (no country printed; EM1 US 2 errors). "Dennis G. Hall"
  matched to list "D.G. Hall". ok.
- huang2016f (6; single, capitals as printed, lit_h43 form): Wuhan National Laboratory for Optoelectronics, HUST,
  Wuhan, CN. ok.
- liu2015 (1; partial): the only block prints a building number between the unit chain and South China Normal
  University (G6). Block not recorded, Liu Liu `unreadable`, no row; the note names the block fields for re-recording
  (lit_h43 chen2022d form; the same block is unrecorded in lit_h66). Probes: the full record LI1 fails the contiguity
  check (2 errors); with status ok, LI2b (org only, unit chain cut) and LI3b (South China Academy of Advanced
  Optoelectronics as org, SCNU dropped) both pass 0 errors but each drops printed fields or the university, which
  D546 / the G6 precedent reject. Correct handling.
- dai2015 (6; single): National Laboratory of Solid State Microstructures, College of Engineering and Applied
  Sciences, Nanjing University, Nanjing, CN. "Yelong Xu" auto-matched to list "Ye-Long Xu". ok.
- batten2009 (14; grouped, slots from header): IEEE Micro side column: 13 names above "Massachusetts Institute of
  Technology" (G1), Krste Asanović above "University of California, Berkeley" (G2); no city or country printed for
  either. G1 locality "" and country "" (BA6 Cambridge, BA3 US: 2 errors each); G2 org University of California, campus
  Berkeley, locality Berkeley, country "". BA2 / BA4 (group moves) 3 / 4 errors. Names with detached accents folded
  (Popović, Kärtner, Stojanović, Asanović). ok (see O1 on the G2 locality).
- li2015b (2; single): Photonic Device Laboratory, Department of Electronic and Computer Engineering, HKUST, Hong Kong,
  HK ("Hong Kong SAR, China" printed). "Andrew W. Poon" as printed, auto-matched to list "Andrew W. O. Poon" (same
  form in five committed batches); LB2 (list form as name) 2 errors. ok.
- guo2016d (4; prose P1): "The authors are with the Centre for Optical and Electromagnetic Research, State Key
  Laboratory for Modern Optical Instrumentation, Zhejiang University, Hangzhou, China": unit chain complete (GU1
  without the Centre 4 errors), Hangzhou, CN. "Daoxin Dai" matched to the list artefact "Daoxin Dai A" (D412; GU2
  slot 0 rejected, D302). ok.
- li2018e (8; prose P1-P3): three statements as printed: J. Li, Y. Liu, K. Xu, Q. Song -> Department of Electronic
  and Information Engineering, Harbin Institute of Technology at Shenzhen (whole, D565 / lit_h46), Shenzhen, CN; Y.
  Meng, F. Wang -> Collaborative Innovation Center of Advanced Microstructures, School of Electronic Science and
  Engineering, Nanjing University, Nanjing, CN; J. Du, Z. He -> State Key Laboratory of Advanced Optical Communication
  Systems and Networks, Shanghai Jiao Tong University, Shanghai, CN. Subjects verified (LE2 / LE3 / LE4 3-4 errors).
  ok.
- perez2016 (4; printed): ITEAM Research Institute, Universitat Politècnica de València, Valencia, ES; Department of
  Engineering, University of Massachusetts + campus Boston, Boston, US (D301; same as lit_h104 / h115). "José Capmany"
  matched to "J. Capmany". ok.
- renaud1996 (3; prose P1): "The authors are with Alcatel Alsthom Corporate Research Centre, c/o Alcatel Alsthom
  Recherche, Marcoussis, France". Org Alcatel Alsthom Corporate Research Centre, Marcoussis, FR. The "c/o" (care of)
  span is a mailing designation, not a second affiliation: confirmed (RE1 with it in `more_orgs` also passes 0
  errors, so the choice is a judgment, not a checker constraint; RE2 with Alcatel Alsthom Recherche as the org fails
  4 errors). "M. Erman" matched to list "Marko Erman". ok.
- wang2015i (2; single): Department of Electrical and Computer Engineering, McGill University, Montreal, CA. ok.

## Fixes

F1 (pan2015 note; no row change). In `headers.yaml`, replace

    note: "asterisk marks the corresponding author; postal codes not recorded"

(the pan2015 entry; the string is unique in the file) with

    note: "asterisk marks the corresponding author"

Probe PA2: 0 errors, 0 warnings.

No other headers.yaml change.

## Observations (no YAML change)

- O1 Berkeley locality precedents differ by printed form: comma form with the place printed once ("University of
  California, Santa Barbara") takes the locality from the campus name (lit_h30, lit_h53, lit_h76; batten2009 follows
  this); "University of California at Berkeley" took locality "" (lit_h81 behroozpour2017). Both pass the checker
  (BA1 locality "" 0 errors). A one-line contract rule would settle it; batten2009 is consistent with the comma-form
  precedent as written.
- O2 renaud1996: Alcatel Alsthom Corporate Research Centre (this batch) and Alcatel Alsthom Recherche (lit_h93
  besse1996, present address, Marcoussi(s)) are both printed at Marcoussis; the org round decides whether they map
  to one registry org.
- O3 Checker leniencies seen in probes (owner list): an empty country passes where a country is printed (PI1 pino2021,
  WG1 wang2015i); country CN passes for a block printed "Hong Kong SAR, China" (LB1; contract says HK, which is
  recorded); a unit chain with its first segment dropped passes for an unmarked single block (DA2 dai2015); a
  school / institute code appended to the unit passes (NI1 nitiss2022, review-only).
- O4 D412 correction-list candidates: su2020a #6 "Jelena Vuckovic A", guo2016d #4 "Daoxin Dai A" (both already named
  in the notes). Re-record list: liu2015 #1 after a G6 checker fix (block values in the note).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived files byte-identical | batch as written |
| PA1 | Tseng without 2 | 1 error | block 2 needs its carrier |
| PA2 | pan2015 note without the postal clause (F1) | 0 errors | fix is neutral to the checker |
| PA3 | Pan on 2 | 2 errors | markers verified |
| WA1 | Holzgrafe without the asterisk | 1 error | present-address block needs its carrier |
| WA2 | Hyperlight block role affiliation | 2 errors | "Now at" cue requires present_address |
| WA3 | Colangelo without section mark | 3 errors | verified |
| WA4 | AQT as more_orgs | 2 errors | printed as one unit chain with Caltech |
| WA5 | Harvard University as org | 2 errors | not printed |
| WA6 | Sinclair without 3 | 3 errors | verified |
| WA7 | Lončar with an extra 2 | 2 errors | last author's run checked |
| DO1 | locality Vancouver | 2 errors | no city printed |
| MA1 | Pan Ma without 2 | 3 errors | verified |
| MA2 | ANU unit cut to the research school | 2 errors | unit chain starts at the centre |
| NI1 | EPFL unit + the printed school / institute code | 0 errors | review-only (O3) |
| BR1 | Tang without dropped 3 | 2 errors | contact marker needs the entry |
| PI1 | Honeywell country "" | 0 errors | leniency (O3) |
| SU1 | Stanford block unmarked single | 6 errors | D285 printed marker 1 |
| EM1 | emmons1992 country US | 2 errors | no country printed |
| EM2 | unit "the Institute of Optics" | 0 errors | article neutral |
| LI1 | liu2015 full block recorded, readable | 3 errors | G6: unit and org not contiguous |
| LI2 / LI2b | org only (partial / ok) | 1 / 0 errors | passes only by cutting the unit chain (D546) |
| LI3 / LI3b | South China Academy as org (partial / ok) | 1 / 0 errors | drops the university; rejected |
| LI4 | Liu Liu readable with no block | 2 errors | needs a block |
| BA1 | G2 locality "" | 0 errors | O1 |
| BA2 | Asanović on G1 | 3 errors | groups verified |
| BA3 | G1 country US | 2 errors | not printed |
| BA4 | Stojanović on G2 | 4 errors | groups verified |
| BA5 | "University of California, Berkeley" whole, no campus | 0 errors | D301 split is review-only |
| BA6 | G1 locality Cambridge | 2 errors | not printed |
| LB1 | li2015b country CN | 0 errors | leniency (O3); HK recorded |
| LB2 | name "Andrew W. O. Poon" | 2 errors | printed form verified |
| GU1 | guo2016d unit without the Centre | 4 errors | statement field verified |
| GU2 | Daoxin Dai slot 0 | 2 errors | D302 |
| LE1 | HIT + campus Shenzhen | 0 errors | review-only; D565 keeps it whole |
| LE2 / LE3 / LE4 | Meng on P1 / Song on P3 / Xu without P1 | 4 / 4 / 3 errors | subjects verified |
| PE1 | "University of Massachusetts Boston" whole | 0 errors | D301 split is review-only |
| PE2 | Soref on 1 | 3 errors | verified |
| RE1 | more_orgs Alcatel Alsthom Recherche | 0 errors | judgment call; c/o not recorded |
| RE2 | org Alcatel Alsthom Recherche | 4 errors | first field after the verb |
| RE3 | Erman without P1 | 3 errors | "The authors" = every author |
| DA1 | name "Ye-Long Xu" | 0 errors | hyphen folded, equivalent |
| DA2 | Nanjing unit without the national laboratory | 0 errors | leniency (O3) |
| HU1 | name in title case | 0 errors | case folded |
| WG1 | McGill country "" | 0 errors | leniency (O3) |

## Verdict

GO after F1 (pan2015 note: drop the claim about postal codes that are not printed). Every slot, marker, block field,
role and locator verified against both text layers; liu2015 partial is the correct G6 handling; extractor calls
confirmed (warner2025 present addresses, batten2009 grouped layout, the four prose papers, renaud1996 c/o handling,
perez2016 campus, li2018e HIT at Shenzhen whole, bruch2020 contact marker, the name matches and D412 artefacts). No
street, building, postal code, P.O. box or e-mail text anywhere, notes included.
