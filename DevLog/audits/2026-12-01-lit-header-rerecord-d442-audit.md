---
title: Fresh-context audit of the lit header re-record after the D886 checker fixes (21 papers in 17 batches)
date: 2026-12-01
mode: read-only on the batches (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; probe checks run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; the one repo command was the requested `check all --corpus lit --dry-run`; aggregate and the people build not run; no network; no git commands that change state)
scope: uncommitted headers.yaml changes in lit_h05, lit_h16, lit_h17, lit_h20, lit_h21, lit_h25, lit_h30, lit_h32, lit_h39, lit_h44, lit_h54, lit_h65, lit_h67, lit_h70, lit_h74, lit_h81, lit_h83 and their derived files; both header contracts (lit incl. the 2026-12-01 bullets on present-address cues, "Also at", bullets); DevLog-011 D442, D886 (with D366, D352, D779, D882); format from the lit_h81 audit
verdict: GO. All 21 changed entries match the printed headers (0 wrong, 0 imprecise; 22 blocks added, 31 author slots changed, 31 rows added). Two completeness fixes outside the changed set (F1 raghunathan2025, F2 xiong2012: same dagger Present affiliation / Current address pattern as stanton2020, not re-recorded); one open item (O1 qu2024 bracketed symbols, author-to-block link not machine-checked)
---

# Lit header re-record audit: D442 cues, "Also at", bullets (2026-12-01)

## Scope

21 papers re-recorded after the D886 checker changes: 19 present-address papers (`role: present_address` blocks
replacing `dropped_markers` entries or ignored symbol marks), dory2019 block 2 ("Also at", additional affiliation)
and shacham2008 (prose statements now readable after the bullet fix). yu2025a ("Currently working at", lit_h46)
stays unchanged, as briefed. Restricted corpus: this record names only authors, orgs, units, cities and countries;
no street, building, postal, box or contact text is copied (such spans are named by type only).

## Method

- Every changed paper printed with `uv run --offline python scripts/ofc_headers.py show <batch> --corpus lit --codes
  <id> --pdf` (21 papers plus yu2025a); output kept in the scratchpad `rerecord_audit/show/` only. Each cue line read in
  both layers (text.md and PDF superscripts).
- Per changed entry: cue wording and its marker, which authors carry the marker (printed run after each name), block
  fields (org, unit, campus, locality, country), role, locator, note; `git diff` checked for any change beyond the
  needed note / block / marker edits.
- Derived files: `check_stamp.txt` sha256 equals `headers.yaml` in all 17 batches; `header_rows.csv` gains exactly 31
  rows for the changed papers (27 present_address, 1 additional, 3 primary for shacham2008); `compare.csv` flips
  `present_address` to true for the 27 re-recorded slots, dory2019 #10 gains the UC Davis org (2 orgs), shacham2008
  #1-#3 `no_header` -> `recorded`. Other `header_rows.csv` diff lines (kittlaus2016, langrock2006, fang2011a,
  kim2015a, gringeri2010 and others) change only `org_ids` / `match_basis` (registry updates since the last stamp), not
  any header field.
- Address / contact scan of all 75 added diff lines (3+-digit numbers after removing ISO dates and D-numbers, contact
  sign, URL, street, road, avenue, drive, boulevard, lane, suite, building, room, hall, box, mail, phone, fax, cedex,
  and every street / building / postal token printed in these 21 headers by its printed spelling). Hits: type words in
  notes only ("street address(es)", "building name(s)") and the name Marina Radulaski. The district Sarıyer appears in
  the shtyrkova2019 and li2018b notes as D366 requires (district printed before the city goes to the note).
- `uv run --offline python scripts/ofc_headers.py check all --corpus lit --dry-run`: errors 0, warnings 143 (the D886
  baseline); papers ok 1792 / partial 56 / unreadable 22; rows 17216; present-address rows 154.
- Probes on scratch copies (`rerecord_audit/probes/probe.py`, 16 variants, dry runs): negative variants confirm the
  checker verifies the new records (beeck2021 without `role` -> cue error; dory2019 with `role: present_address` ->
  missing-cue error; pernice2012b wrong city -> error; shacham2008 marker swap -> statement-subject errors;
  stanton2020 without the dagger on Moody -> marker-run errors). Fix variants F1 / F2 pass with 0 errors (F2 keeps the
  1 pre-existing lit_h75 warning). qu2024 variants: see O1.
- Completeness sweep: every lit `headers.yaml` grepped for notes / `dropped_markers` still describing a Current
  address / Current affiliation / Present affiliation / Also at cue as unsupported.

## Per-paper findings

