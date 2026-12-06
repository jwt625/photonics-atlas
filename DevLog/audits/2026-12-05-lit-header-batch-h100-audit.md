---
title: Fresh-context audit of the lit author-affiliation batch lit_h100 (3 papers)
date: 2026-12-05
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h100/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts; DevLog-011 (D288 via the OFC contract, D301, D366, D368, D442, preprint rule 8, D461, D599, D659, D742, D1066); precedents lit_h14 shoaa2025, lit_h65, lit_h24 yang2018, lit_h41, lit_h42 yi2024, lit_h47, lit_h50, lit_h54, lit_h70; format from the lit_h99 audit
verdict: GO, no required fix; 28 slots audited, 28 recorded; 32 rows; 0 wrong fields; 0 missed rows; 0 privacy findings; 3 checker observations (O1 known, O2 / O3 permissive checks)
---

# Lit header batch audit: lit_h100 (2026-12-05)

## Scope

Batch lit_h100: 3 papers, vitali2023 (Photonics Research 2023, numbered blocks, 11 authors), wang2024d (registered
as Science Advances 2024; cached text is the arXiv preprint, numbered blocks, 9 authors), zhou2025b (Nanophotonics
2025, De Gruyter footnote layout, 8 authors). All have a metadata author list (`n_authors_meta` 11 / 9 / 8) and a
local PDF. Restricted corpus: this record names only authors, orgs, units, cities, districts and countries; no paper
text is quoted, and no contact, street, building, campus-address or postal text is copied.

## Method

- `uv run --offline python scripts/ofc_headers.py show lit_h100 --corpus lit --codes <id> --pdf` per paper; output in
  the session scratchpad `h100_audit/show/` only. Page 1 holds the whole header in all three papers (no cover page).
  `grep` of each full `text.md` for present-address / also-with / now-with cues: only the vitali2023 block 4 cue.
- Per slot: printed name and order vs `headers.yaml`, `compare.csv` and the `show` author list; markers in both
  layers; block fields (org / unit / locality / country) as printed; role; locator; basis; notes.
- Registry: `data/registry/organizations.csv` and `org_aliases.csv` for the two unmapped strings and the PKU forms.
- Address / contact scan of `headers.yaml` and every derived file: every 3+-digit token, all printed postal codes of
  the three headers (by their printed digits, not repeated here), the printed campus / campus-address / ward strings,
  street, road, avenue, suite, room, box, P.O., building, cedex, contact sign, URL, mail, phone, fax, ORCID. Hits: only
  years 2023 / 2024 / 2025 (source ids) and "368" (D368 in a note); the notes name the type of omitted text only
  ("a campus site name", "a campus address and a ward") and the Hong Kong districts Shatin, Clear Water Bay and
  Kowloon (D366 districts, as the lit_h50 / lit_h70 notes). No street, building, postal code, P.O. box or e-mail text
  anywhere, notes included.
- Probes on scratch copies (`h100_audit/probes/probe.py`, `mkvar.py`, `variants/*.yaml`; scratch `LIT_BASE`, `RunLog`
  to `h100_audit/logs/`; 23 runs). BASE: 0 errors, 0 warnings; derived files byte-identical to the stamped ones;
  `check_stamp.txt` matches `headers.yaml` (sha256 971b0b15...). Checker `scripts/ofc_headers.py` last modified
  2026-12-02 01:41, before the extractor's check (2026-12-05 22:29:27, log in `logs/`, 0 errors / 0 warnings). md5 of
  every batch file identical before and after the audit; no repo log written by the probes.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h100 | 3 / 3 | 28 | 28 | 0 | 0 | 0 | 0 |

- Papers ok 3, partial 0, unreadable 0. `slots_from_header` 0; `author_list_differs` 0; explicit slots 0;
  dropped-marker entries 0; prose papers 0; grouped papers 1 (zhou2025b); unreadable authors 0; truncated
  statements 0; unmapped org strings 2.
- Rows 32: primary 28, additional 3 (Vitali Pavia, Hu Peking University Shenzhen Graduate School, Peng Peng Cheng
  Laboratory), present address 1 (Faneca); basis printed 24, grouped 8; grade A 32; locator `p.1 header` 24,
  `p.1 footnote` 8. Org match: name 23, alias 5 (CUHK 4, IMB 1), ror 2 (HKUST), unmapped 2.
- Privacy findings: 0. Notes: correct.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (28) | 28 | 0 | 0 | 0 |
| markers (28 readable authors) | 28 | 0 | 0 | 0 |
| org (12 blocks) | 12 | 0 | 0 | 0 |
| unit (8 printed) | 8 | 0 | 0 | 0 |
| locality | 12 | 0 | 0 | 0 |
| country | 12 | 0 | 0 | 0 |
| role / locator / basis | 12 | 0 | 0 | 0 |

## Per-paper findings

