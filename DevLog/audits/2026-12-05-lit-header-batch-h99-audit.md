---
title: Fresh-context audit of the lit author-affiliation batch lit_h99 (1 paper)
date: 2026-12-05
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h99/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts (lit CONTRACT.md incl. the 2026-12-01 bullets); DevLog-011 (D352, D353, D366, D426, D809 O1); OFC contract symbol-mark rule; lit_h06 he2026 (2Pi Inc. precedent); format from the lit_h98 audit
verdict: GO, no required fix; 8 slots audited, 8 recorded; 9 rows; 0 wrong fields; 0 missed rows; 0 privacy findings; 1 checker observation (O1, known gap)
---

# Lit header batch audit: lit_h99 (2026-12-05)

## Scope

Batch lit_h99: 1 paper, zhang2026e (arXiv preprint, 2026). Numbered printed blocks (3), 8 authors,
`slots_from_header: true` (papers.csv `n_authors_meta` 0). Restricted corpus: this record names only authors, orgs,
units, cities and countries; no paper text is quoted, and no contact, street, building or postal text is copied.

## Method

- `uv run --offline python scripts/ofc_headers.py show lit_h99 --corpus lit --codes zhang2026e --pdf`; output in the
  session scratchpad `h99_audit/show/` only. `show` prints "[no author list: slots_from_header (D352)]". Page 1 holds
  the whole header (no cover page). Full `text.md` (18 pages) searched for present-address, "also with", "now with",
  affiliation and later 2Pi mentions: none outside the page-1 header.
- Per slot: printed name and order vs `headers.yaml` and `compare.csv`; markers in both layers (the PDF layer carries
  the author markers as superscripts; the block markers are glued to the first field in both layers); block fields;
  role; locator; note.
- Registry: `org_2pi` ("2Pi Inc.", company, US; curated from lit:he2026), `org_mit`, `org_university_of_southampton`
  present in `data/registry/organizations.csv`. Committed precedent lit_h06 he2026 records the same block form
  (org "2Pi Inc.", Cambridge, US, marker glued to the org) and the same MIT unit string.