| batch | paper | change | printed | finding |
|---|---|---|---|---|
| lit_h05 | beeck2021 | block 3 present address; Van Laer 1,2,3 | "3Current address:" Chalmers University of Technology, Department of Microtechnology and Nanoscience, Gothenburg, Sweden; Van Laer 1,2,3 | ok |
| lit_h16 | ji2017 | blocks 3, 4 present addresses; Barbosa 2,3; Cardenas 2,4 | 3: Instituto de Física, Universidade Estadual de Campinas, Campinas, SP, Brazil; 4: The Institute of Optics, University of Rochester, Rochester, New York, USA | ok (state SP and postal codes left out, noted) |
| lit_h16 | koyaz2026 | block 2 present address; Yakar 1,2 | Deutsches Elektronen-Synchrotron DESY, (street), Hamburg, Germany; Yakar 1, 2, † (dagger = equal contribution, symbol ignored) | ok (street left out, noted) |
| lit_h17 | kuyken2011 | block 4 present address; Liu 2,4 | OFS Labs, (street), Somerset, New Jersey, USA | ok (org unmapped; org round) |
| lit_h20 | stanton2020 | block † present address; Moody 1,† | "†Current affiliation:" Department of Electrical and Computer Engineering, University of California, Santa Barbara, USA | ok (org + campus form as block 3) |
| lit_h21 | zhang2025c | block 2 present address; Pajković 1,2 | "Present affiliation is with ASML, Veldhoven, The Netherlands" | ok |
| lit_h25 | poulton2017 | block 4 present address; authors 1, 4, 6, 8 carry 4 | "Current Affiliation is Analog Photonics", (street), Boston, MA, USA; Poulton, Su, Timurdogan, Vermeulen 1,4 | ok |
| lit_h30 | jung2020 | block 2 present address; Kim 1,2 (+4 contact kept dropped) | Electrical and Electronic Convergence Department, Hongik University, Sejong, South Korea | ok (org unmapped) |
| lit_h32 | purnawirman2017 | block 4 present address; Bradley 1,4 | Department of Engineering Physics, McMaster University, (street), Hamilton, Ontario, Canada | ok |
| lit_h39 | li2018 | block 2 present address; Ríos 1,2 | Department of Materials Science & Engineering, Massachusetts Institute of Technology, Cambridge, Massachusetts, USA | ok |
| lit_h44 | liu2020b | block 3 present address; Guo 1,3 | Key Laboratory of Specialty Fiber Optics and Optical Access Networks, Shanghai University, Shanghai, China (across a line break) | ok |
| lit_h54 | zamek2011 | block 2 present address; Feng 1,2 | "Current Address:" Department of Electrical Engineering, California Institute of Technology, Pasadena, CA, USA | ok |
| lit_h65 | schall2016 | block 2 present address; Sagade 1,2 | Centre for Advanced Photonics and Electronics, Department of Engineering, University of Cambridge, (street), Cambridge, UK | ok |
| lit_h67 | cardenas2009 | block 2 present address; Robinson 1,2 | Department of Chemistry and Chemical Biology, Harvard University, Cambridge, MA. (no country) | ok (country empty, noted) |
| lit_h67 | pernice2012a | block 2 present address; Pernice 1,2 | Institute of Nanotechnology, Karlsruhe Institute of Technology, Eggenstein-Leopoldshafen, Germany | ok (paper stays partial: Chi Xiong unmarked, unchanged) |
| lit_h70 | shtyrkova2019 | block 4 present address; Magden 1,4 | Koç University, College of Engineering, Department of Electrical and Electronics Engineering, (street), Sarıyer, Istanbul, Turkey | ok (org before unit chain, district in note, D366) |
| lit_h70 | li2018b | blocks 3, 4 present addresses; authors 2, 3, 9, 10 carry 3, author 4 carries 4 | 3: Analog Photonics LLC, Boston, MA, USA; 4: Department of Electrical and Electronics Engineering, Koç University, Sarıyer, İstanbul, Turkey | ok (locality İstanbul as printed) |
| lit_h74 | feldmann2021 | block 3 present address; Youngblood 2,3 | Department of Electrical and Computer Engineering, University of Pittsburgh, (street), Pittsburgh, PA, USA | ok |
| lit_h81 | pernice2012b | block * present address, locator p.1 footnote; Pernice 1,* | page-1 footnote after the abstract: Institute of Nanotechnology, Karlsruhe Institute of Technology, Karlsruhe, Germany | ok (locator correct: bottom-of-page footnote) |
| lit_h83 | dory2019 | block 2 additional affiliation (role default); Radulaski 1,2 | "2Also at:" Electrical and Computer Engineering, University of California, Davis, CA, USA | ok (role affiliation, campus Davis) |
| lit_h83 | shacham2008 | status partial -> ok; 3 authors readable | bullet statements: A. Shacham is with Aprius Inc., Sunnyvale; K. Bergman with Department of Electrical Engineering, Columbia University, New York; L.P. Carloni with Department of Computer Science, Columbia University, New York (no country) | ok (blocks unchanged) |
| lit_h46 | yu2025a | unchanged | "a)Currently working at Samsung Display Co., Ltd." | correctly unchanged (cue not in the D886 list) |