- vitali2023 (11 slots, numbered, ok). Author line in capitals, printed order Vitali (1, 2, asterisk), Domínguez
  Bucio (1), Lacava (2), Marchetti (3), Mastronardi (1), Rutirawut (1), Churchill (1), Faneca (1, 4), Gates (1),
  Gardes (1), Petropoulos (1, after the conjunction, not copied); YAML order, names and markers identical in both
  layers. Slots by name: "GLENN CHURCHILL" / list "Glenn M. Churchill" and "FREDERIC GARDES" / "Frédéric Y. Gardes"
  (dropped middle initial, accent folded) match without explicit slots. Blocks: 1 University of Southampton,
  Optoelectronics Research Centre, Southampton, GB (printed UK); 2 University of Pavia, Electrical, Computer and
  Biomedical Engineering Department, Pavia, IT; 3 Advanced Fiber Resources Milan S.r.l., San Donato Milanese, IT;
  4 present address, Instituto de Microelectrónica de Barcelona, Bellaterra, ES. Postal codes before the cities not
  recorded.
  - (a) Block 4: correct. The "Currently at" cue is a D442 present-address cue (`role: present_address`; without
    the role the checker fails, V1). Org copied up to the institute name; the acronym IMB-CNM, the parenthesized
    parent CSIC and the campus site name are not copied, as in lit_h14 shoaa2025 (same Southampton layout) and lit_h65
    (the org-only form maps by alias to `org_institut_de_microelectronica_de_barcelona`). The acronym form also passes
    (V3), and lit_h85 / lit_h89 kept "(IMB-CNM, CSIC)" where it was printed in parentheses; here the acronym is a
    bare comma segment, so the lit_h14 / lit_h65 form applies. Locality Bellaterra = the city printed after the
    campus site name (the campus is not a city). Faneca without marker 4 fails (V4).
  - (e) Advanced Fiber Resources Milan S.r.l.: unmapped, correct as printed. The registry has the alias
    "Advanced Fiber Resources Milan" (subsidiary_printed, ofc2026) on `org_advanced_fiber_resources_zhuhai`; the
    S.r.l. form needs the same alias in the org round.
  - Note: accurate (capitals; asterisk = contact line; block 4 present address and the three uncopied items named by
    type; postal codes not recorded).
- wang2024d (9 slots, numbered, ok). Registered source Science Advances 2024 (`sources.csv`, DOI 10.1126/sciadv.adn4372,
  arXiv 2306.09027); the cached `text.md` and PDF are the arXiv v1 preprint. Author line Wang (1), Zuo (1), Yin (4),
  Chen (1), Zhang (1), Wang (1), Hu (2, 3), Zhang (1), Peng (1, 2, asterisk); YAML identical in both layers (Hu and
  Peng markers split by superscript commas in the PDF layer, read correctly). Blocks: 1 Peking University with the
  unit chain, Beijing, CN; 2 Peng Cheng Laboratory, Shenzhen, CN; 3 Peking University Shenzhen Graduate School,
  Shenzhen, CN; 4 Kyoto University, Department of Electronic Science and Engineering, Kyoto, JP.
  - (b) Preprint header: correct under DevLog-011 merge item 8 (preprint affiliations attributed to the registered
    `lit:` source); the note says the header is the cached preprint's. PKU unit chain kept whole ("State Key
    Laboratory ... Networks, Department of Electronics & Frontiers Science Center for Nano-optoelectronics"): required,
    the lit_h48 shortened form fails the contiguity check here (W1). Kyoto locality: the block prints a campus
    address and a ward before the city; locality Kyoto as the other Kyoto University blocks (lit_h11, h19, h35, h37,
    h85), and the note names both only by type (D366). A ward locality would also pass (W6, O2).
  - (e) Peking University Shenzhen Graduate School: unmapped, correct. Printed as one name (no comma place), so it
    is the org, not PKU + unit; recording it as org "Peking University" + unit "Shenzhen Graduate School" also passes
    (W5) but would map the row to the Beijing parent, against the D301 no-fallback intent and the corpus form for
    named sub-institutions ("City University of Hong Kong Shenzhen Research Institute", lit_h05 / h31 / h43). No
    registry row or alias exists; org round.
  - Probes: Hu without 3 fails (W2); Yin on 1 fails (W4); Zuo / Yin swapped fails (W7); Peng ["1"] passes (W3, O1).
  - Note: accurate.
