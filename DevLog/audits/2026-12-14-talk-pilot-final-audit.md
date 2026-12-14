# Final audit: talk ingest pilot (2026-12-14)

One fresh-context auditor reviewed the whole pilot and changed nothing: schema, rules, scripts, the talks view, the app and the data. It also spot-checked 21 findings against `text.md`: CL Lou 11, Agnihotri 5, Chambers 5.

**Result:** 19 items: 3 bugs, 6 rule gaps, 3 data issues and 7 nits. The spot check found no wrong number and no unsupported claim. 18 items are fixed. #11 is closed by a rule instead of a fix.

## Bugs (all fixed)

1. **`talk_merge_staging.py` deleted citations.** A batch without `citations.csv` removed every citation of the talks it covered.
   - Fix: a table is replaced only when the batch carries its file.
   - Check: a dry run of a findings-only Agnihotri batch keeps all 40 citations.
2. **Findings sorted by id as text**, so f10 came before f9 and f201 came after f20.
   - Fix: sort by talk, then slide, then the numeric finding number.
3. **Lost view after a shared link.** A `#fd_...` link without `?view=reliability` lost the view after the panel closed or the page reloaded.
   - Fix: the link handler and `selectFinding` always set `view=reliability`.
   - Check, headless: the link opens as `?view=reliability#...`; after close the URL is `?view=reliability`.

## Rule gaps (`rules_talks.py`)

6. **Locator vs deck layout:** the slide in a locator is now checked against the deck layout in the committed `source.json` (2-up: 2N-1 or 2N; 1-up: N). Error. A test covers it.
7. **Relayed finding without a citation link:** now a warning.
   - It fires on 4 rows: CL Lou f14-f16, which print three sources together, and f42, which has two COUPE sources.
   - `citation_id` holds one id, so these rows cannot link all their sources. A list column is on the TODO.
8. **Citation consistency:** status is checked against the record, and standard type against standard route. Errors.
   - `in_registry` needs `registry_source_id`.
   - `resolved` needs a DOI or URL.
   - `unresolved` carries no DOI, title or year.
   - A warning fires when a finding's slide is not among its citation's locators.
9. **Served-text scan:**
   - It now covers every served text column, including findings `cited` and `standard_printed` and citations `printed` and `title`.
   - The internal-token pattern also catches `org_`, `std_`, `person_`, `lit:`, `pk:` and batch names.
   - E-mail, phone or emoji is an error.
   - Warnings: statements over 260 characters, and 12 or more consecutive words shared with the slide's `text.md` (local cache only).
10. **Redistribution:** corpus `talk` is added to `RESTRICTED_CORPORA` in `validate.py`, so talk sources must be `restricted_local_only`.
11. **Ids in slide order:** not enforced. Rows an auditor adds get f201+ ids and are not renumbered, and the app sorts by slide. The skill now says this.

## Data (all fixed, in `data/talks/findings.csv` and the audited staging copies)

12. **CL Lou f05:** paraphrased. It copied 15 consecutive words from slide 7.
13. **CL Lou f131:** paraphrased. It copied 14 consecutive words from slide 39.
14. **Chambers f15:** unit "×" cleared. The ratio is named in `parameter`, per D1547.

The new verbatim warning fires on exactly #12 and #13 before the fix, and on nothing after it.

## Nits (all fixed)

4. **Wrong mode after a component link:** a `#cmp_...` hash now switches to Components mode.
5. **Linked row not shown:** a shared finding link now scrolls to its row (DataTable `reveal`, only for links, not for clicks).
15. **Ranges:** values read "56 to 400 Gb/s" and "-40 to 85 °C" instead of a hyphen that looks like a minus.
16. **Extractor docstring and warning:** the docstring now matches the code. The extractor warns when a half-page with no frame still holds text (on Chivukula p.14 it fires on the known reviewer-comment page).
17. **Link tooltip:** the "two slides per page" tooltip shows only when page and slide differ.
18. **`build_talks` with missing files:** a missing `talks.csv`, `findings.csv` or `citations.csv` now yields an empty view with the full key set (tested).
19. **CL Lou f125 notes:** pipeline commentary removed.

## Checks after the fixes

| Check | Result |
|---|---|
| `validate_db.py` | 0 errors, 338 warnings: the 334 baseline plus the 4 relayed rows above |
| pytest (talks and views) | 22 passed |
| ruff, ruff format, mypy | pass |
| pnpm check | 0 errors, 0 warnings |
| pnpm test | 728 passed |
| pnpm build | pass |
| Local headless screenshots | 0 console errors |