Notes: all 21 rewritten notes describe the record correctly, cite D442 / D886 and drop the old "to re-record" text and
the printed block values that the old notes carried; no stale "not supported" wording remains in the changed entries.

## Counts

| scope | papers | blocks added | author slots changed | rows added | ok | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| changed set | 21 | 22 (21 present address, 1 additional) | 31 (27 present-address slots, 1 additional, 3 shacham2008) | 31 | 21 | 0 | 0 |

- Slot count by paper: beeck2021 1, ji2017 2, koyaz2026 1, kuyken2011 1, stanton2020 1, zhang2025c 1, poulton2017 4,
  jung2020 1, purnawirman2017 1, li2018 1, liu2020b 1, zamek2011 1, schall2016 1, cardenas2009 1, pernice2012a 1,
  shtyrkova2019 1, li2018b 5, feldmann2021 1, pernice2012b 1, dory2019 1, shacham2008 3.
- Privacy findings: 0. Check: 0 errors / 143 warnings (all batches); stamps current in all 17 batches.
- Completeness: 3 committed papers outside the changed set still carry a D442-cue block as "not recorded"
  (raghunathan2025, xiong2012, qu2024); 2 are recordable now (F1, F2), 1 needs a checker look (O1).

## Fixes

F1 (lit_h27, raghunathan2025; same pattern as stanton2020: dagger to a "Present affiliation" line, printed "Google
Quantum AI, Santa Barbara, (postal code), US"). Probe: 0 errors / 0 warnings.

    note: "arXiv preprint; author line printed in capitals; asterisk marks the corresponding author; the dagger on author 5 points to a line with the cue Present affiliation: a present address (checker 2026-12-01, D442 / D886), re-recorded <date>; state and postal codes not recorded"
    # insert after the marker "2" block:
        - {marker: "†", basis: printed, role: present_address, org: "Google Quantum AI", locality: "Santa Barbara", country: "US"}
    # author 5:
        - {name: "CHAITALI JOSHI", markers: ["1", "†"]}

F2 (lit_h75, xiong2012; dagger on author 2 to a "Current address" line printed directly under block 1, before the
abstract, so default locator `p.1 header`; Institute of Nanotechnology, Karlsruhe Institute of Technology,
Eggenstein-Leopoldshafen, Germany). Probe: 0 errors / 1 warning (the pre-existing lit_h75 warning).

    note: "no author list in the literature cache (slots from the header, D352); block 1 printed with marker 1 (D285); asterisk marks the corresponding author; the dagger on author 2 points to a line with the cue Current address: a present address (checker 2026-12-01, D442 / D886), re-recorded <date>; state and postal codes not recorded"
    # insert after the marker "1" block:
        - {marker: "†", basis: printed, role: present_address, org: "Karlsruhe Institute of Technology", unit: "Institute of Nanotechnology", locality: "Eggenstein-Leopoldshafen", country: "DE"}
    # author 2:
        - {name: "Wolfram H. P. Pernice", markers: ["1", "†"]}

Then `check lit_h27 --corpus lit` and `check lit_h75 --corpus lit` (write runs) to refresh the derived files.

## Open items (no fix required here)

- O1 qu2024 (lit_h27): authors 6 and 8 carry bracketed symbols "[+]" / "[++]" pointing to two "Current address" lines
  (LIGENTEC SA, Corbeil-Essonnes, France; Soitec SA, Bernin, France) printed between blocks 2 and 3. A scratch record
  (blocks `+` / `++` with `role: present_address`, El Dirani ["2", "+"], Sciancalepore ["2", "++"]) passes with 0
  errors, and the checker verifies the block text, cue and city (negative probes fail as expected), but a swapped
  assignment (El Dirani "++", Sciancalepore "+") also passes: "+" is not read as a marker token, so the author-to-block
  link would rest on reading alone. Owner choice: record by reading (the printed run is unambiguous) or wait for
  marker-token support.
- O2 The D886 entry counts "21 committed papers with unrecorded Current-address footnotes"; this sweep finds 23 cue
  papers in total (19 re-recorded, yu2025a, F1, F2, O1). Count only; no record affected.

## Verdict

GO for the 21 re-recorded entries as written. Apply F1 and F2 to finish the series; O1 for the owner.
