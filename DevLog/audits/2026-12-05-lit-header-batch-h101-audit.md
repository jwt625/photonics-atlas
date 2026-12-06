---
title: Fresh-context audit of the lit author-affiliation batch lit_h101 (1 paper)
date: 2026-12-05
mode: read-only on the batch (wrote only this record and scratchpad show dumps / probes; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h101/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); both header contracts; DevLog-011 (D352, D366 (4), D416 G1, D546, D659 / D779 dropped-marker handling, D809 shastri2021); checker block-locate code (`_starts_word`, `_locate_block`, `check_provenance`); lit_h74 audit (shastri2021 SH1 / SH2); format from the lit_h99 audit
verdict: GO, no required fix; shang2027 `unreadable` confirmed (no contract-conforming record passes); 7 header slots, 0 rows; note accurate; 0 privacy findings; 3 checker observations
---

# Lit header batch audit: lit_h101 (2026-12-05)

## Scope

Batch lit_h101: 1 paper, shang2027 (SSRN preprint, Elsevier template). papers.csv `n_authors_meta` 0, `local_pdf`
true. Recorded `status: unreadable`, `slots_from_header: true`, empty affiliations / authors, values in the note.
Restricted corpus: this record names only authors, orgs, units, cities and countries; no paper text is quoted, and no
contact, street, building or postal text is copied.

## Method

- `uv run --offline python scripts/ofc_headers.py show lit_h101 --corpus lit --codes shang2027 --pdf`; output in the
  session scratchpad `h101_audit/show/` only. `show` prints "[no author list: slots_from_header (D352)]". Page 1
  holds the whole header. Full `text.md` searched for university / laboratory / affiliation / present-address /
  "is with" / "also with" wording: only the two page-1 blocks and the corresponding-author footnote (which repeats
  block a). No later-page affiliations, biographies or present addresses.
- Source reading, both layers: text layer prints the author markers glued to the names ("Shang" + a) and both block
  markers glued to the block's first word (a + School..., b + State key Laboratory...); the PDF layer prints the
  author markers as superscripts (a; a, b for Qian Chen and Xiubao Sui; asterisk for Shenghang Zhou) but the block
  markers glued to the first word as in the text layer.
- Checker code read: `_find_word` requires every block's first field (unit, else org) to start on a word boundary
  (`_starts_word`: the preceding character must not be a letter), so a letter glued to the first word blocks the
  block in every basis; the D366 (4) letter split (`_words`) applies only to the word view used for cue / window
  checks, not to block location. `check_provenance` passes a paper when the PDF analysis is clean, so the md author
  failures alone would not matter; the PDF block failures do.
