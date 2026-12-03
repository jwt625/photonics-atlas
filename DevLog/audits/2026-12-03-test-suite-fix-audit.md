---
title: Test suite fix - fresh-context review of the uncommitted speed / disk changes
date: 2026-12-03
mode: read-only review
verdict: GO
---

# Test suite fix review (2026-12-03)

Scope: the uncommitted diff (`git diff`, plus new `src/photonics_atlas/fsclone.py`) in src/photonics_atlas/{validate,
rules_people, people, fsclone}.py, scripts/{build_supply_staging, merge_component_staging}.py, 11 test files and
pyproject.toml. The diff and the code it touches were read first; DevLog/audits/2026-12-02-test-suite-audit.md was then
checked claim by claim. No repo file was changed except this report; no git operation was run.

Verdict: GO. No blocker, no should-fix. Five nits (F1-F5), none of which loses coverage today.

## What ran

| Check | Result |
|---|---|
| `uv run --offline ruff check .` | All checks passed |
| `uv run --offline mypy` | 15 errors, all in scripts/layouts/cells/*, scripts/showcase_video_*.py (baseline 15; none in touched files) |
| Probe script (scratch): regex fuzz, 400,000 random strings over a hostile alphabet (`at`, `dot`, brackets, `@`, U+FF20, NBSP, U+2003, U+0130, U+212A, tabs, newlines) | 2,013 e-mail hits; 0 strings matched by EMAIL_RE or SPELLED_EMAIL_RE but not AT_HINT_RE; 0 `clean_text` old-vs-new differences |
| Code points matching `a` / `t` under `re.IGNORECASE` (all of Unicode) | only A/a, T/t, so no case-fold path around `\bat\b` |
| `clone_tree` probe (scratch) | clone has its own inode (nlink 1 on the source); a write to the clone and an append through a cloned symlink leave the original unchanged; symlinks are followed (as `copy2` with `symlinks=False`); mtime kept; missing source raises FileNotFoundError |
| ofc `only=` vs whole batch, all 35 paper-specific mutations (scratch script) | 34/35 identical error sets (line numbers normalised); the 35th ("verbatim block field") differs only in the paper ordinal ("pilot paper #2" vs "#1"). Each of the 12 papers run alone is clean and writes header_rows.csv, so the D248 "no derived files on errors" assertion is not vacuous |
| test_people mutation block (21 tests) in reverse file order | 21 passed, 21.5 s |
| ofc: test_org_requests_carry_place, test_aggregate_skips_stale_batches, test_grades_by_basis, test_pilot_is_clean_and_stamped, then 3 crosswalk tests on the same session matcher | 7 passed |
| showcase 4 tests reversed, views fresh x2 + flipped, supply_scan check-review / locators / product-id, validate + supply real-data reports | 12 passed |
| lit rows before lit clean, 3 supply tests, test_validate orphan, test_sources | 7 passed |
| `git status --short` after the runs | unchanged (no test wrote under the repo's data/) |

Total test time about 47 s, all invocations under `timeout 60`.

## Verified correct (no finding)

1. **validate() output unchanged.** `check_table` (validate.py:160) holds the old per-table body verbatim (missing table:
   err if `built` else warn; header mismatch: err; duplicate keys; required / cell errors with `bad` rows). `check_rules`
   (validate.py:208) concatenates each table's errors, warnings and count in `schema["tables"]` order before the FK phase,
   so both lists keep the old order (old code appended table by table to one Report, then FK, then rules). `counts` is
   set only when the table was read (`count is None` otherwise), as before. `bad` is copied per table (`set(c.bad)`),
   so FK additions never touch the TableCheck. No rule function writes to a row dict (grep over validate.py,
   rules_supply.py, rules_people.py), so sharing `c.rows` across reports is safe.
2. **AT_HINT_RE is a superset (people.py:55).** EMAIL_RE at-tokens: `@`, `[at]`, `(at)` (IGNORECASE), all matched by
   `[@＠]` or `[\[(<]\s*at\s*[\])>]`. SPELLED `_AT`: `\s+at\s+` (whitespace on both sides is non-word, so `\bat\b`
   holds; no code point is both `\s` and `\w`), `[ at ]`, `( at )`, `< at >` (bracket alternative, spaces allowed),
   `\s*＠\s*` (`[＠]`). Both sides use the same `at` literal under IGNORECASE, which matches only ASCII a/A, t/T.
   The gate runs on the same string as the e-mail regexes in rules_people.py:112. No false negative is possible.
3. **clean_text (people.py:293-296).** Without an at-token, EMAIL_RE cannot match, so `strip_emails(s)` = `s.strip()`,
   SPELLED cannot match, and `" ".join(s.strip().split())` = `" ".join(s.split())` (`strip()` and `split()` use the same
   `isspace` set). `None` handled by `s or ""` on both paths. Identical output for every input.
4. **fsclone.py.** Off macOS: `shutil.copy2`. On macOS: `clonefile(src, dst, 0)`; any non-zero return (EXDEV across
   volumes, ENOTSUP on non-APFS, EEXIST) falls back to `copy2`, which raises real errors normally; `copytree` collects
   them into `shutil.Error` as before. `clonefile` never makes hard links: the clone is a new inode with shared blocks
   (copy-on-write), confirmed by the probe. Flags 0 follows a source symlink, matching `copy2`.
5. **Scripts.** build_supply_staging.py:555 and merge_component_staging.py:66 still write and validate inside
   `tempfile.TemporaryDirectory()`; the clone holds the same bytes as the old copy, so `validate(tmp)` and the output
   are unchanged, and the directory is still removed on exit.
6. **Matcher sharing.** `Matcher.match` and `RorIndex.lookup` only use `.get` / `in` on the defaultdicts (no
   insert-on-read); the only outside attribute access in code the tests run is `m.by_scoped_alias.get(...)`
   (scripts/ofc_headers.py:980). The D303 test's `copy.copy` + own `by_name` dict cannot leak into the session matcher.
7. **Dropped / merged tests, coverage located.**

| Removed | Covered by |
|---|---|
| test_people::test_copy_with_queue_is_clean | test_validate::test_real_registry_has_no_errors (tests/test_validate.py:20): `validate(ROOT)` reads the same real queue, people listing and header dirs from ROOT; skip condition was the same (queue absent) |
| test_people::test_email_is_rejected | test_phone_spelled_email_and_status_words (tests/test_people.py:816-834): plain address on `rows[0].printed_org`; the e-mail message has one source (rules_people.py:113, one error per cell) and the committed data has 0 errors, so `>= 3` requires all three forms to be detected: stronger than the old `any` |
| test_supply_scan::test_mutation_scan_review_quotes_and_category | quotes: test_supply test_mutation_rights_and_length (tests/test_supply.py:372-381) and test_mutation_facility_wafer_and_quotes (:539-556), same `spec + notes` check (rules_supply.py:293-294, no branch on `extraction`); usage vs product category: test_mutation_product_binding (:389-408, rules_supply.py:285-286) |
| test_supply_scan locators, lit half | test_supply test_mutation_evidence_consistency (:352-362, "need a page locator"): `_evidence` takes the same `elif not PAGE.match` branch for every non-`atlas_import` extraction (rules_supply.py:206-207). The old lit half also accepted either of two messages, so it was weaker |
| test_crosswalk::test_no_org_name_key_collision_among_matchable | `_alias_rules` (validate.py:304-314): same filter (`no_name_match != "true"`) on `full["organizations"]`, asserted by test_real_registry_has_no_errors |
| test_sources::test_non_oa_corpora_are_restricted | `_source_rules` (validate.py:424-425, RESTRICTED_CORPORA = {ofc2026, pk}, same set) + test_real_registry_has_no_errors; mutation test_validate::test_rights_rule_for_non_oa_corpora |

8. **In-memory mutation path = old copy path.** `PeopleData.report` runs `check_table(rows=...)` (key + cell checks on
   the edited table) and `check_rules` (FK + all rule families) with `root` = tmp dir holding the people listing
   (placeholders; the rule only lists names, dotfiles skipped), the header batches (clones; the only other root reads are
   `header_batches(base)` / `header_rows(base)`, rules_people.py:240-243) and, for queue tests, the queue file. Other
   rules read ROOT constants only (validate.py:107, rules_supply.py:27). Same rule code path as `validate(copy)`.
   `edit` copies every row dict; base rows are never written.
9. **Order / isolation.** Session `real_checks` / `real_report` and module `clean_pilot` (ofc, lit), `fresh_views`,
   showcase `base` are only read; the one editing test (test_aggregate_skips_stale_batches) copies the run dir first.
   `build_views.Pubs` is stateless and the shared instance mirrors `build_views.main` (scripts/build_views.py:598-603).
   The check-review stub returns `real_report` only for `root == ROOT`, and the script only reads `.errors`. Reversed
   orders passed; the repo working tree was unchanged after all runs.
10. **test_ofc_header_rules lost `@needs_inputs`**: correct, it no longer calls `load_inputs()`, and data/_staging is
    tracked (3,274 files), so the test now also runs on a fresh clone.

## Findings

### F1 - nit - tests/test_people.py:951-958 (D216 conflict slot chosen by proxy)

The old test took the slot the build marks `hdr_status == "conflict"`. The new one takes the first sorted OFC slot that
mixes header and metadata rows and is all review. The rule only fires when `header_status(...)` returns `conflict`
(rules_people.py:345-349); a mixed, all-review slot can also have status `""` (no staged header rows, e.g. the slot of
`gone`, whose staged row the test deletes at :960-962) or another status. Scenario: a future data day adds such a slot
that sorts first; the assertion at :1001 (`conflict in e and "every row must be review (D216)"`) fails although the
rule works. Fails loud, so no lost coverage.
Fix: pick the slot by the rule's own status, e.g. among the candidates keep those where
`P.header_status(meta_ids, meta[0]["printed_org"], hrows, orgs) == "conflict"` (people.py:519; inputs built as the rule builds
them), and exclude `_slot_of(gone)`; or keep the proxy and add `and k != _slot_of(gone)` plus a clear assertion message.

### F2 - nit - tests/test_people.py:852-858 (empty-table half bypasses validate)

The empty-people-table case now calls `rules_people.rules(full, full, ...)` directly instead of going through
`validate()`. The message is the same, but the integration path (cell checks of an empty table, FK orphans of every
observation, then the early return) is no longer exercised. Scenario: a later change to `check_rules` / FK handling
that crashes on an empty people table would pass this test.
Fix (in-memory, ~1 s): replace the direct call with
`data.edit("people", lambda rows: rows.clear()); assert any("people tables empty" in e for e in data.errors())`
after removing `extra.csv`.

### F3 - nit - tests/test_people.py:676 (`PeopleData.edit` is not exactly write_csv + read_csv)

`{c: r.get(c, "") ...}` keeps a non-string value as is, while `write_csv` maps it through `csvio._cell` (None -> "",
bool -> "true"/"false", list -> ";"-joined, other -> `str`). All current tests set strings, so no difference today.
Scenario: a future mutation sets `visibility=None` or an int; the in-memory path then raises or behaves differently from
the old file round trip.
Fix: `self.tables[table] = [{c: _cell(r.get(c)) for c in cols} for r in rows]` (import `_cell` from csvio, or add a public
alias).

### F4 - nit - src/photonics_atlas/fsclone.py:18, :23

- `ctypes.CDLL(None).clonefile` raises AttributeError at import if the symbol is absent (macOS < 10.12, or a darwin libc
  without it), which would break conftest and both scripts at import. Fix: `clonefile = getattr(ctypes.CDLL(None,
  use_errno=True), "clonefile", None)`; return `shutil.copy2` when it is None.
- `src.encode()` uses UTF-8 strictly; a file name with surrogate-escaped bytes raises UnicodeEncodeError instead of
  falling back. Fix: `os.fsencode(src)`, `os.fsencode(dst)`.

### F5 - nit - pyproject.toml:42 (`tmp_path_retention_count = 1`)

`pytest-of-<user>` in `$TMPDIR` is shared by every pytest run on the machine (this repo, the eo worktree, other
projects). pytest prunes numbered basetemps beyond the count at session start (dirs with a live lock younger than 3 days
are kept). With 1, a run of this suite deletes the retained failure dirs of the previous run of any project, e.g. a
failed run in ../photonics-atlas-eo-wt one is still inspecting. Disk effect of the default (3) is small with policy
`failed`, since passing runs keep nothing.
Fix: drop the count line (default 3), keeping `tmp_path_retention_policy = "failed"`.

## Informational (pre-existing, not introduced by the diff)

- Neither EMAIL_RE nor SPELLED_EMAIL_RE recognises U+FE6B SMALL COMMERCIAL AT or `at` written with other full-width
  letters; the gate neither adds nor removes this gap.
- The 2026-12-02 audit's claims checked here held: identical validator output (by construction, item 1), gate superset
  (item 2), clean_text equivalence (item 3), ofc `only=` equivalence (34/35 identical, 1 cosmetic), coverage of the five
  dropped tests (item 7).

## Coordinator resolution 2026-12-03

- F2 applied: the empty people table goes through `data.edit` + `data.errors()` (full validator path) again.
- F4 applied: `fsclone` falls back to `shutil.copy2` when libc has no `clonefile`; paths passed with `os.fsencode`.
- F5 applied: `tmp_path_retention_count` removed (default 3, shared temp root), `tmp_path_retention_policy = "failed"` kept.
- F1, F3 not applied (nits; test selection and non-string cells do not occur in the current data); open for a later pass.
