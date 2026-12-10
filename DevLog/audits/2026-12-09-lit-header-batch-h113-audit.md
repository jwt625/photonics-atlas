---
title: Fresh-context audit of the lit author-affiliation batch lit_h113 (1 paper, kim2025a)
date: 2026-12-09
mode: read-only on the batch (wrote only this record and session-scratchpad show dumps / probe copies; headers.yaml, derived files, scripts, people and registry data not edited; checker run only on scratch copies of the batch with LIT_BASE and RunLog redirected to the session scratchpad; aggregate and the people build not run; no network; no git)
scope: data/_staging/people/lit_headers/lit_h113/ (papers.csv, headers.yaml, header_rows.csv, compare.csv, unmapped_orgs.csv, check_stamp.txt); lit and ofc header contracts (prose statements, "and also with" clause blocks, D354, D361, D366); DevLog-011 D416 (5) / D426 (dash-joined Ghent University-imec kept as printed); format from the lit_h110 audit
verdict: GO as written; 12 slots audited, 12 recorded, 13 rows; 0 wrong slots; 0 wrong fields; 0 gaps; 0 required fixes; 0 privacy findings
---

# Lit header batch audit: lit_h113 (2026-12-09)

## Scope

Batch lit_h113: one paper, kim2025a (Journal of Lightwave Technology 2025, IEEE prose footnote statements on p.1).
12 slots in compare.csv (metadata author list 12, `n_authors_meta` 12), 13 rows in header_rows.csv. Restricted corpus:
this record names only authors, orgs, units, cities and countries; no contact, street, building, postal or box text is
copied.

## Method

- Source printed with `uv run --offline python scripts/ofc_headers.py show lit_h113 --corpus lit --codes kim2025a`
  with and without `--pdf`; output in the session scratchpad `h113_audit/` only. Author line, both footnote
  statements and the equal-contribution / corresponding-author parentheticals read in both text layers (identical).
- Per slot: printed name vs the author line, the statement subjects and the metadata list; markers; block fields (org,
  unit, locality, country, clause flag, locator); role; note.
- Committed batches grepped for the forms in question: "Ghent University-imec" / "Ghent University - imec" kept as
  printed (lit_h02, lit_h05, lit_h11, lit_h22, lit_h104 and others; D416 (5), D426); the identical Ban block in
  lit_h106 (P2: Ghent University-IMEC, unit "IDLab, Department of Information Technology", Ghent, BE); name forms
  "Huseyin Sar" (8 earlier), "Philippe Absil" (21), "Yoojin Ban" (11), "Minkyu Kim" (4).
- Address / contact scan of headers.yaml and every derived file (3+-digit tokens, the two printed postal codes, contact
  sign, mail / e-mail, URL, street / building / campus / box / P.O. / zip / tel / fax / phone / road / avenue / room /
  suite, Dutch street suffixes). Hits: only "2025" inside the source id and the type word "postal codes" in the note.
  No street, building, postal code, P.O. box or e-mail text anywhere, notes included.
- Probes on scratch copies (`h113_audit/tools/probe.py`, one string replacement per variant, scratch `LIT_BASE`,
  `RunLog` to `h113_audit/logs/`). BASE: 0 errors, 0 warnings; header_rows.csv, compare.csv, unmapped_orgs.csv and
  check_stamp.txt byte-identical to the batch; check_stamp matches headers.yaml (sha256 92ac995c...). Checker
  `scripts/ofc_headers.py` last modified 2026-12-02 01:41, unchanged. md5 of every batch file identical before and
  after the audit.

## Counts

| batch | papers audited / total | slots audited | ok | gap (correct handling, no row) | gap (to record) | imprecise | wrong |
|---|---|---|---|---|---|---|---|
| lit_h113 | 1 / 1 | 12 | 12 | 0 | 0 | 0 | 0 |

- Rows: primary 12, additional 1, present address 0; basis prose 13; grade A 13; locator `p.1 footnote` 13; org match
  name 12 (IMEC -> org_imec), alias 1 (Ghent University-imec -> org_ghent_university;org_imec); unmapped 0.
- compare.csv: 12 `recorded`, `order_differs` false on all; 1 slot with two affiliation rows (Ban).

### Per-slot field counts

| field | ok | gap | imprecise | wrong |
|---|---|---|---|---|
| name / slot (12) | 12 | 0 | 0 | 0 |
| markers (12) | 12 | 0 | 0 | 0 |
| header position / order | 12 | 0 | 0 | 0 |
| blocks (org / unit / locality / country / clause) (3 blocks, 13 rows) | 13 | 0 | 0 | 0 |
| roles | 13 | 0 | 0 | 0 |
| locators | 3 | 0 | 0 | 0 |
| note (1) | 1 | 0 | 0 | 0 |

