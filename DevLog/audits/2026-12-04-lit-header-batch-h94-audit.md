---
title: Fresh-context audit of the lit author-affiliation batch lit_h94 (29 papers)
date: 2026-12-04
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; one read-only `git status` of the batch directory at the start, no other git)
scope: data/_staging/people/lit_headers/lit_h94/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352-D369, D380, D410, D416, D426, D442, D742, D756, D916); D244, D247, D287, D288, D301, D302 from DevLog-008; format from the lit_h92 / lit_h93 audits
verdict: GO with F1 (one note wording, no row change); 208 slots audited, 199 recorded + 9 no_header (zheng2020a #5, bolotin2008 #1 #2 #3 #5 #7 #8, rahim2021 #3 #4; all correct handling); 1 header-only author (ma2018a Fedoryshyn, slot 0, correct); 0 wrong fields; 1 imprecise note
---

# Lit header batch audit: lit_h94 (2026-12-04)

## Scope

Batch lit_h94: 29 papers. Numbered / lettered / symbol blocks for 15 (qiu2023, block2014, luo2019a, lin2006, peng2014,
voloshin2021, fang2007, phare2018, song2024c, lin2018, zheng2020a, cao2018, bolotin2008, rahim2021, ma2018a); IEEE /
JLT prose footnote statements for 11 (hamaoka2019, kazama2016, mcmanamon2009, richter1986, levy2024, valicourt2017,
gao2023a, huang2006a, lee2018, sun2016; plus their clause blocks); grouped layout for 2 (kuo2006, laer2015);
per_author for 1 (aspelmeyer2014); single unmarked block for 1 (kimble2008). 208 slots in compare.csv, 8 papers
`slots_from_header`, 242 rows. Restricted corpus: this record names only authors, orgs, units, cities and countries;
no paper text is quoted, and no contact, street, building, mail-code, postal or box text is copied.

## Method

- Every paper printed with `uv run --offline python scripts/ofc_headers.py show lit_h94 --corpus lit --codes <id> --pdf`
  (all 29; block2014 and lin2018 also with `--pages 2`); output in the session scratchpad `h94_audit/show/` only.
- Per slot: printed name vs the `show` author list (or the printed author line for the 8 header-slot papers) and
  `compare.csv`; markers in both layers; block fields (org, unit chain, more_orgs, campus, city, country); role;
  locator; notes; prose statements (subjects, "and also with" clauses, coverage of every statement naming an author).
- Precedents grepped in committed lit batches: `skip_between` codes (lit_h65 koos2007 secretariat code, lit_h75
  papp2014 division number, lit_h84 yariv2007 Caltech mail code, lit_h86 besse1994 location code; D742 / D916 rulings);
  North Carolina State University forms (lit_h53, ofc_h01, ofc_h12, pilot; registry org with alias "NC State
  University"); RIKEN with a prefecture only (lit_h29, locality ""); dash-joined "Ghent University-imec" forms (D426
  (5) kept as printed, many batches); Center for Nano- and Biophotonics as a Ghent University unit (lit_h02, h04, h07,
  h11, h32, h36); one author group carrying two grouped blocks (lit_h02, h06, h07 and 7 more); Wright-Patterson AFB as
  locality (lit_h36); UC Santa Barbara with the department after the campus (lit_h77 fang2008a); III-V Lab parents
  dropped (D426 keyvaninia2012).
- Checker code read for the last-author marker window (`analyse`: the last author's segment is 12 normalized
  characters; `exact=False` only requires the recorded markers to start the run).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, box, P.O.,
  street, road, avenue, blvd, rue, via, suite, room, building, hall, cedex, mail stop / code, every 2+-digit token,
  and each street / site / mail-stop token printed in this batch's blocks, searched by its printed spelling and not
  repeated here). Hits: the file comments, type words in notes ("street address(es)", "mail stop", "mail code",
  "street name"), "Telephone" in the NTT org name, author numbers in notes (14, 13), the year 1986, and the kimble2008
  `skip_between` mail code (headers.yaml only; Q1). No street, building, postal code, P.O. box or e-mail text
  anywhere, notes included; the mail code is absent from every derived file.
