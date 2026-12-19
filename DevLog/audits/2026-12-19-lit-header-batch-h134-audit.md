---
title: Fresh-context audit of the lit author-affiliation batch lit_h134 (21 papers)
date: 2026-12-19
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps, probe copies and logs; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected, one base directory per probe; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h134/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts; DevLog-011; committed batches as precedents
verdict: GO, no required fix; N1 and N2 optional note-only edits (CSV files byte-identical); 160 of 160 slots recorded; 195 rows; 0 wrong names, slots, markers, units, places, countries or roles
---

# Lit header batch audit: lit_h134 (2026-12-19)

## Scope and method

- 21 papers, all `ok`; 8 `slots_from_header`; 160 authors / slots, 47 blocks, 195 rows. Paper order equals papers.csv.
- Every paper printed with `ofc_headers.py show lit_h134 --corpus lit --codes <id> --pdf` (dumps in the session
  scratchpad `h134_audit/show/`) and compared field by field in the text layer and the PDF layer.
- Probes on scratch copies (`h134_audit/probe.py`, `mk.py`, `run.sh`), each probe in its own LIT_BASE so the
  cross-batch duplicate check (D176 f) does not fire. BASE: 0 errors, 1 warning (campenhout2007 explicit slot 2);
  header_rows.csv, compare.csv, unmapped_orgs.csv and check_stamp.txt byte-identical to the batch; check_stamp matches
  headers.yaml (sha256 82a17348...); batch md5 unchanged after the audit.
- Address / contact scan of all six batch files: no street, building, business park, campus site, district, postal
  code, P.O. box, e-mail, phone or URL in any field, note or derived row. Notes use only type words ("street address",
  "postal code", "P.O. box", "a building name", "a business-park name", "a site name on the university campus",
  "a district"); no printed address token appears.

## Counts

| field | ok | to fix |
|---|---|---|
| name / slot / order (160) | 160 | 0 |
| markers incl. dropped (160 authors) | 160 | 0 |
| blocks: org, more_orgs, campus, unit (47) | 47 | 0 |
| blocks: locality, country, role, basis (47) | 47 | 0 |
| notes (21) | 19 | 2 optional (koos2007a N1, roberts2005 N2) |

- Rows: primary 175, additional 19, present address 1; basis printed 134, single 27, layout 23, grouped 11; grade A 172,
  grade B 23 (rakowski2018 layout block); match name 134, alias 25, ror:no_parenthetical 12, ror 2, unmapped 22
  (10 org strings, 11 org / unit lines in unmapped_orgs.csv).
- Header-slot counts, counted on the page (8 papers, 59 names): claps2003 5, bradley2009 8, kono2007 4, turner2008 4,
  liu2010c 11, deubel2004 6, saha2013 10, roberts2005 11 (8 + 3 in two groups). All agree with the YAML and the notes.

## Findings per paper

- koos2007a (5, list): one unmarked block, institute before University of Karlsruhe, Karlsruhe, DE. Rows ok. Note: N1.
- claps2003 (5, header): one unmarked block; "University of California, Los Angeles" then the city Los Angeles and
  USA: campus + locality Los Angeles (D301), maps to the UCLA org; without the campus the rows go unmapped (probe
  CL_nocampus). ok.
- bradley2009 (8, header): markers 1 / 2 as printed (asterisk on author 1 = contact). Block 1 group + MESA+ institute,
  University of Twente, Enschede, NL. Block 2: see ruling 4. ok.
- chen2019a (6, list): both blocks Stevens Institute of Technology (Department of Physics; Center for Quantum Science
  and Engineering), Hoboken, US; every author 1,2. Street address and state absent. ok.
- kono2007 (4, header): one unmarked block, Division of Media and Network Technologies, Hokkaido University, Sapporo,
  JP. ok.
- xiong2011a (7, list): authors 1-3 print 1,3 / 1,3 / 2,3; marker 3 is the equal-contribution line, correctly in
  `dropped_markers` (probe XI_nodrop: 2 errors without it). Yale New Haven US; MIT EECS Cambridge US. ok.
- turner2008 (4, header): Cornell ECE (1) and AEP (2), Ithaca, US; markers 1 / 2 / 2 / 1. ok.
- wolf2017 (4, list): three blocks as printed (two University of Freiburg unit chains with IMTEK, Fraunhofer IPM),
  Freiburg, DE; markers 1,2 / 1,3 / 2 / 1,3. ok.
- liu2010c (11, header): 11 names over three lines, author 10 (Geert Morthier) split; markers 1 x7, 2 x2, 3 x1 as
  printed. Block 1 group + INTEC department, Ghent University-IMEC (dash form, D426), Gent, BE; block 2 COBRA,
  Technische Universiteit Eindhoven, NL (Postbus not recorded); block 3: see ruling 6. ok.