- Address / contact scan of `headers.yaml` and every derived file (contact sign, URL, mail, phone, fax, tel, street,
  road, drive, avenue, suite, room, box, P.O., cedex, building, the printed street number, street name, state
  abbreviation and both postal codes of this header searched by their printed spelling and not repeated here, every
  3+-digit token). Hits: "2026" (source year / arXiv), "352" (D352 in the note), "street" as a type word in the note.
  No street, building, postal code, P.O. box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h99_audit/probes/probe.py` + `h99_audit/variants/*.yaml`, scratch `LIT_BASE`, `RunLog`
  redirected to `h99_audit/logs/`; 13 runs, one a malformed first NS1 variant rerun). BASE: 0 errors, 0 warnings; derived files byte-identical to the stamped
  ones; `check_stamp.txt` matches `headers.yaml` (sha256 d05c0e66...). Checker `scripts/ofc_headers.py` last modified
  2026-12-02 01:41, before the extractor's check (2026-12-05 21:55). md5 of every batch file identical before and
  after the audit; no repo log written by the probes (the only lit_h99 check log in `logs/` is the extractor's,
  21:55:35).

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h99 | 1 / 1 | 8 | 8 | 0 | 0 | 0 | 0 |

- Papers ok 1, partial 0, unreadable 0. `slots_from_header` 1; `author_list_differs` 0; explicit slots 0;
  dropped-marker entries 0; prose papers 0; unreadable authors 0; unmapped org strings 0.
- Rows 9: primary 8, additional 1 (Juejun Hu, 2Pi Inc.), present address 0; basis printed 9; grade A 9; locator
  `p.1 header` 9; org match name 9 (org_mit 3, org_2pi 5, org_university_of_southampton 1).
- Privacy findings: 0. Note: correct.

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (8) | 8 | 0 | 0 | 0 |
| markers (8 readable authors) | 8 | 0 | 0 | 0 |
| org (3 blocks) | 3 | 0 | 0 | 0 |
| unit | 3 | 0 | 0 | 0 |
| locality | 3 | 0 | 0 | 0 |
| country | 3 | 0 | 0 | 0 |
| role / locator | 3 | 0 | 0 | 0 |

## Per-paper findings

- zhang2026e (8 header slots, numbered, ok). Author line, printed order: Junhe Zhang (1, dagger), Roy Avrahamy
  (1, dagger), Hanyu Zheng (2), Cosmin-Constantin Popescu (2), Fan Yang (2), Xu Fang (3), Tian Gu (2), Juejun Hu
  (1, 2); YAML order and markers identical, the hyphenated given name kept as printed. Blocks: 1 Massachusetts
  Institute of Technology, unit Department of Materials Science and Engineering, Cambridge, US (a street address is
  printed between the org and the city: not recorded, correct); 2 2Pi Inc., Cambridge, US; 3 University of
  Southampton, unit School of Electronics and Computer Science, Southampton, GB (printed UK; postal code after the
  city not recorded). The extractor's calls:
  - (a) `slots_from_header: true`: correct. papers.csv `n_authors_meta` 0 and `show` prints the no-author-list line
    (D352); removing the flag fails with "set slots_from_header: true" (NS1).
  - (b) "22Pi Inc." = marker 2 + org "2Pi Inc." mapped to `org_2pi`: correct. Both layers print the block marker
    glued to the first field (as for blocks 1 and 3); no author carries a marker 22; four authors and Hu carry 2,
    so block 2 must exist. The company name "2Pi Inc." matches the registry row and the lit_h06 he2026 block.
    Org "22Pi Inc." fails (2 errors, block 2 marker + first field not printed: P22A); marker "22" fails (author
    markers differ in md and pdf: P22B).
  - (c) Juejun Hu markers 1 and 2: correct; first printed marker gives the primary row (MIT), the second the
    additional row (2Pi Inc.), matching `header_rows.csv` aff_order 1 / 2 and `compare.csv` n_aff_rows 2. Hu with
    ["2"] or ["1", "2", "3"] fails (HU2, HU3); Hu with ["1"] alone passes (HU1, O1 below), so the recorded ["1", "2"]
    rests on the source, verified by eye in both layers.
  - (d) dagger not recorded: correct. The dagger points to the equal-contribution line; no block uses a dagger,
    and the OFC contract says symbol marks no block uses are ignored and need no entry (only printed digits /
    letters pointing to such notes go to `dropped_markers`). Committed batches note the same case in the note only
    (lit_h04, h05, h06 "dagger marks equal contribution"). A `dropped_markers` dagger entry also passes (DG1) but
    adds nothing.
  - Note: accurate (preprint, no author list, D352; dagger meaning; street address after the org in block 1 not
    recorded; states and postal codes not recorded). It names only the type of the omitted text, no address content.
  - Other probes: Xu Fang on marker 2 fails (block 3 used by no author + markers differ: FA2); block 3 locality
    London fails (LO1); Zheng / Popescu swapped fails (OR1); Popescu on marker 1 fails (PO1).

## Fixes

None required. No F-items.

## Observations (no batch change)

- O1 (known checker gap, lit_h73 audit O1 / D809): the last author's markers are checked as a prefix of the printed
  run, and the unknown-marker check (`_last_run_unknown`) only flags tokens that no block records. Dropping a
  marker that is a recorded block from the last author (Hu ["1"] instead of ["1", "2"]) therefore passes with 0
  errors (HU1) and would silently lose the 2Pi Inc. additional row. The batch records it correctly; a checker fix
  would require every printed run token after the last author that names a recorded block to be in the author's
  markers or `dropped_markers`.

## Lists for the coordinator

- Re-record list: none.
- D412 candidates: none.
- Org round: none (0 unmapped strings).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived files byte-identical | batch as written |
| NS1 | `slots_from_header` removed | 1 error | flag required (D352) |
| P22A | org "22Pi Inc." | 2 errors (md, pdf) | glued marker split required |
| P22B | block / author marker "22" | errors on all 5 marker-2 authors (md, pdf) + block 22 | marker 2 is the printed reading |
| DG1 | dagger as `dropped_markers` on authors 1-2 | 0 errors | optional; contract: symbol marks need no entry |
| HU1 | Hu ["1"] | 0 errors | O1 (last-author prefix check) |
| HU2 / HU3 | Hu ["2"] / ["1", "2", "3"] | 2 / 2 errors | marker 1 first and no marker 3 verified |
| FA2 | Fang ["2"] | 3 errors | marker 3 verified, block 3 must be carried |
| LO1 | block 3 locality London | 2 errors | locality as printed verified |
| OR1 | Zheng / Popescu swapped | 4 errors | printed order verified |
| PO1 | Popescu ["1"] | 2 errors | line-final non-last author checked exactly |

## Verdict

GO. zhang2026e is recorded correctly: 8 slots, 3 blocks, 9 rows, all four extractor calls (a)-(d) confirmed against
both text layers; no address, postal or contact text in the YAML, notes or derived files. No fixes.