- All 242 rows of `header_rows.csv` read by block: roles primary 199, additional 42, present address 1 (qiu2023
  block 3); basis printed 139, prose 84, grouped 14, per_author 4, single 1; grade A 242; locators `p.1 header` 141,
  `p.1 footnote` 84, `p.2 header` 17; org match name 181, alias 30, ror 1, unmapped 30. `compare.csv`: 199
  `recorded`, 9 `no_header`; `order_differs` only lin2018.
- Probes on scratch copies (`h94_audit/probes/probe.py` + `v1.py` edit sets, scratch `LIT_BASE`, `RunLog` redirected to
  `h94_audit/logs/`; 58 runs: base write run, 56 variants, fixed write run). BASE_W: 0 errors, 2 warnings
  (mcmanamon2009 explicit slot 5; lin2018 order differs), derived files byte-identical to the stamped ones;
  `check_stamp.txt` matches `headers.yaml` (sha256 42aafe88...). Checker `scripts/ofc_headers.py` last modified
  2026-12-02 01:41, before the extractor's check (2026-12-04 20:51). md5 of every batch file identical before and
  after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h94 | 29 / 29 | 208 | 199 | 9 (zheng2020a #5; bolotin2008 #1 #2 #3 #5 #7 #8; rahim2021 #3 #4) | 0 | 0 slots; 1 note (lin2018) | 0 |

- Papers ok 26, partial 3 (zheng2020a, bolotin2008, rahim2021), unreadable 0; `slots_from_header` 8 (exactly the
  papers.csv rows with `n_authors_meta` 0); `author_list_differs` 1 (ma2018a, Fedoryshyn slot 0); explicit slots 2
  (mcmanamon2009 #5 slot 5, required; ma2018a slot 0, required); dropped-marker entries 0; prose papers 10 (plus
  clause blocks in kazama2016, sun2016); unreadable authors 9; 12 unmapped org strings (30 rows).
- Per paper (slots / rows): kimble2008 1 / 1; qiu2023 7 / 15; block2014 4 / 4; luo2019a 5 / 6; kuo2006 6 / 6; lin2006
  4 / 5; peng2014 10 / 13; hamaoka2019 8 / 8; kazama2016 6 / 8; mcmanamon2009 7 / 7; voloshin2021 9 / 13; laer2015
  4 / 8; fang2007 7 / 7; richter1986 4 / 4; levy2024 14 / 14; phare2018 5 / 8; song2024c 5 / 5; lin2018 12 / 13;
  valicourt2017 11 / 11; aspelmeyer2014 3 / 4; zheng2020a 5 / 5; cao2018 18 / 21; bolotin2008 8 / 2; rahim2021
  7 / 15; ma2018a 7 / 7 (+1 header-only author); gao2023a 7 / 7; huang2006a 8 / 8; lee2018 2 / 2; sun2016 14 / 15.
- Privacy findings: 0. Notes: 28 correct, 1 imprecise (F1).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (208 + 1 header-only) | 209 | 0 | 0 | 0 |
| markers (199 readable authors + Fedoryshyn) | 200 | 9 unreadable (correct handling) | 0 | 0 |
| header position / order | all | 0 | 0 | 0 |
| blocks (org / unit / more_orgs / campus / locality / country) (242 rows) | 242 | 0 | 0 | 0 |
| roles (primary / additional / present address) | 242 | 0 | 0 | 0 |
| locators | all | 0 | 0 | 0 |
| notes (29) | 28 | 0 | 1 | 0 |

## Per-paper findings

- kimble2008 (1; single): one unmarked block: Norman Bridge Laboratory of Physics, a mail code, then California
  Institute of Technology, Pasadena, USA (US). The mail code sits between unit and org; without `skip_between` the
  unit-org segment check fails (KI1 2 errors), and the D410 sentinel "<postal box>" does not verify it (KI2 2 errors).
  Verbatim `skip_between` is the D742 / D916 committed form (yariv2007 Caltech mail code); the code reaches no
  derived file. Name H. J. Kimble vs list Harry J. Kimble matched. ok (Q1 below).
- qiu2023 (7; printed): EPFL long form + (EPFL), Lausanne, CH; Center for Quantum Science and Engineering, EPFL; block
  3 "Present Address" Luxtelligence SA, Lausanne (present address; QI1 as affiliation 2 errors). Dagger = equal
  contribution, asterisk = contact (symbols). ok.
- block2014 (4; printed, `p.2 header`): page 1 is the cover with the unmarked list; page 2 prints the marked line and
  three University of Minnesota department blocks, Minneapolis, USA. BL1 (locator removed) 8 errors, BL2 (Dulal on 1)
  3 errors. Membership designation not in the name. ok.
- luo2019a (5; printed): Institute of Optics and ECE, University of Rochester, Rochester; no country printed (state
  only), country "" correct. Asterisk footnote is a contact line. LU1 (Qiang Lin without 2) 0 errors: last-author gap
  (O2); the recorded ["1", "2"] is as printed. ok.
- kuo2006 (6; grouped, slots from header): Kuo, Rong, Sih, Xu, Paniccia above Intel Corporation, Santa Clara (state
  only, country ""); Cohen above Intel Corporation, Jerusalem, Israel (IL); street lines, a mail stop and postal codes
  not recorded. KU1 (Cohen on G1) 3 errors. ok.
- lin2006 (4; printed, slots from header): blocks "1." / "2."; block 2 prints the university and a state, no city
  (locality ""), no country in either block. L06 (block 2 locality Rochester) 0 errors: substring of the org name
  (O3); "" is the precise form. ok.
- peng2014 (10; printed, slots from header): six blocks as printed; block 2 the SKL "and" Department chain at Tsinghua
  (unit chain); block 4 Dipartimento ... Ennio De Giorgi, Universita del Salento with I.N.F.N. Sezione di Lecce in
  more_orgs, Lecce, IT (street and postal code not recorded); block 6 CEMS, RIKEN with Saitama only (prefecture,
  locality "", committed RIKEN / Saitama precedent; PE1 locality Saitama 0 errors, review-only). Gianfreda 3, 4
  (PE3 without 4: 3 errors). PE2 (no more_orgs) 0 errors, review-only (O3). Dagger / asterisk symbols. ok.
- hamaoka2019 (8; prose): "The authors are with" NTT Network Innovation Laboratories, Nippon Telegraph and Telephone
  Corporation, Yokosuka, Japan: org as printed, maps by name to org_nippon_telegraph_and_telephone (lit_h05 form).
  HM1 (Minoguchi without P1) 3 errors. ok.
- kazama2016 (6; prose): P1 Kazama, Abe, Enbutsu (Device Technology Laboratories, NTT Corporation, Atsugi-shi); P2
  Umeki, Takenouchi (same) + clause P3 (NTT Network Innovation Labs, Yokosuka); P4 Miyamoto ("Labs." as printed).
  KZ1 (no clause) 2 errors (D361 coverage now catches the missing clause here); KZ2 (Abe on P2) 4 errors. ok.
- mcmanamon2009 (7; prose): seven one-author statements as recorded; Escuti "is with the North Carolina State
  University at Raleigh, Raleigh" (Q2); Watson Air Force Research Laboratory, Wright-Patterson AFB (lit_h36 form).
  "Steve Serati" vs list "Steven A. Serati": without the slot the name matches no slot (MC1 2 errors); slot 5 is the
  D287 nickname case (initials agree); MC4 slot 0 + `author_list_differs` also passes (0 errors) but slot 5 is the
  contract form. Heikenfeld / McManamon middle-initial differences matched by name. ok.
- voloshin2021 (9; printed): five blocks; block 3 MISiS with the postal code before the city (Moscow); block 4 MIPT,
  Dolgoprudny (region not recorded). Asterisk = equal contribution, dagger / double dagger = contact lines (symbols).
  VO1 (Dmitriev without 4) 3 errors. ok.
- laer2015 (4; grouped): one author line, then two unmarked blocks: Photonics Research Group, Ghent University-imec
  (en dash, D426 (5) kept as printed; maps to Ghent University + imec by alias), Belgium; Center for Nano- and
  Biophotonics, Ghent University, Belgium. No city printed (locality ""; LA2 "Ghent" passes as a substring, O3). G1 +
  G2 on all four is the D368 grouped form with committed precedent (Q5); LA1 (Van Laer on G1 only) 6 errors; LA3 (G2
  as `layout`) 8 errors. ok.
- fang2007 (7; printed, slots from header): block 1 University of California, Santa Barbara, then the department:
  org + campus Santa Barbara, no unit (lit_h77 fang2008a form); FA1 (unit added) 2 errors, so the department is not
  recordable today; FA2 (no campus) 0 errors, review-only. Blocks 2 / 3 Intel Corporation, Santa Clara, US and
  Jerusalem, IL (street lines and mail stop not recorded). ok (Q4).
- richter1986 (4; prose, slots from header): capitals author line split across the columns (first two names before
  the abstract, the last two after the footnotes in the extraction; order RICHTER, MANDELBERG, KRUGER, McGRATH
  confirmed by reading). "The authors are with" Laboratory for Physical Sciences, College Park (state only, country
  ""); street, postal code and the degree remark not recorded. RI1 / RI2 (two authors swapped) and RI3 (McGRATH
  removed) all 0 errors: author order and completeness of prose / header-slot papers are not checked (O4), so the
  order was verified by reading (Q9). ok.
- levy2024 (14; prose, slots from header): two Intel Labs statements (Hillsboro / Santa Clara), memberships stripped;
  the YAML order equals the printed line; P1 = Levy, Xuan, Sharma, Kim, Balamurugan, Jaussi; P2 the other eight.
  LV1 (Kim on P2) 4 errors. ok.
- phare2018 (5; printed): Columbia EE, New York; Cornell ECE, Ithaca; US. Shin "Min Chul Shin" vs list "Shin, Min
  Chul" matched. PH1 (Shin on 2) 2 errors; NEG (unprinted unit) 2 errors (negative control). ok.
- song2024c (5; printed single block with marker 1, D285): Harvard SEAS, Cambridge, USA. Kiyoul / list Ki Youl Yang
  matched. SO1 (Loncar without 1) 1 error. ok.
- lin2018 (12; printed, `p.2 header`): page 2 prints the marked line: Yi Lin, Browning, Timens, Geuzebroek,
  Roeloffzen, Hoekman, Geskus, Oldenbeuving, Heideman, Barry carry 1 (Dublin City University, School of Electronic
  Engineering, Dublin, Ireland); Fan 2, 3; Boller 3. Recorded as printed; the paper prints no LioniX marker for any
  author but Fan, and the text names no other affiliation for them, so nothing else is recordable (never infer).
  Printed order differs from the list (warning, D363). LI1 (Timens on 2) 2 errors; LI2 (no locator) 24 errors; LI3
  (Fan without 3) 2 errors. Note phrase "authors 4-9 carry marker 1" is imprecise: F1. ok.
- valicourt2017 (11; prose): P1 Nokia Bell Labs, Holmdel (de Valicourt, Chang, Eggleston, Melikyan, Dong); P2 Nokia
  Bell Labs, Murray Hill (Bolle, Kaneda, Earnshaw, Chen); P3 III-V Lab (en dash as printed), parent Alcatel-Lucent Bell
  Labs France not copied, Palaiseau, FR (Maho, Brenot); maps by alias to org_iii_v_lab. VA1 (parent in more_orgs) 0
  errors, review-only; the D426 parent rule (keyvaninia2012) gives the recorded form (Q3). VA2 (Dong on P2) 4 errors.
  ok.
- aspelmeyer2014 (3; per_author): each author above his block(s); Marquardt carries University of Erlangen-Nürnberg,
  Institute for Theoretical Physics and the "and" second block Max Planck Institute for the Science of Light, both
  Erlangen, DE (street and postal code not recorded). AS1 (Marquardt without G4) 1 error. ok.
- zheng2020a (5; partial): symbol blocks dagger / double dagger / perpendicular as printed. Majumdar prints asterisk,
  dagger, double dagger: the last author's segment is 12 normalized characters, shorter than the three symbol words,
  so ZH1 (Majumdar readable) gives 2 errors in both layers; `unreadable` is required (Q12). ZH2 (Dunham without the
  double dagger) 2 errors. Dunham vs list Scott T. Dunham matched. 1 `no_header`. ok as partial.
- cao2018 (18; printed): capitals author line, five blocks with unit chains as printed (Cambridge Graphene Centre,
  Engineering Department; county, province, street and postal codes not recorded). "GUO XIN" auto-matches list slot
  14 "Xin Guo" (family-name-first compatible form, D247); CA1 (slot 0) 1 error (D302), so no explicit slot is needed
  (Q10). CA2 (GUO XIN on 1) 2 errors. ok.
- bolotin2008 (8; partial, slots from header): text layer glues every marker; PDF layer prints author markers and the
  a / b / c block markers as superscripts but glues d and e to their first words. Blocks a and b print only
  "Departments of" Physics / Applied Physics and the org once after block c (shared org suffix); block c (Mechanical
  Engineering, Columbia University, New York, US) is recordable. BO1 (block a + Bolotin readable) 8 errors (unit and
  org not one segment; lit has no `pdf` basis), BO2 (block e + Hone on e) 7 errors, BO3 (Klima on a) 6 errors. Klima
  and Hone (c only) readable; authors 1, 2, 3, 5, 7, 8 unreadable is required. Re-record values in the note contain no
  address. 6 `no_header`, 2 rows. ok as partial (Q12).
- rahim2021 (7; partial): blocks a (Ghent University, Photonics Research Group, Department of Information Technology,
  Ghent, BE) and b (Ghent University, IMEC and Center for Nano- and Biophotonics, Ghent, BE) verified in the PDF layer.
  Block b as org Ghent University + more_orgs IMEC + unit Center for Nano- and Biophotonics matches the committed unit
  form of the centre; RA3 (the centre as a second more_orgs) 5 errors. Block c glued to an all-capitals word in both
  layers: RA1 (block c printed, Wohlfeil / Petousi on c) 6 errors with the c-block error in both layers; RA2 (c as
  `pdf`) 7 errors. Authors 3 / 4 unreadable required (Q7). RA4 (Hermans without b) 6 errors. 2 `no_header`. ok as
  partial.
- ma2018a (7 + 1; printed single block with marker 1): ETH Zurich, Institute of Electromagnetic Fields (IEF), Zurich,
  CH. Eight printed authors, seven in the list: Fedoryshyn is printed sixth and absent from the list: slot 0 +
  `author_list_differs` correct; MA1 (no slot) 1 error; MA2 (Fedoryshyn left out) 2 errors (Heni's marker run then
  absorbs the next name), so the record is required (Q12). ok.
- gao2023a (7; prose): "The authors are with" Advanced Micro Foundry Pte Ltd., Singapore (SG; the country name is
  printed). James Y. S. Tan vs list James Tan matched. ok.
- huang2006a (8; prose): ECE, Microelectronics Research Center, The University of Texas, Austin: org + campus Austin
  (D301; maps by alias to UT Austin); HU1 (no campus) 0 errors, review-only. ok.
- lee2018 (2; prose): IBM Thomas J. Watson Research Center, Yorktown Heights, US. LE1 (Dupuis without P1) 3 errors. ok.
- sun2016 (14; prose, slots from header): P1 Sun at UC Berkeley EECS (campus Berkeley) + clause P2 MIT EECS; P3
  University of Colorado, Boulder ECEE (campus Boulder) for Wade, Kumar, Pavanello, Shainline, Popovic; P4 MIT EECS for
  Georgas, Alloatti, Moss, Atabaki, Orcutt, Ram; P5 UC Berkeley EECS for Lin, Stojanovic. YAML order equals the
  printed line. The guest-editor remark names no author. SU1 (Lin on P4) 4 errors; SU2 (Sun without P2) 3 errors. ok.

## Extractor calls (verified)

1. kimble2008 mail code in `skip_between`: acceptable under the current rulings. D742 (coordinator ruling on the
   koos2007 secretariat code) and D916 (yariv2007 Caltech mail code, besse1994 location code) keep such codes verbatim
   in `skip_between`: verified against the gap, never stored in derived files (grep: only `headers.yaml`). A mail code
   is an internal routing code, not a street, building, postal code or P.O. box; the D244 scan accepts it, the
   "<postal box>" sentinel does not verify it (KI2), and without the span the block fails (KI1). The open owner-list
   item (a D410-style sentinel for mail / location codes, D742 / D916) still applies.
2. mcmanamon2009 "North Carolina State University at Raleigh" kept whole: confirmed. NC State is a single
   institution, so D301 campus does not apply (the D756 "at Berkeley" / "at Boulder" conversions concern
   multi-campus systems); MC2 (campus form) and MC3 (org without "at Raleigh") both pass review-only, but the campus
   form would read as a distinct campus and the whole string is as printed. Org round: alias to
   org_north_carolina_state_university. Serati slot 5: required (MC1) and the D287 nickname case.
3. valicourt2017 III-V Lab without the parent: confirmed (D426 keyvaninia2012 parent rule; VA1 review-only).
4. fang2007 block 1 org + campus without unit: confirmed (FA1: the department after the campus fails; fang2008a form).
5. laer2015 G1 + G2 on all four authors: confirmed (D368 grouped, one group above two blocks; LA1, LA3).
6. peng2014 RIKEN locality "" (prefecture only) and INFN Lecce in more_orgs: confirmed (PE1, PE2 review-only).
7. rahim2021 block b form and authors 3 / 4 partial: confirmed (RA1-RA3).
8. lin2018 marker 1 on authors as printed: confirmed (LI1); note wording fixed in F1. Order warning expected.
9. Author order of prose / header-slot papers: richter1986, levy2024, sun2016, kuo2006, lin2006, peng2014, fang2007,
   bolotin2008 all equal the printed order (read; the checker does not compare it, RI1-RI3).
10. cao2018 GUO XIN to slot 14 by name: confirmed (CA1).
11. hamaoka2019 org "Nippon Telegraph and Telephone Corporation": as printed, maps by name. Confirmed.
12. Partials: zheng2020a #5 (ZH1, window cause read in the code), bolotin2008 #1 #2 #3 #5 #7 #8 (BO1-BO3), ma2018a
    Fedoryshyn slot 0 (MA1, MA2), block2014 / lin2018 `p.2 header` (BL1, LI2): all confirmed.
13. No street, building, postal code, P.O. box or e-mail text anywhere in the batch, notes included. Confirmed.

## Fixes (exact YAML edits)

Note-only; the fixed file passes `check` with 0 errors / 2 warnings (unchanged) and byte-identical `header_rows.csv`,
`compare.csv` and `unmapped_orgs.csv` (probe FIX_W).

- F1 lin2018 note (headers.yaml line 267): marker 1 is printed on ten authors (header positions 1-9 and 12), not on
  "authors 4-9"; the range matches neither the printed positions nor the list slots. Replace
  `printed author order differs from the author list; authors 4-9 carry marker 1 as printed;`
  with
  `printed author order differs from the author list; every author except Fan and Boller carries marker 1 (Dublin City University) as printed;`

## Observations (no YAML change)

- O1 kimble2008: the mail code stays verbatim in `skip_between` per D742 / D916; it joins the owner-list question on a
  sentinel for mail / location codes (yariv2007, besse1994, koos2007, papp2014).
- O2 Checker gap: the last author's marker run is checked only as a prefix (`exact=False`) within 12 normalized
  characters. A recorded subset passes (LU1 luo2019a Qiang Lin ["1"] 0 errors) and long symbol runs fail (ZH1
  zheng2020a). Both batch records are correct; zheng2020a #5 is a re-record candidate after a window fix.
- O3 Known review-only gaps reconfirmed: locality as a substring of the org name (L06, LA2), country recorded empty
  where printed (GA1, KI3), dropped more_orgs or parent (PE2, VA1), campus omission (FA2, HU1), prefecture as locality
  (PE1).
- O4 Author order and completeness of prose / header-slot papers are not compared with the printed line (RI1-RI3 all 0
  errors, as D756 O2 and D916 h86 O3): batch order verified by reading.
- O5 mcmanamon2009 MC4: `slot: 0` + `author_list_differs` for Serati also passes; D287 makes slot 5 the right form.

## Lists for the coordinator

- Re-record list: zheng2020a #5 (both University of Washington blocks, after the window fix), bolotin2008 #1 #2 #3 #5
  #7 #8 (values in the note; after the glued-marker and shared-org-suffix fixes), rahim2021 #3 #4 (ADVA Optical
  Networking, Berlin, DE; after the glued-marker fix).