## Findings

- Author slots and order: the author line prints 12 names in the metadata order (Kim, Ban, Ferraro, Coenen,
  Rajasekaran, Verheyen, Magdziak, Sar, De Heyn, Velenis, Absil, Van Campenhout); YAML order identical; ORCID-icon line
  breaks and "Member, IEEE" designations are not part of the names. ok.
- Statement 1 (P1): subject lists the 11 authors other than Ban (Kim, Ferraro, Coenen, Rajasekaran, Verheyen, Magdziak,
  Sar, De Heyn, Velenis, Absil, Van Campenhout), "are with IMEC", city Leuven, Belgium. Block P1 = IMEC, no unit,
  Leuven, BE, `p.1 footnote`; carried by exactly those 11. Postal code before the city not recorded. ok.
- Statement 2 (P2 + P3): "Yoojin Ban is with IMEC, Leuven, Belgium, and also with the IDLab, Department of
  Information Technology, Ghent University-imec, Ghent, Belgium". P2 = IMEC, Leuven, BE (primary; a separate block from
  P1 because it is a separate statement, contract: two statements naming the same org are two blocks); P3 = `clause:
  true`, org "Ghent University-imec" as printed (dash-joined, D416 (5) / D426), unit "IDLab, Department of Information
  Technology" (leading article dropped, as in lit_h106 for the same author), Ghent, BE, role additional. Ban carries
  P2 and P3. ok.
- Names: "Huseyin Sar" as printed (ASCII in both layers; metadata "Hüseyin Şar"); "Philippe Absil" as printed
  (metadata "Philippe P. Absil", dropped middle initial auto-matched). Both match the earlier committed forms. ok.
- Org mapping: IMEC -> org_imec (name, 12 rows); Ghent University-imec -> org_ghent_university;org_imec (alias, 1 row),
  same as the committed dash-joined blocks. ok.
- Note: accurate on every point (prose statements, the also-with clause block, the dash-joined org kept as printed,
  the equal-contribution parenthetical for authors 1 and 2 with no marker, membership designations, postal codes not
  recorded). The corresponding-author parenthetical is not mentioned; not required. ok.

## Fixes

None. No headers.yaml change.

## Observations (no YAML change)

- O1 Name forms are not verified against the printed author line: K6 ("Hüseyin Şar", diacritics not printed) and K7
  ("Philippe P. Absil", middle initial not printed) both pass with 0 errors, because the name is matched to the
  metadata list and the statement subjects by family token. The batch records the printed forms, so nothing to fix
  here; a printed-form check on `name` would catch a list form copied in by mistake. Owner list (checker gap).
- O2 K5 (P3 as org Ghent University + `more_orgs: ["imec"]`) passes 0 errors: the older split form is accepted; the
  dash-joined form as printed is the D416 (5) rule and is kept.

## Probe table

| probe | change | result | reading |
|---|---|---|---|
| BASE | none | 0 errors, 0 warnings; derived files byte-identical | batch as written |
| K1 | Ban without P3 | 3 errors | clause block verified against the statement |
| K2 | Ban without P2 | 3 errors | statement block verified |
| K3 | Ban on P1 instead of P2 | 5 errors | two statements are two blocks; Ban not in the P1 subject |
| K4 | P3 without `clause: true` | 4 errors | clause flag required for the also-with block |
| K5 | P3 as Ghent University + more_orgs imec | 0 errors | review-only alternative (O2); printed form kept |
| K6 | name "Hüseyin Şar" | 0 errors | name not checked against the print (O1) |
| K7 | name "Philippe P. Absil" | 0 errors | same (O1) |
| K8 | Kim on P2 instead of P1 | 4 errors | P1 subject verified |
| K9 | P3 unit without IDLab | 4 errors | unit chain starts at IDLab as printed |
| K10 | P3 locality Gent | 2 errors | locality Ghent as printed |

## Verdict

GO as written; no fixes. 12 slots in printed order; IMEC, Leuven, BE on the 11 statement-1 authors; Yoojin Ban with
IMEC (P2, primary) plus the also-with clause block Ghent University-imec, unit IDLab, Department of Information
Technology, Ghent, BE (P3, additional); "Huseyin Sar" and "Philippe Absil" as printed; org mapping org_imec / alias
org_ghent_university;org_imec; no street, building, postal code, P.O. box or e-mail text anywhere, note included.