- Probes on scratch copies (`h101_audit/probes/probe.py` + `gen.py`, variants in `h101_audit/variants/`, scratch
  `LIT_BASE`, `RunLog` redirected to `h101_audit/logs/`; 17 runs). BASE: 0 errors, 0 warnings; derived files
  byte-identical to the stamped ones; `check_stamp.txt` matches `headers.yaml` (sha256 118ee080...). Checker
  `scripts/ofc_headers.py` last modified 2026-12-02 01:41, before the extractor's checks (2026-12-05 22:29 with the
  full record: 11 errors; 22:30 unreadable: 0 errors). md5 of every batch file identical before and after the
  audit; no repo log written by the probes (the only lit_h101 logs in `logs/` are the extractor's two runs).
- Address / contact scan of `headers.yaml` and every derived file (contact sign, mail, URL, ORCID, phone, fax, box,
  P.O., street, road, avenue, building, room, the printed postal code, every 3+-digit token). Hits: 2027 (paper id
  year), 352 / 416 (decision ids), 2021 (shastri2021 precedent), stamp hash digits. No street, building, postal code,
  P.O. box or e-mail text anywhere, notes included.

## Counts

| batch | papers audited / total | header slots | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h101 | 1 / 1 | 7 | 0 | 7 (shang2027 #1-#7, D416 G1) | 0 | 0 | 0 |

- Papers ok 0, partial 0, unreadable 1 (glued letter block markers, D416 G1). `slots_from_header` 1 (compare.csv
  has no rows: an unreadable slots-from-header paper has no slots; lit_h61 / h63 / h67 / h93 precedent).
- Rows 0; unmapped org strings 0. Privacy findings 0. Note: accurate.

## Per-paper findings

- shang2027 (7 header slots, unreadable). Printed order and carriers: Wusong Shang (a), Yulin Deng (a), Shenghang
  Zhou (a, asterisk), Xing Yu (a), Xinyi Feng (a), Qian Chen (a, b), Xiubao Sui (a, b). Blocks: a School of
  Electronic Engineering and Optoelectronic Technology (unit), Nanjing University of Science and Technology,
  Nanjing, China (CN); b State key Laboratory of Extreme Environment Optoelectronic Dynamic Measurement Technology
  and Instrument (lower-case "key" as printed; no parent organization printed), Nanjing, China (CN). Postal code
  printed in both blocks (not copied here). Asterisk = corresponding author; its footnote repeats block a and
  carries a contact line.
  - (a) `unreadable`: confirmed. Every contract-conforming record fails on the PDF blocks (FULL, AORG, AONLY,
    AONLY_ORG, GLUED, UNR); basis `pdf` is rejected in lit (PDFB); `listing_order` needs numeric blocks 1..N and is
    excluded when a local PDF exists (LO, LO_AORG, LO_PFX); `grouped` / `per_author` are for author lines without
    markers and still fail on block b (GRP, PA); `marker_trailing` is not printed and block b still fails (TRAIL).
    Block b has no field other than the glued org, so no basis can locate it; block a can be located only through
    its org or the footnote copy, never with its marker. `partial` is not reachable: all 7 authors carry block a.
    Same outcome as lit_h74 shastri2021 (SH1 / SH2) and the D546 rule (checker gaps recorded, not worked around).
  - (b) STAR (corresponding-author footnote recorded as block "∗", `p.1 footnote`, Zhou only, marker a under
    `dropped_markers`, other six authors unreadable) passes with 0 errors (1 row), but is not a conforming fix:
    (i) both contracts list the corresponding-author asterisk among markers that are not recorded; committed
    asterisk blocks (lit_h18, h26, h49, h72) are papers where the asterisk is the affiliation marker itself, none
    records a corresponding-author footnote; (ii) marker a is an affiliation marker, and `dropped_markers` takes only
    non-affiliation footnotes or an unrecordable additional block next to a recorded primary block (D659 / D779);
    here a is Zhou's only block; (iii) D546: glued letter markers wait for the checker. Not proposed (O1).
  - (c) `slots_from_header: true`: correct (no author list; NS1 without the flag fails with the D352 message).
  - Note: accurate. Checked item by item: no author list (D352); SSRN preprint, Elsevier template; markers glued to
    the names in the text layer and to the first word of both blocks in both layers (G1, shastri2021 precedent);
    block a and b values (org, unit, city, country, carriers) as printed; block b without a printed parent;
    asterisk = corresponding author with a footnote repeating block a; postal codes not recorded (type only); re-record
    when G1 is supported. Only org / unit / city / country content; no street, building, postal code, P.O. box or
    e-mail text.

## Fixes

None required. No F-items.

## Observations (no batch change)

- O1 (workaround that passes, not adopted): the STAR form in (b) passes the checker. A contract line could state
  explicitly that a corresponding-author footnote that repeats an address is never recorded as a block, so later
  extractors do not use it to bypass G1.
- O2 (checker gap): the trailing-marker check (`re.match("[a-z]{0,40}" + marker + "(?![0-9])", tail)`) is satisfied
  by any later occurrence of a letter marker in the next 40 letters. TRAIL passed PDF block a with
  `marker_trailing: true` although no trailing marker is printed (the "a" of the following city satisfied it). Letter
  markers with `marker_trailing` need an anchored match (marker right after the last field, punctuation only).
- O3 (checker gap): authors who carry only synthetic `grouped` / `per_author` markers skip the author-marker check,
  so printed letter markers on the author line are not flagged (GRP: PDF block G1 located with the printed a / b
  markers unaccounted for). The D546 ruling (grouped only when the author line has no markers) is not enforced.

## Lists for the coordinator

- Re-record list: shang2027 #1-#7 (D416 G1; values in the note; test case: two blocks, letter markers glued to the
  first word in both layers, superscript author markers in the PDF layer).
- D412 candidates: none. Org round: none (0 unmapped strings).

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived files byte-identical | batch as written |
| NS1 | `slots_from_header` removed | 1 error | flag required (D352) |
| FULL | blocks a (unit + org) and b, basis printed, all carriers | 11 errors (7 md authors; md + pdf blocks a, b) | G1: glued block markers |
| PDFB | basis pdf | 12 errors | lit has no pdf-basis source |
| AORG | block a org only (no unit) | 11 errors | marker not before the org |
| AONLY / AONLY_ORG | block a only, Chen / Sui without b | 11 / 11 errors | block a fails; b printed on Chen / Sui |
| GLUED | unit with the glued letter | 11 errors | marker check fails; also alters printed text |
| LO / LO_AORG | listing_order | 10 / 10 errors | needs 1..N; block b not located |
| LO_PFX | listing_order + b org_from_prefix | 12 errors | prefix and country fail |
| GRP | grouped G1 / G2 | 9 errors | block b not located; O3 |
| PA | per_author G1 / G2 | 13 errors | wrong layout |
| TRAIL | block a org only, marker_trailing | 9 errors (pdf block a passes) | block b fails; O2 |
| UNR | blocks a, b; all authors unreadable | 6 errors | blocks fail and unused |
| STAR2 | Zhou a + asterisk footnote block | 3 errors | block a fails |
| STAR | Zhou on the asterisk footnote only, a dropped | 0 errors, 1 row | passes; non-conforming (O1) |

## Verdict

GO. shang2027 `unreadable` is the right outcome: no contract-conforming recording passes the checker (glued letter
block markers, D416 G1, both layers), and the only passing form (STAR) breaks the corresponding-author and
dropped-marker rules. The note is accurate and contains only org / unit / city / country values. No fixes.