- zhou2025b (8 slots, grouped, ok). Author line without markers (asterisks on Zhou and Tsang); the p.1 footnote prints
  four groups each followed by one block: Zhou and Tsang (corresponding line), Xue and Lau, Feng and Wang, He and Sun.
  YAML authors in author-line order with G1 Zhou / Tsang, G2 Xue / Lau, G3 Feng / Wang, G4 He / Sun.
  - (c) Grouped layout (D368): correct and verified by the checker's position test: swapping Feng and Lau (Z1) or
    moving He and Sun to G1 (Z7) fails. Same handling as the De Gruyter precedents yang2018 (lit_h24, D461 rule for
    later De Gruyter papers), lit_h26, lit_h33, lit_h41, lit_h42. G1 and G4 are the same CUHK department, printed
    twice: two blocks (contract). Authors listed in footnote order also pass (Z6, one order warning); the author-line
    order matches yang2018 / lit_h41 and gives 0 warnings.
  - (c) Hong Kong blocks: G1 / G4 print the district Shatin before Hong Kong, China; G2 prints Clear Water Bay and
    Kowloon before Hong Kong, China. Locality Hong Kong, country HK (D288 "Hong Kong ... as the place" -> HK; D366
    district to the note) as lit_h50, h58, h70. HKUST printed without a leading article (the "The" form fails, Z8).
  - (d) G3 City University of Hong Kong prints only Kowloon, China as the place: locality Kowloon, country CN (the
    "Hong Kong" in the org name is not the place, D288; lit_h54 P7 precedent). Correct under the current rules; HK
    also passes (Z2, D659 checker gap "CityU country HK / CN both accepted"), and the Kowloon vs Hong Kong locality
    ruling is still open on the owner list (D599, D659, D1066 zhang2022j). No change until that ruling.
  - Note: accurate; names only districts (no address, no contact).

## Fixes

None required. No F-items.

## Observations (no batch change)

- O1 (known checker gap, D809 / lit_h99 O1): the last author's markers are checked as a prefix of the printed run;
  Peng ["1"] instead of ["1", "2"] passes with 0 errors (W3) and would drop the Peng Cheng Laboratory row. The batch
  records it correctly. An extra last-author marker is caught (V6).
- O2 (permissive locality check): a locality is accepted when the string appears anywhere in the block, including
  inside the org name or a ward: Barcelona for block 4 (V2), Milan for the AFR block (V5), the Kyoto ward (W6), and
  Hong Kong for the CityU block (Z3) all pass with 0 errors. Related to the D599 gap (empty locality accepted). A
  checker fix would require the locality to be a printed place segment outside the org / unit span.
- O3 (country): G1 with country CN passes (Z5) although the block prints Hong Kong as the place (D288 -> HK); the
  checker accepts any country whose name is printed in the block. Same family as the D659 CityU HK / CN gap.

## Lists for the coordinator

- Re-record list: none.
- D412 candidates: none.
- Org round: Advanced Fiber Resources Milan S.r.l. (IT; alias candidate next to the existing "Advanced Fiber Resources
  Milan" subsidiary_printed alias); Peking University Shenzhen Graduate School (CN; no registry row); zhou2025b G3
  joins the open Kowloon vs Hong Kong locality / CityU country ruling.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived files byte-identical | batch as written |
| V1 | vitali block 4 without `role: present_address` | 2 errors | Currently at cue requires the role |
| V2 | block 4 locality Barcelona | 0 errors | O2 (string inside the org name) |
| V3 | block 4 org with ", IMB-CNM" | 0 errors | optional; lit_h14 / h65 form kept |
| V4 | Faneca ["1"] | 3 errors | marker 4 verified, block 4 must be carried |
| V5 | AFR locality Milan | 0 errors | O2 |
| V6 | Petropoulos ["1", "2"] | 2 errors | last author's extra marker caught |
| V7 | Domínguez Bucio ["2"] | 2 errors | marker 1 verified |
| W1 | PKU unit without the Frontiers centre | 2 errors | whole unit chain required |
| W2 | Hu ["2"] | 3 errors | marker 3 verified |
| W3 | Peng ["1"] | 0 errors (31 rows) | O1 |
| W4 | Yin ["1"] | 3 errors | marker 4 verified |
| W5 | org Peking University + unit Shenzhen Graduate School | 0 errors, maps to the parent | rejected reading (D301 intent) |
| W6 | Kyoto block locality = the ward | 0 errors | O2 |
| W7 | Zuo / Yin swapped | 4 errors | printed order verified |
| Z1 | Feng G2, Lau G3 | 6 errors | grouping verified |
| Z2 | G3 country HK | 0 errors | D659 gap; CN kept pending the owner ruling |
| Z3 | G3 locality Hong Kong | 0 errors | O2 |
| Z4 | G1 locality Shatin | 0 errors | D366 gives Hong Kong; district in the note |
| Z5 | G1 country CN | 0 errors | O3 |
| Z6 | authors in footnote order | 0 errors, 1 order warning | optional; author-line order kept |
| Z7 | He / Sun on G1 | 3 errors | G4 grouping verified |
| Z8 | HKUST with leading "The" | 4 errors | org as printed verified |

## Verdict

GO. All 3 papers are recorded correctly: 28 slots, 12 blocks, 32 rows; the extractor's calls (a)-(e) confirmed
against both text layers and the corpus precedents; no address, postal, campus-address or contact text in the YAML,
notes or derived files. No fixes.