- pfeiffer2017a (8, list): EPFL Lausanne CH (1), TUM München DE (2, author 2 only). ok.
- deubel2004 (6, header): see ruling 3. Blocks 1-4 unit chains as printed (block 4 "Department of Physics and School of
  Optics:CREOL & FPCE", University of Central Florida, Orlando, US). ok.
- warren2019 (1, list): single author, TriLumina Corporation, Albuquerque, US (state not recorded). ok.
- xie2019 (8, list): one unmarked block, UCSB ECE; campus and locality Santa Barbara, US (D301, D461 form). ok.
- brasch2016a (4, list): one unmarked block, EPFL (Ecole form as printed) with Institute of Physics, Lausanne, CH. ok.
- liu2007a (7, list): see ruling 7. ok.
- guan2013 (11, list): see ruling 8. Markers 1 / 1 / 1 / 2 / 1 / 3 x5 / 1 as printed. ok.
- haq2020a (7, list): see ruling 9. Blocks 1 and 2 Ghent University-IMEC (Photonics Research Group) and Ghent
  University (Center for Nano- and Biophotonics), Ghent, BE. ok.
- saha2013 (10, header): 10 names over four lines; markers 1,2,4 (Lamont), 2,4 (Lipson), 1,4 (Gaeta) read in both
  layers. PicoLuz, LLC, Jessup, US; Kavli Institute at Cornell for Nanoscale Science as a Cornell unit. ok.
- campenhout2007 (10, list): see ruling 1. Block 1 prints the org before the unit (Ghent University-IMEC, Photonics
  Research Group); block 2 INL + Ecole Centrale de Lyon, Ecully; block 3 CEA-DRT/LETI, Grenoble (cedex dropped);
  block 4 TRACIT Technologies, Grenoble (business park and street not recorded). ok.
- roberts2005 (11, header): see ruling 5. Note: N2.
- rakowski2018 (23, list): see ruling 2. ok.

## Rulings on the extractor's calls

1. campenhout2007 explicit slot 2, "P. Rojo-Romeo" vs "Pédro Rojo Romeo": confirmed. Same initial, family name
   hyphenated vs spaced: a D287 name-part variant; without the slot the checker fails (CA_noslot, 2 errors). This is the
   batch's one warning, as intended.
2. rakowski2018: confirmed. The imec line is unmarked and the only printed mark (asterisk on author 1) points to the
   "now with GlobalFoundries – USA" span on the same line: the lit_h115 schuck2013a / lit_h81 form (unmarked block
   `layout`, grade B; `*` block `printed`, `present_address`). Author 1 gets imec as primary plus the present address
   (verified in header_rows.csv). Locality empty and country US are correct (no city printed). Role affiliation fails
   (RK_aff, 4 errors). `basis: single` also passes (RK_single, the D727 checker gap seen in h133 MA_single) but would
   claim grade A for an inferred grouping.
3. deubel2004: confirmed. Page 1 of text.md and the PDF print the standfirst paragraph first, then title, author line
   and blocks; the checker finds the header on p.1 with the default locator. 6 names in two lines, markers 1 / 1 / 2 /
   3 / 3,4 / 5. Block 5 "Ames Laboratory and Department of Physics and Astronomy, Iowa State University": Ames
   Laboratory as org, Iowa State University in `more_orgs`, the department dropped (D288; committed precedent lit_h106,
   Tyndall National Institute and the Department of Physics of University College Cork). A D367 structured member
   `{org: "Iowa State University", unit: "Department of Physics and Astronomy", locality: "Ames", country: "US"}` also
   passes (DE_struct, 0 errors; only the unit column of one row changes). Not a fix: D288 is the stated rule for this
   print shape and the precedent follows it.
4. bradley2009 block 2: confirmed. "FOTON Laboratory, CNRS UMR 6082 / PERSYST Platform, University of Rennes 1 /
   ENSSAT": FOTON as org with CNRS and University of Rennes 1 in `more_orgs`, UMR number, platform and school not
   recorded; identical to the committed lit_h28 and lit_h66 blocks (D285). FOTON as a unit of Rennes fails (BR_unit, 2
   errors: not contiguous). All three map (FOTON and Rennes 1 by alias, CNRS by name).
5. roberts2005: confirmed. No markers; 8 names over two lines above the BlazePhotonics line, 3 names above the
   Department of Physics, University of Bath line: `grouped` (D368), G1 / G2. Moving Birks to G1 fails (RO_swap, 2
   errors). Both blocks Bath, GB; the campus site and district are absent from every field.
6. liu2010c block 3: confirmed. "Université de Lyon; Institut des Nanotechnologies de Lyon INL-UMR5270, CNRS, Ecole
   Centrale de Lyon, Ecully": four organizations, UMR code not copied; identical to lit_h74, the same four-org shape as lit_h88 / lit_h29.
7. liu2007a: confirmed. Block 1 ends "Cambridge, MA" plus a postal code, block 2 "Bethlehem PA" plus a postal code:
   no country printed, country "" on both (LI_us fails, 2 errors). Author 6 "Thomas / L. Koch" split across lines.
8. guan2013: confirmed. Block 1 "University of California, Davis, CA": campus + locality Davis (D301), maps to the UC
   Davis org. Blocks 2 and 3 "Bell Laboratories, Alcatel-Lucent": org Alcatel-Lucent, unit Bell Laboratories, as
   lit_h86 / lit_h87. Bell Laboratories as org with Alcatel-Lucent in `more_orgs` passes (GU_bellorg) but adds an
   unmapped "Bell Laboratories" row per author; the committed form is kept.
9. haq2020a block 3: confirmed. "Tyndall National Institute, University College Cork, <building>, Cork, Ireland":
   parent not copied, building not recorded and not named in the note; the committed loi2019 form (lit_h16, lit_h92,
   lit_h89). Adding University College Cork passes (HA_ucc) but departs from that precedent.
10. xiong2011a marker 3: confirmed as "These authors contributed equally" (dropped, reason equal contribution).
11. Unmapped strings (org round, no YAML change), all printed as recorded: "Ames Laboratory" (1 row), "BlazePhotonics
    Ltd" (8), "CEA-DRT/LETI" (2; registry has org_cea_leti), "Forschungszentrum Karlsruhe in der Helmholtz-Gemeinschaft"
    (2; not an alias of the Karlsruhe Institute of Technology without a lineage decision), "Fraunhofer Institute for
    Physical Measurement Techniques IPM" (2), "Iowa State University" (1), "PicoLuz, LLC" (1), "TRACIT Technologies" (1),
    "TriLumina Corporation" (1), "Universität Karlsruhe (TH)" (3 rows over two units; registry has
    org_university_of_karlsruhe, which koos2007a maps by name: alias candidate).

## Fixes

No required fix.

- N1 (optional) koos2007a note: author 3 has the same list-form difference as author 1. Replace

      author 1 printed C. Koos, author list Christian G. Koos;

  with

      authors 1 and 3 printed C. Koos and C. Poulton, author list Christian G. Koos and Christopher G. Poulton;

- N2 (optional) roberts2005 note: block 2 prints the same district before Bath. Replace

      a district before the city (not recorded)

  with

      a district before the city, block 2 the same district (not recorded)

N1 + N2 (probe NOTEONLY): 0 errors, 1 warning, 195 rows; header_rows.csv, compare.csv and unmapped_orgs.csv
byte-identical. If applied, rerun `check lit_h134 --corpus lit` so check_stamp.txt matches the YAML.

## Observations (no YAML change)

- O1 The 8 `slots_from_header` papers have no metadata author list; the merge treats such slots as flagged (D352).
- O2 Checker gaps: `single` accepted for a block next to a marked present-address block (RK_single, D727 class); a
  locality equal to the printed country name is accepted ("USA" for the GlobalFoundries block, RK_loc, 0 errors), a
  new instance next to the h133 PA_jer gap; an empty country accepted where one is printed (DE_loc4). Owner list for
  the checker.
- O3 deubel2004 block 5 could carry the Iowa State department under D367 (ruling 3). If the coordinator prefers D367
  over D288 for "Lab and Department of X, University" prints, it is a rule change across lit_h106 and this batch, not a
  batch fix.

## Probe table

| probe | change | result |
|---|---|---|
| BASE | none | 0 errors, 1 warning; derived files byte-identical |
| NOTEONLY | N1 + N2 | 0 errors, 1 warning; three CSV files byte-identical |
| CA_noslot | campenhout2007 slot 2 removed | 2 errors |
| XI_nodrop | xiong2011a author 3 dropped marker removed | 2 errors |
| LI_us | liu2007a block 2 country US | 2 errors |
| RK_aff | rakowski2018 `*` block role affiliation | 4 errors |
| RK_single / RK_loc | imec basis single / GlobalFoundries locality "USA" | 0 / 0 errors (checker gaps, O2) |
| DE_struct | deubel2004 Iowa State as D367 member with the department | 0 errors (ruling 3) |
| DE_loc4 | deubel2004 block 4 country empty | 0 errors (gap, O2) |
| BR_unit | bradley2009 FOTON as unit of Rennes 1 | 2 errors |
| RO_swap | roberts2005 Birks on G1 | 2 errors |
| GU_bellorg | guan2013 Bell Laboratories as org | 0 errors, extra unmapped row (ruling 8) |
| HA_ucc | haq2020a University College Cork added | 0 errors, departs from precedent (ruling 9) |
| CL_nocampus | claps2003 campus removed | 0 errors, 5 rows unmapped |
| LC_nodash | liu2010c org Ghent University only | 0 errors (not used) |

## Verdict

GO. Every name, slot, marker, unit, place, country and role matches the page in both layers; the extractor's named calls
(campenhout2007 slot, rakowski2018 layout + present address, xiong2011a dropped marker, liu2007a empty country,
deubel2004 late header and block 5, bradley2009 FOTON, haq2020a parent, guan2013 Bell Laboratories, the 10 unmapped
strings) hold against the source and the committed precedents. No address or contact data anywhere in the batch.
N1 and N2 are optional note edits.