- Org round (12 unmapped strings, 30 rows): Boulder Nonlinear Systems, Inc.; Exciting Technology LLC; I.N.F.N. Sezione
  di Lecce; Intel Labs (14 rows); Kent State University (unit Liquid Crystal Institute); National University of Science
  and Technology (MISiS); North Carolina State University at Raleigh (alias to the existing NC State id); Universita
  del Salento; University of Cincinnati; University of Florida; Washington University (two units, 7 rows).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE_W | none | 0 errors, 2 warnings; derived files byte-identical | batch as written |
| KI1 / KI2 / KI3 | no skip_between / "<postal box>" sentinel / country "" | 2 / 2 / 0 errors | verbatim span required; O3 |
| MC1 / MC2 / MC3 / MC4 | Serati no slot / NCSU org + campus Raleigh / org without "at Raleigh" / Serati slot 0 | 2 / 0 / 0 / 0 errors | slot required; review-only forms |
| VA1 / VA2 | III-V Lab parent in more_orgs / Dong on P2 | 0 / 4 errors | review-only; subject verified |
| FA1 / FA2 | department as unit / no campus | 2 / 0 errors | unit not recordable; O3 |
| LA1 / LA2 / LA3 | Van Laer G1 only / G1 locality Ghent / G2 as layout | 6 / 0 / 8 errors | grouped form verified; O3 |
| PE1 / PE2 / PE3 | RIKEN locality Saitama / no INFN more_orgs / Gianfreda without 4 | 0 / 0 / 3 errors | O3; markers verified |
| RA1 / RA2 / RA3 / RA4 | block c printed / block c pdf / centre as more_orgs / Hermans without b | 6 / 7 / 5 / 6 errors | partial required; block b form verified |
| LI1 / LI2 / LI3 | Timens on 2 / no p.2 locator / Fan without 3 | 2 / 24 / 2 errors | markers and locator verified |
| BL1 / BL2 | no p.2 locator / Dulal on 1 | 8 / 3 errors | locator verified |
| RI1 / RI2 / RI3 | swap 3-4 / swap 2-3 / drop McGRATH | 0 / 0 / 0 errors | O4: order checked by reading |
| CA1 / CA2 | GUO XIN slot 0 / GUO XIN on 1 | 1 / 2 errors | name match verified |
| ZH1 / ZH2 | Majumdar readable / Dunham without double dagger | 2 / 2 errors | partial required (O2) |
| BO1 / BO2 / BO3 | block a + Bolotin / block e + Hone / Klima on a | 8 / 7 / 6 errors | partial required |
| MA1 / MA2 | Fedoryshyn no slot / Fedoryshyn removed | 1 / 2 errors | slot 0 record required |
| KZ1 / KZ2 | clause P3 removed / Abe on P2 | 2 / 4 errors | clause and subjects verified |
| SU1 / SU2 | Lin on P4 / Sun without P2 | 4 / 3 errors | subjects and clause verified |
| QI1 / KU1 / AS1 / LV1 / VO1 / PH1 | present address as affiliation / Cohen on G1 / Marquardt without G4 / Kim on P2 / Dmitriev without 4 / Shin on 2 | 2 / 3 / 1 / 4 / 3 / 2 errors | cue, groups, markers, subjects verified |
| HM1 / LE1 / SO1 | one author without the shared block | 3 / 3 / 1 errors | coverage verified |
| L06 / LU1 / HU1 / GA1 | lin2006 locality Rochester / Qiang Lin without 2 / no campus / Singapore country "" | 0 / 0 / 0 / 0 errors | O2, O3 |
| NEG | unprinted unit on phare2018 | 2 errors | negative control |
| FIX_W | F1 applied | 0 errors, 2 warnings; derived files byte-identical | fix safe |
