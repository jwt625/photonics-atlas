---
title: Test suite audit - runtime, redundancy, disk use
date: 2026-12-02
mode: read-only audit
---

# Test suite audit (2026-12-02)

Scope: `tests/` (25 files, 416 collected tests), the code they call (`validate.py`, `rules_people.py`, `rules_supply.py`,
`people.py`, `csvio.py`, `schema.py`, `orgmatch.py`, `adapters/ror.py`, `scripts/build_supply_staging.py`,
`scripts/build_supply_seed.py`, `scripts/build_views.py`, `scripts/ofc_headers.py`). Read first; then timed named tests and
profiled single calls (all invocations under `timeout 60`, about 150 s in total). No code, test, config or data file was
changed. Timings: M = measured in this audit, B = from the brief (2026-12-02 full run, 317 s), E = estimate (basis given).

## 1. Where the 317 s go

| File | Tests | Time | Driver |
|---|---|---|---|
| test_people.py | 43 | ~126 s (E: 21 full validates x 5.3 s M + load_inputs 3.5 s M + in-sync rebuild 6.2 s B + rest) | full `validate()` per mutation |
| test_ofc_headers.py | 72 | ~47 s (E: setup 4.4 s M + 43 whole-pilot checks x 0.81 s M + 2.7 s deepcopy + 5.6 s M single-paper tests) | whole pilot re-checked per mutation; ROR load |
| test_supply_scan.py | 26 | ~40 s (M: 6.5 s rest + B: 2 x 10.5 s + 12.3 s) | full copy of data/ + full validate; script copies data/ again |
| test_supply.py | 32 | 34.3 s (M: 10.9 s + B: 23.4 s rebuild) | `columns()` YAML re-parse per row; ROR load; full validate |
| test_crosswalk.py | 8 | 17.2 s M | 3 x `load_matcher()` + 1 x `ror.load()` |
| test_lit_headers.py | 71 | 11.8 s M | env setup 6.1 s (ROR load) |
| test_validate.py | 16 | ~7.5 s M | one full validate 5.2 s; 14 mutations 0.11-0.22 s each |
| test_views.py | 12 | ~8 s E (builders: build 0.51, build_components 1.15, build_supply 0.06, build_people_view 0.21, lens_counts 0.15 s M) | repeated view builds |
| test_showcase.py | 5 | 3.3 s M | 4 x (copy + validate of registry + components) at 0.82 s |
| 15 unit files (lit_*, textnorm, sources, benchmark, adapters) | 130 | 2.1 s M | pure functions |

Single hot calls (M):

| Call | Time | Called by tests (count) |
|---|---|---|
| `validate(ROOT)` / validate of a copy with people tables | 5.2 s | 30 calls: test_people 21, test_validate 1, test_supply 1, test_supply_scan 5, build_supply_staging check 2 |
| `rules_people.rules` privacy text scan (rules_people.py:106-126) | 3.4 s of the 5.2 s | every one of the 30 |
| `load_matcher()` (orgmatch.py:43-61; ROR parse at :60) | 4.2 s (ROR 3.8 s; without ROR 0.02 s) | 6 calls + 1 bare `ror.load()` = ~29 s |
| `schema.columns()` (schema.py:38-39 -> `load_schema()` parses 4 YAML files, no cache, schema.py:21-35) | 26.8 ms per call | 669 calls inside one dict comprehension, test_supply.py:109 = 17.9 s |
| `people.load_inputs()` / `people.resolve()` | 3.5 s / 2.2 s | test_people.py:642-643, :938 |
| `copy.deepcopy(matcher)` incl. the ROR index | ~2.7 s (E: 3.52 s test minus 0.81 s check) | test_ofc_headers.py:465 |
| ofc pilot check, whole batch / one paper (`only=`) | 0.81 s / 0.03-0.6 s | test_ofc_headers.py:181 runs 36 mutations on the whole batch |

## 2. Validator hot path (profiled, `validate(ROOT)`, 5.18 s wall, 0 errors)

cProfile (tottime): `re.Pattern.search` 2,780,986 calls 3.46 s; `_cell_error` 1,424,789 calls 0.73 s cum
(validate.py:110-145); `rules_people.rules` 4.50 s cum (rules_people.py:87); `_component_rules` 0.40 s; CSV reads 0.47 s.

Per-regex cost over the 539,137 non-empty people cells (M, rules_people.py:111-126):

| Regex | Defined | Time | Hits on real data |
|---|---|---|---|
| SPELLED_EMAIL_RE | people.py:48-52 | 2.13 s | 0 |
| EMAIL_RE | textnorm.py:49-52 | 0.98 s | 0 |
| MOVE_RE | rules_people.py:60-63 | 0.12 s | 0 |
| PHONE_RE | rules_people.py:77-80 | 0.10 s | 0 |
| LINKEDIN_RE | rules_people.py:59 | 0.05 s | 0 |

Cause: both e-mail patterns start with `[\w.+-]+` (or `\{[^{}]*\}`) and are tried at every start position of every
cell; each attempt scans a word run and then fails on the at-token, so cost grows with cell length. Both need an at-token
that a cheap search finds first.

Fix (measured): gate the two e-mail searches with one literal-anchored pattern, a strict superset of every at-token the
two regexes accept (`@`, U+FF20, ` at `, `[at]`, `(at)`, `<at>`, case-insensitive):

```python
AT_HINT = re.compile(r"[@\uff20]|\bat\b|[\[(<]\s*at\s*[\])>]", re.IGNORECASE)
...
if AT_HINT.search(v) and (EMAIL_RE.search(v) or SPELLED_EMAIL_RE.search(v)):
```

- Gate 0.139 s; 261 cells pass; e-mail regexes on them 0.003 s. Whole scan 3.38 s -> 0.49 s (-2.9 s per validate).
- Checked: the gate passes all 8 e-mail forms used by the tests (test_people.py:760, :810-811, :830; test_textnorm.py:19).
- A single combined alternation regex is not the fix: Python `re` tries each alternative at each position, so it does
  not remove the prefix scanning. The anchored gate does.
- Optional, further ~0.3 s: scan only free-text columns (schema type `str` without `pattern`: 138,710 of 539,137 cells);
  enum / pdate / fk / patterned-id cells cannot hold an address after the cell checks. Semantic change; the gate alone is
  behavior-preserving.
- Other hot items, small: `_cell_error` re-looks up `re.match(pats[...])` per cell (validate.py:141; 327k
  `re._compile` lookups 0.07 s); per-column precompiled checkers would save ~0.3-0.4 s (E). Not needed for the target.

Expected `validate(ROOT)` after the gate: ~2.3 s (5.2 - 2.9). This also speeds up `scripts/validate_db.py` and every
script that validates (build_supply_staging.py:558-559 runs two).

## 3. Disk: why 2.4 GB

Per full run before the clone change, `shutil.copytree` real copies (sizes M by `du -sk`, 2026-12-02):

| Fixture | Copies | Size per copy | Tests | Per run |
|---|---|---|---|---|
| test_people.py:658-665 `data` (data/ minus _local, _staging, plus both header dirs) | 39.97 + 10.92 MB | 50.9 MB | 21 | 1,069 MB |
| test_supply_scan.py:226-229 `staged` (all of data/, 3,380 files) | 123.6 MB | 123.6 MB | 3 | 371 MB |
| test_showcase.py:15-18 (registry, crosswalk, components) | 27.3 MB | 27.3 MB | 4 | 109 MB |
| test_supply.py:299-304 `reg` (registry, crosswalk, supply) | 4.5 MB | 4.5 MB | 19 | 86 MB |
| test_views.py:110-111 (people, registry, components, supply, schema) | 37.3 MB | 37.3 MB | 1 | 37 MB |
| test_validate.py:24-28 `reg` (registry, crosswalk) | 2.7 MB | 2.7 MB | 14 | 37 MB |
| Total | | | | ~1.71 GB |

- pytest default retention: policy `all`, count 3 -> up to 3 runs kept, ~5.1 GB worst case. 2.4 GB observed is
  consistent with one full run plus partial re-runs (one test_people.py run alone is ~1.07 GB).
- Transient, not retained: `build_supply_staging.py --check-review` copies all of data/ (123.6 MB, 3,380 files) into
  `$TMPDIR` with a real copy (build_supply_staging.py:553-558); test_supply_scan.py:453 triggers it once per suite.
  Leaks if the process is killed inside the `with` block.
- 76% of the 124 MB is `data/_staging` (77.3 MB, 3,274 files), which only the `staged` fixture copies and no supply rule
  reads.

Coordinator's two changes (uncommitted diff, conftest.py:25-45, pyproject.toml):

| Change | Verdict | Evidence / caveat |
|---|---|---|
| `clone_tree` via macOS `clonefile` | Correct | `clonefile` returned 0 on data/components/component_metrics.csv into the scratchpad (same APFS volume as `$TMPDIR`). Setup time: people fixture 0.07-0.08 s, full data/ clone 0.43 s (M). A rewritten table (`write_csv` truncates, csvio.py:23) allocates its full size, e.g. 6.3 MB for affiliation_observations.csv, so a mutation test costs MBs, not 51 MB. Minor: declare `clonefile.argtypes = [c_char_p, c_char_p, c_uint32]`, `restype = c_int` (conftest.py:30). `du` reports clones at full logical size; use `df` to see real use. Linux CI falls back to full copies (CI runs only tests/test_views.py, .github/workflows/deploy.yml:31). |
| `tmp_path_retention_policy = "failed"`, count 1 | Correct and sufficient for this repo | pytest removes a passed test's dir at its teardown (_pytest/tmpdir.py:307-310) and the basetemp at session end (:315-333), so peak use is one test's written files. Caveat: `pytest-of-<user>` is shared by every pytest run on the machine; during the audit it held runs from other sessions (pytest-4, pytest-7, one with test names not in this repo), whose own settings govern their retention. |
| Not covered | | build_supply_staging.py:553-558 full real copy (see above). |

Are copies needed at all: no, once validate accepts in-memory tables (seam in section 5). Then only tests that change a
file the rules read from the root (people dir listing, review queue, header batches) need a tmp root, and that root can
be symlinks to the real dirs plus the one changed file.

## 4. Inventory and verdicts

Verdicts: KEEP; CHEAP = keep but make cheap (how); MERGE (with what); DROP (why).

### test_people.py (43 tests)

Synthetic / pure tests, all KEEP (each < 0.1 s E; they build fictitious slots and call people.py functions):

| Test (line) | Guards against |
|---|---|
| test_merge_rules_on_synthetic_slots (53) | wrong merge decisions: exact name + shared org merges; name alone, common family name or ambiguous name never merges; ORCID beats names |
| test_name_folding (89) | name tokenizer mis-splitting hyphens, initials, suffixes, all-caps names |
| test_given_name_compatibility (102) | initials vs full given names judged compatible when they are not, and vice versa |
| test_round2_name_rules (115) | full given name after initials, and one-syllable names on common family names (D95) |
| test_joined_given_name_spellings (127) | hyphen / camel-case / spacing variants of one given name split into two persons (D211) |
| test_same_as_redirects (150) | an id that lost all its records not redirected to the survivor, or chains / cycles mishandled (D212) |
| test_ofc_header_merge_synthetic (196) | OFC paper-header rows attached to the wrong slot, wrong confirmed / conflict status, renamed obs ids (D214-D219e) |
| test_folded_name_match_keeps_a_mapped_metadata_org (269) | a folded-name match replacing a mapped org by an unmapped header string (D219a) |
| test_lit_slots_and_duplicates (284) | literature papers duplicating another corpus getting slots; wrong lit obs ids (D370-D374) |
| test_swapped_name_order_and_case_accent_aliases (360) | swapped name order joining by name; case/accent-only header forms added as aliases (D378-D379) |
| test_round2_hub_and_common_rules (389) | prolific coauthors ("hubs") or one prolific person counting as evidence / as a common name (D96) |
| test_no_name_chaining_and_ambiguous_initials (413) | chaining incompatible full names into one person through an initial |
| test_common_family_needs_resolved_coauthor_for_new_joins (458) | joins on common family names supported only by name-key or circular coauthor evidence (D219c-d) |
| test_hub_coauthor_is_not_enough (486) | a single hub coauthor merging two common-name persons |
| test_eo_person_split_is_queued (497) | an EO person split over two slots without a review pair |
| test_dense_keys_need_region_and_ambiguity (1026) | dense-name rule firing without a dense printed country and real ambiguity |

Real-data tests:

| Test (line) | Guards against | Cost | Verdict |
|---|---|---|---|
| test_real_people_tables (510) | row-count drift vs the inputs (LIN 288, EO 2906, PK 2405, OFC slots), header rows not all used | 1.56 s M | KEEP |
| test_local_review_queue_hides_its_people (563) | queued persons left public; D64 / D377 demotion rules | <1 s E | KEEP |
| test_person_visibility_and_c_only_lin (611) | public persons not exactly "has a public observation or LIN A/B source" | 0.08 s M | KEEP (stronger than the validator's one-way check, rules_people.py:204-224) |
| test_eo_duplicate_orcid_copy_matches_eo (627) | this repo's copy of the EO duplicate-ORCID map drifting from the EO build script | <0.1 s E | KEEP |
| test_build_is_in_sync_with_inputs (639) | a rebuild from inputs assigning different person ids than committed | 6.2 s B (load_inputs 3.5 + resolve 2.2 M) | CHEAP: mark `slow`, deselect by default; the daily run already requires two byte-identical `build_people.py` runs (.claude/skills/pic-component-distill/daily-run.md:93) |
| test_record_less_ids_are_redirected (905) | committed ids without records not redirected / not review (D212) | <0.1 s E | KEEP |

Mutation tests (fixture `data`, test_people.py:658-665: clone of 51 MB, then full `validate()` = 5.2-5.4 s each M/B):

| Test (line) | Rule under test (source) | Validates | Verdict |
|---|---|---|---|
| test_copy_is_clean (694) | copy has no errors; missing local queue gives a warning, not a skip | 2 (10.2 s B) | CHEAP: error half duplicates test_validate.py:20; keep only the warning half as a direct `rules_people.rules` call on a root without `_local` |
| test_grade_vs_kind_and_visibility (699) | conference rows grade B, public needs A/B (rules_people.py:291-293, 325-326) | 1 | CHEAP: direct rules call |
| test_duplicate_source_and_corpus_kind (710) | observation citing a `same_as` duplicate; kind vs corpus (rules_people.py:268-277) | 1 | CHEAP |
| test_obs_id_date_and_orphans (725) | obs id prefix, active_on year, person / org orphans (rules_people.py:263, 318-322; FK phase validate.py:186-203) | 1 | CHEAP: needs the FK phase, so `validate(ROOT, tables=...)` override, no copy |
| test_xref_rules (739) | LIN id reused verbatim, rule merges grade X, manual needs reviewed_on, origin grades (rules_people.py:139-172) | 1 | CHEAP |
| test_orcid_field_needs_xref (754) | people.orcid without an orcid xref (rules_people.py:173-175) | 1 | CHEAP |
| test_email_is_rejected (759) | e-mail in any cell (rules_people.py:111-112) | 1 (5.42 s M) | CHEAP; MERGE candidate with test_phone_spelled_email_and_status_words (807) and test_text_scans (828), which also assert e-mail errors |
| test_review_queue_person_must_not_be_public (764) | queued person with a partner that has observations kept public (rules_people.py:364-369) | 1 | CHEAP: tmp root = symlinks + own queue file |
| test_copy_with_queue_is_clean (774) | copy with the real queue has no errors | 1 (5.3 s) | DROP: identical inputs to `validate(ROOT)` in test_validate.py:20 when the queue exists |
| test_queue_rulings_and_eo_split (778) | EO split pair missing from the queue; partner without observations demotes nobody (rules_people.py:370-379) | 1 | CHEAP: tmp root with own queue |
| test_orcid_held_by_two_persons (795) | one ORCID on two persons (rules_people.py:178-187) | 1 | CHEAP |
| test_phone_spelled_email_and_status_words (807) | phone numbers, spelled e-mails, status words in notes; present-address unit allowed (rules_people.py:111-120) | 1 | CHEAP |
| test_text_scans (828) | spelled e-mail, LinkedIn, move and role wording (rules_people.py:111-131) | 1 | CHEAP |
| test_unknown_file_and_empty_table (843) | stray file in data/people; an empty people table stops the people rules (rules_people.py:90-104) | 1 full + 1 light (6.13 s M) | CHEAP: empty-table half is a direct call with `full["people"]=[]` (~0 s); stray-file half needs a root dir listing only |
| test_xref_grades (851) | ORCID xref not grade A; LIN grade vs its sources; LIN notes format (rules_people.py:141-156) | 1 | CHEAP |
| test_observation_consistency (865) | active_on vs source date, org vs crosswalk, printed name not a person name (rules_people.py:254-317) | 1 | CHEAP |
| test_person_status_and_visibility (887) | validated only for LIN people; public / review vs observations (rules_people.py:204-224) | 1 | CHEAP |
| test_same_as_rules (914) | redirect chains, self redirects, redirected ids holding records or public (rules_people.py:188-202) | 1 | CHEAP |
| test_ofc_header_rules (935) | header observations vs staged header rows, D215 / D216 metadata-vs-header rules (rules_people.py:338-348, 382-411) | 1 + `load_inputs()` (9.1 s B) | CHEAP: get the conflict slot from the committed tables as test_people.py:577-591 already does (mixed header / metadata rows, all review), no `load_inputs`; tmp root with only the edited header batch copied |
| test_lit_observation_rules (993) | lit observation not a header row; lit kind (rules_people.py:283-284) | 1 | CHEAP |
| test_rules_people_import_failure_is_an_error (1012) | validator silently skipping the people rules when the module fails to import (validate.py:216-222) | light (1.03 s M) | CHEAP: no copy needed (never writes); run on test_validate's narrow `reg` root (~0.15 s) |

### test_validate.py (16 tests)

| Test (line) | Guards against | Cost | Verdict |
|---|---|---|---|
| test_real_registry_has_no_errors (20) | any validator error in the committed data | 5.21 s M | CHEAP: session-scoped cached `Report`, shared with test_supply.py:45; the gate makes it ~2.3 s. Same check as `scripts/validate_db.py` in the daily run (daily-run.md:69) |
| test_orphan_parent (47) | parent org that does not exist | 0.16 s M | KEEP |
| test_date_order_format_and_bounds (52) | founded after dissolved; malformed / year-0 / partial dates; former crash | 0.16 s | KEEP |
| test_unknown_grade_reports_instead_of_crashing (65) | an unknown event grade crashing the rules | 0.14 s | KEEP |
| test_grade_status_and_locator (70) | status incompatible with grade; locator too short / too long | 0.14 s | KEEP |
| test_roles_per_event_type (82) | participant role not allowed for the event type | 0.14 s | KEEP |
| test_event_grade_not_better_than_sources (91) | event graded better than its best source | 0.19 s | KEEP |
| test_event_sources_must_be_documents (101) | events citing non-document corpora | 0.14 s | KEEP |
| test_imported_lineage_anchor (106) | imported lineage events with a wrong anchor | 0.15 s | KEEP |
| test_missing_built_table_is_an_error (114) | a missing built table passing | 0.11 s | KEEP |
| test_list_int_country_cells (119) | empty list, unknown country, non-int cells | 0.19 s | KEEP |
| test_rights_rule_for_non_oa_corpora (128) | OFC / PK sources marked redistributable | 0.18 s | KEEP |
| test_crosswalk_acceptance_and_staleness (133) | unmapped EO strings; stale name matches | 0.22 s | KEEP |
| test_alias_collision_and_scope_order (144) | alias type enum, alias colliding with another org name, joint-printed rule order-independent | 0.16 s | KEEP |
| test_name_basis_vs_origin (176) | name basis without the matching origin | 0.16 s | KEEP |
| test_partial_dates (181) | partial-date parser bounds and month ends | ~0 s | KEEP |

These mutations are the model to copy: the fixture copies only registry + crosswalk, so people / components / supply
tables are absent, the people rules return early (rules_people.py:90-93) and a validate costs 0.11-0.22 s.

### test_supply.py (32 tests)

| Test (line) | Guards against | Cost | Verdict |
|---|---|---|---|
| test_real_supply_tables_have_no_errors (45) | supply errors in committed data; empty tables | 5.22 s M | MERGE into the session-cached report of test_validate.py:20 (keep its counts assertion) |
| test_category_tree (51) | malformed category tree; missing known ids | 0.01 s | KEEP |
| test_usage_rows_are_atlas_imports_with_anchors (60) | seed usage rows without an EO anchor | 0.01 s | KEEP |
| test_rebuild_reproduces_tables (74) | the seed script no longer reproducing the committed rows | 23.4 s B: 669 x `columns()` at 26.8 ms = 17.9 s M + `load_matcher()` 4.4 s M; the build itself 0.12 s M | CHEAP: hoist `cols = columns(table)` out of the comprehension at :109 (or cache `load_schema`), use the session matcher -> ~0.3 s |
| test_every_pk_test_standard_row_is_imported (114) | PK test rows dropped | 0.04 s | KEEP |
| test_split_and_parse_wafer_parts (124), test_wafer_category_keywords (136), test_parse_standards (159), test_classify_and_conditions (174) | seed parser regressions | ~0 s | KEEP |
| test_audit_rows_on_disk (225) | audit-corrected rows reverting | 0.02 s | KEEP |
| test_merge_table_replace (263) | `--replace-ids` merge semantics | 0.06 s | KEEP |
| test_ids (289) | deterministic id formats | ~0 s | KEEP |
| 19 x test_mutation_* (325-610) | each supply rule (category, role, facility, evidence locator, quotes, duplicates, product binding, specs, processes, standards, reliability tests, anchors, D54 / D57 / D59 / D60) | 0.21-0.58 s M each | KEEP. CHEAP for test_mutation_role_category (330, 3 validates via `_has`) and test_mutation_rights_and_length (371, 2 validates): call `_errs` once |
| test_mutation_category_tree (613) | malformed category YAML not reported | ~0 s | KEEP |

### test_supply_scan.py (26 tests)

| Test (line) | Guards against | Cost | Verdict |
|---|---|---|---|
| 17 text / scanner unit tests (72-149, 271-452, 486-512) | page locators, region detection, candidate extraction, model normalization, vendor dictionary integrity, audit rulings D292-D343 | 0.01-0.07 s | KEEP |
| test_pilot_batch_files[pilot_01, pilot_02] (182) | staged pilot batches inconsistent with their review | 0.06-0.07 s | KEEP |
| test_pilot_batches_merged (209) | staged batches not merged into data/supply | 0.07 s | KEEP |
| test_mutation_product_id_must_match_model (241) | product id not derived from org + canonical model (rules_supply.py:238-239) | 5.34 s + 0.43 setup + 0.21 teardown M | CHEAP: use test_supply's `reg` fixture (no people tables -> ~0.25 s); the rule is supply-only |
| test_mutation_scan_review_locators (246) | PK / lit rows with OFC-style or atlas locators (rules_supply.py:206-209) | ~10.5 s B (2 validates) | CHEAP: `reg` fixture; drop the lit half (same code path as test_supply.py:351 "need a page locator") |
| test_mutation_scan_review_quotes_and_category (255) | quotes in a restricted row; usage category vs product | ~10.5 s B | DROP: same rules (rules_supply.py:285-286, 293) already mutated by test_supply.py:371, :387, :537; `extraction` does not change these code paths |
| test_check_review_v2 (453) | a v2 review.csv with complete verdicts passes `--check-review`, writes nothing, and a missing verdict fails | 12.3 s B: real copy of 123.6 MB + 2 full validates (build_supply_staging.py:553-559) | CHEAP: monkeypatch `BUILD.validate` to return the session report (the staged-row validation is covered by test_supply mutations) -> ~1 s E; better, fix the script (section 5, item 6) |

### test_crosswalk.py (8), test_sources.py (2), test_showcase.py (5)

| Test (line) | Guards against | Cost | Verdict |
|---|---|---|---|
| test_acceptance_eo_pk_lin_all_map_and_ofc_rows_90pct (crosswalk 18) | unmapped EO / PK / LIN strings; OFC coverage < 90% | 0.01 s | DROP (free): same rule as validate.py:410-425, enforced by test_validate.py:20 |
| test_crosswalk_is_current (28) | crosswalk not regenerated after registry changes | 3.84 s M | CHEAP: session matcher |
| test_eo_and_pk_names_map_to_orgs_seeded_from_them (38) | EO / PK strings mapped to orgs not seeded from that corpus | 0.01 s | KEEP |
| test_known_identities (47) | known anchor identities (Intel, A*STAR IME, ...) drifting | ~0 s | KEEP |
| test_lin_ids_are_registry_ids (59) | LIN ids missing from the registry; count pin 172 | 0.01 s | KEEP |
| test_no_org_name_key_collision_among_matchable (65) | two matchable orgs with one name key | 0.01 s | DROP (free): same rule as validate.py:267-277 |
| test_no_name_match_org_not_routed_by_ror_display (74) | `no_name_match` orgs matched via ROR display names (D310) | 4.40 s M | CHEAP: session matcher |
| test_ror_labels_split_from_json_dump (84) | ROR labels with commas split wrongly (D313) | 8.93 s M (`ror.load()` + `load_matcher()`) | CHEAP: read `m.ridx` from the session matcher instead of a second `ror.load()` |
| test_sources_corpora_and_ofc_dedupe (sources 7) | corpus counts and duplicate-source pins | ~0 s | KEEP |
| test_non_oa_corpora_are_restricted (sources 19) | OFC / PK sources marked redistributable | ~0 s | DROP (free): same rule as validate.py:387-388, and mutated in test_validate.py:128 |
| test_templates_reference_registry_parameters (showcase 38) | layout templates naming unknown parameters | 0.05 s | KEEP |
| test_valid_row_passes, test_unknown_template, test_class_not_served, test_bad_role (showcase 51-71) | showcase rows with unknown template / unserved class / bad role; a good row passing (validate.py:460-468, role enum) | 0.81-0.84 s M each | MERGE into one test: one copy, four appended rows, one validate, assert per component_id (-2.4 s); or call `_component_rules` on in-memory rows |

### test_views.py (12) - also the only file CI runs (deploy.yml:31)

| Test (line) | Guards against | Verdict |
|---|---|---|
| test_no_review_ids_in_fresh_build (72) | review persons / observations in freshly built JSON | MERGE with test_served_views_viewer_facing_fresh (248) via a module-scoped fresh build (both build all four views, ~1.9 s each E) |
| test_no_review_ids_in_committed_views (76) | review ids in committed / local build JSON | KEEP (share one module-scoped load of the JSON files with :274) |
| test_people_view_public_only (85) | non-public persons / observations or wrong counts in people.json | KEEP |
| test_person_flipped_to_review_disappears (107) | a person turned review still emitted | KEEP; copy only data/people (it writes) and symlink data/registry: `build_people_view(root)` reads only people/ and registry/sources.csv (build_views.py:100-101, 247-273); components / supply / schema copies are unused |
| test_build_never_reads_local (134) | build_views.py naming local-only files | KEEP |
| test_views_deterministic (154) | non-deterministic JSON | KEEP |
| test_supply_view_matches_tables (160) | supply view row counts / category / source joins | KEEP |
| test_lens_counts (179) | registry lens counts vs tables | KEEP |
| test_served_views_viewer_facing_fresh (248) | forbidden keys, internal tokens, prefixed ids in fresh views | MERGE (see 72) |
| test_people_columns_hold_prefixed_ids_only_in_join_columns (260) | prefixed ids outside join columns | KEEP |
| test_served_views_viewer_facing_committed (274) | the same in committed JSON | KEEP |
| test_publication_records (284) | publication metadata shape and counts | KEEP |

### test_ofc_headers.py (72) and test_lit_headers.py (71)

No validator calls (the brief's "test_lit_headers ~4 validate calls" is not in the code). Cost is the checker run per
test and the module `env` fixtures (ofc 4.4 s, lit 6.1 s M), each calling `load_matcher()` (test_ofc_headers.py:51,
test_lit_headers.py:49).

| Test (line) | Guards against | Cost | Verdict |
|---|---|---|---|
| ofc test_pilot_is_clean_and_stamped (99) | committed OFC pilot failing its own checker; missing stamp | 1.29 s M | MERGE with test_grades_by_basis (196): one module-scoped clean pilot run, both assert on it |
| ofc test_mutation_is_caught x36 (179) | invented / moved fields, grade inflation, contact data, broken markers, slot gaps (DevLog-008 audit list) | 0.81 s each M, ~29 s | CHEAP: add the paper code per case and run with `only=` (as :380 and :421 already do; single-paper runs 0.03-0.05 s M for most). "paper not in batch" keeps the whole batch |
| ofc test_a19_unquoted_norway_is_a_string (188) | YAML 1.1 `NO` parsed as boolean | 0.81 s | CHEAP: `only=` the first paper with `country: GB` |
| ofc test_grades_by_basis (196) | wrong grade per marker basis (D240 / D246) | 0.81 s | MERGE (see 99) |
| ofc test_aggregate_skips_stale_batches (213) | aggregates built from stale batches (D248) | 0.84 s | CHEAP: copy the module-scoped clean run's directory instead of re-checking |
| ofc test_name_compatibility (228), test_fold_artefacts (247), test_no_fold_for_lookalikes (387), test_parenthesized_place_is_kept (444) | name / fold helper regressions | ~0 s | KEEP |
| ofc test_h01_is_clean (260), test_org_from_prefix x3 (276), test_d286 x17 (378), test_d30x x4 (419), test_campus_row_is_not_the_parent (431) | batch-specific checker rules (D283-D305) | 25 tests 5.6 s M | KEEP |
| ofc test_unreadable_author_needs_slot_not_name (284) | unreadable authors not mapped to a slot (D284) | 2 whole-pilot runs | CHEAP: `only="M1A.3"` |
| ofc test_org_requests_carry_place (455) | org requests without city / country / note (D303 / D305) | 3.52 s M | CHEAP: `copy.copy(m)` plus a copy of `m.by_name` instead of `copy.deepcopy(env["m"])` (:465 deep-copies the ROR index) |
| lit test_lit_pilot_is_clean (87) and test_lit_rows (172) | lit pilot failing its checker; wrong grades / slots / campus rule in derived rows | 0.75 + 0.28 s M | MERGE: one clean run, both assertions |
| lit test_lit_mutation_is_caught x14 (165), test_d366 (315), test_checker_gaps_2026_12 (477), test_pronoun_statements (634), test_slots_from_header_without_any_list (209) | each lit header checker rule (D350-D442) | 0.03-0.68 s each, already `only=` | KEEP |
| lit unit tests (192, 202, 324, 336, 348, 486-581) | text prep, initials, separators, segment rules | ~0 s | KEEP |

### Pure unit files (130 tests, 2.08 s M) - all KEEP

test_lit_build_queue (14), test_lit_extract (7), test_lit_fetch_browser (28), test_lit_fetch_oa (11),
test_lit_harvest_arxiv (3), test_lit_harvest_crossref (7), test_lit_harvest_openalex (6), test_lit_prefilter (12),
test_lit_refgraph (11), test_lit_seeds (6), test_lit_select (7), test_textnorm (3), test_benchmark (10; `_view()` cached
at test_benchmark.py:63, the right pattern), test_adapters (3), test_sources (2, one DROP above). Slowest:
test_view_cells_follow_the_rules 0.48 s.

## 5. Full-validator calls for one rule, and the seam

No public per-table or per-rule entry point exists: `validate()` (validate.py:148-227) reads every schema table,
cell-checks all of them, runs foreign keys, then all rule families. Callable today without changes:
`rules_people.rules(ok, full, rep, root)` (rules_people.py:87) and `rules_supply.rules(ok, full, rep)`
(rules_supply.py:214); registry / component rule functions are private (`_org_rules` ... `_component_rules`,
validate.py:230-549).

| Tests calling full `validate()` for one rule | Count | Cost now | Narrow call |
|---|---|---|---|
| test_people mutations (section 4) | 18 | 5.3 s each | `rules_people.rules` on session-cached tables with one table replaced; test_obs_id_date_and_orphans via the `tables=` override |
| test_supply_scan.py:241, :246 | 2 | 5.3 s per validate | `rules_supply.rules`, or validate on the narrow `reg` root |
| test_showcase.py:51-71 | 4 | 0.82 s | one merged validate, or `_component_rules` |
| test_supply.py mutations | 19 | 0.2-0.6 s | already narrow (no people tables); optional `rules_supply.rules` |
| test_validate.py mutations | 14 | 0.11-0.22 s | already narrow; keep |

Minimal seam (validate.py only; message strings unchanged, so assertions stay):

1. `validate(root=ROOT, tables: Mapping[str, Rows] | None = None)`: a table present in `tables` is taken from memory
   instead of `root / spec["path"]` (cell checks still run on it). Removes every data copy except rule inputs read from
   `root` by rules_people (data/people listing, review queue, header batches: rules_people.py:97-104, 239-242, 350-353).
2. Split the body into `load_and_check(root, schema, rep, tables) -> (ok, full)` and `run_rules(ok, full, rep, root)`
   so a session fixture loads and cell-checks the real data once and each test runs only the rules.
3. Optional, largest win for test_people: split `rules_people.rules` into `text_scan`, `xref_rules`, `person_rules`,
   `observation_rules`, `header_slot_rules`, `queue_rules`, called in order by `rules()`; a test calls one (~0.05-0.3 s E
   instead of ~1 s for all of `rules()` after the gate).

## 6. Redundancies

| Same assertion | Where | Keep |
|---|---|---|
| committed data has no validator errors | test_validate.py:20, test_supply.py:45, test_people.py:694 (copy minus queue), test_people.py:774 (copy with queue = identical inputs), `scripts/validate_db.py` in the daily run (daily-run.md:69) | one session-cached report (test_validate.py:20) |
| crosswalk acceptance (EO / PK / LIN all mapped, OFC >= 90%) | test_crosswalk.py:18; validate.py:410-425 | validator |
| no org name-key collision | test_crosswalk.py:65; validate.py:267-277 | validator |
| OFC / PK sources restricted | test_sources.py:19; validate.py:387-388; mutation test_validate.py:128 | validator + mutation |
| quotes in restricted rows; usage category vs product | test_supply_scan.py:255; test_supply.py:371, :387, :537 | test_supply |
| page locator required for non-import rows | test_supply_scan.py:246 (lit half); test_supply.py:351 | test_supply |
| clean pilot run | test_ofc_headers.py:99, :196, :213, :455 (4 runs); test_lit_headers.py:87, :172 (2 runs) | one module-scoped run per file |
| fresh build of all four views | test_views.py:72, :248 | one module-scoped build |
| people rebuild reproduces ids | test_people.py:639; daily two byte-identical `build_people.py` runs (daily-run.md:93) | daily run; test behind `slow` |
| e-mail detection | test_people.py:759, :807, :828 | merge 759 into 807 |
| ROR index load (3.8 s each) | test_crosswalk.py:29, :77, :88, :92; test_supply.py:85; test_ofc_headers.py:51; test_lit_headers.py:49 | one session fixture |

## 7. Fixture waste

| Fixture | Scope now | Writes? | Reads | Fix |
|---|---|---|---|---|
| test_people `data` (658) | function, 51 MB clone | yes, one table (or a header batch / queue) | all tables + header dirs | no copy: session tables + direct rules call; tmp root of symlinks where a file must change |
| test_people `data_q` (668) | function | test_copy_with_queue_is_clean: no; queue test: yes | + queue | drop with :774; queue test writes its own queue file |
| test_supply_scan `staged` (226) | function, 123.6 MB clone incl. 77.3 MB _staging and 6.3 MB _local | yes (supply) | registry, crosswalk, supply | use test_supply `reg` |
| test_showcase `_copy` (15) | per test, 27.3 MB | yes | registry, crosswalk, components | merge 4 tests -> 1 copy |
| test_views flipped (110) | per test, 37.3 MB | people only | people, registry/sources.csv | copy people, symlink registry |
| test_people.py:1012 import-failure test | function `data` | no | - | no copy |
| test_people.py:694 copy-is-clean | function `data` | no | - | no copy |
| ofc / lit `env` (module) | module, each loads ROR | no | - | session `matcher` fixture in conftest.py (treat as read-only; the D303 test makes its own shallow copy) |
| `columns()` / `load_schema()` | no cache, 26.8 ms per call | - | - | `functools.cache` on `load_schema` (5 callers; none mutates the result: verify) or hoist in loops; same per-row pattern in scripts/patch_component_staging.py:84, :90 and scripts/apply_registry_corrections.py:88 (daily merges pay it too) |

## 8. Prioritized fixes

Savings are serial seconds vs the 317 s run; they overlap, so the projection below is per file, not a sum.

| # | Fix | Where | Saves (E unless noted) |
|---|---|---|---|
| 1 | e-mail gate before EMAIL_RE / SPELLED_EMAIL_RE | rules_people.py:111 | -2.9 s per full validate (M); 30 calls = ~87 s; also daily validate_db and build scripts |
| 2 | hoist `columns(table)`; or cache `load_schema` | test_supply.py:109 (schema.py:21) | -17.9 s (M arithmetic) |
| 3 | session `matcher` fixture; `m.ridx` in the ROR label test | conftest.py; test_crosswalk.py; test_supply.py:85; ofc / lit env | -25 s (7 ROR loads x 3.8-4.2 s M -> 1) |
| 4 | session-cached real-data report; drop test_copy_with_queue_is_clean; copy-is-clean -> warning-only direct call | test_validate.py:20, test_supply.py:45, test_people.py:694, :774 | -20 s (5.2 + 10.2 + 5.3, pre-gate) |
| 5 | test_supply_scan: drop :255; `reg` fixture for :241, :246; stub validate in :453 | test_supply_scan.py | -31 s (10.5 + ~10 + ~11) |
| 6 | build_supply_staging `--check-review`: validate via `tables=` override (or clone only registry, crosswalk, supply) and compute the baseline once | build_supply_staging.py:553-559 | -124 MB transient disk; ~2 s per daily supply check after fix 1 |
| 7 | people mutations -> direct `rules_people.rules` / `tables=` override, no copies | test_people.py:658-1023, validate.py seam | 18 x 5.3 s -> ~18 x 1 s: -~77 s pre-gate, -~23 s on top of fix 1 |
| 8 | ofc: `only=` per mutation; one module clean run; shallow matcher copy | test_ofc_headers.py:105-186, :196-226, :284-303, :465 | -32 s (36 x ~0.7 s + 2.7 s deepcopy + ~3 s repeated clean runs) |
| 9 | test_ofc_header_rules without `load_inputs()` | test_people.py:938 | -3.5 s (M) |
| 10 | `slow` marker on test_build_is_in_sync_with_inputs (run in the daily step 9) | test_people.py:639, pyproject addopts `-m "not slow"` | -6.2 s default run |
| 11 | showcase 4 -> 1; views module-scoped builds; lit pilot + rows merged; `_errs` once in two supply mutations | test_showcase.py, test_views.py, test_lit_headers.py, test_supply.py:330, :371 | -6 s |
| 12 | optional: split `rules_people.rules` into sub-rules | rules_people.py:87-379 | -~15 s on top of 7 |
| 13 | optional: cache the parsed ROR index (pickle keyed on `ror_version`) | adapters/ror.py:91 | -~3.5 s |

Verdict counts: DROP 5 (test_copy_with_queue_is_clean, test_mutation_scan_review_quotes_and_category,
test_acceptance_eo_pk_lin_all_map_and_ofc_rows_90pct, test_no_org_name_key_collision_among_matchable,
test_non_oa_corpora_are_restricted); MERGE 7 test groups (showcase 4 -> 1; real-supply into the shared report; ofc
clean + grades; lit clean + rows; views fresh x2; e-mail test into the phone/spelled test); KEEP-BUT-MAKE-CHEAP 72
(36 ofc mutations, 20 people mutation-fixture tests, 16 others listed above); KEEP the rest (331; 8 tests disappear into merges).

## 9. Projected runtime (serial, E)

| File | Now | After fixes 1-11 | After 12-13 too |
|---|---|---|---|
| test_people | ~126 s | ~22 s (18 rule tests x ~1 s + real-data 3 s + units 1 s; in-sync test deselected) | ~8 s |
| test_ofc_headers | ~47 s | ~11 s | ~11 s |
| test_supply_scan | ~40 s | ~3 s | ~3 s |
| test_supply | 34.3 s | ~6 s | ~6 s |
| test_crosswalk | 17.2 s | ~0.2 s | ~0.2 s |
| test_lit_headers | 11.8 s | ~7.3 s | ~7.3 s |
| test_validate | ~7.5 s | ~4.5 s | ~4.5 s |
| test_views | ~8 s | ~5 s | ~5 s |
| test_showcase | 3.3 s | ~0.9 s | ~0.9 s |
| units | 2.1 s | 2.1 s | 2.1 s |
| session matcher + tables | - | ~4.7 s | ~1.2 s |
| residual (collection, imports, copies before the clone change) | ~20 s (317 s minus the rows above) | ~5 s | ~5 s |
| Total | 317 s | ~73 s | ~53 s |

- Under 60 s serial needs fixes 1-13. Fixes 1-5 alone (no validator refactor) reach ~165 s (E: gate on the 19 full
  validates left = -55 s, fix 2 -18 s, fix 3 -25 s, fix 4 -21 s, fix 5 -31 s).
- pytest-xdist is not installed (no `xdist` in uv.lock, not in .venv; `pyproject.toml:12` dev extra has pytest, ruff,
  mypy, types-pyyaml). With it (`-n 6`, 12 cores here), wall time ~15-25 s (E): each worker loads its own session
  fixtures (matcher ~4 s), so the longest worker (ofc_headers or people) sets the floor. Session fixtures must then use
  `tmp_path_factory` per worker; the shared-root clone and retention settings are unaffected.

## Applied 2026-12-03

Final full run: `uv run --offline pytest -q --durations=25` -> **410 passed, 0 failed, 73.0 s** (wall 73.2 s), log
`logs/pytest_testfix_20261203T002425.log`. Before: 317 s (2026-12-02 run). Collected 415 -> 410 (the per-file table in
section 1 sums to 415; the brief's 416 is not reproduced). No pytest temp dir of the run is retained (policy `failed`).
Timings below: before = this audit (M/B) unless marked; after = measured 2026-12-03 on named tests or single files.

### Per fix

| # | Change (file:line) | Before -> after (measured) |
|---|---|---|
| 1 | At-token pre-check `AT_HINT_RE` (people.py:55) gates EMAIL_RE / SPELLED_EMAIL_RE in the text scan (rules_people.py:112) and in `clean_text` (people.py:293-296; returns the whitespace-joined text when no at-token, which is what the two subs would return) | `validate(ROOT)` 5.06 s -> 1.94 s (scan gate) -> 1.64 s (clean_text gate); test_email_is_rejected 5.42 -> 2.19 s |
| 2 | `cols = columns(table)` hoisted out of the per-row comprehension (test_supply.py:108); `load_schema` not cached (scripts call it too; hoist is enough) | test_rebuild_reproduces_tables 23.4 s (B) -> 4.12 s; with fix 3 -> 0.25 s |
| 3 | Session fixture `matcher` (conftest.py:27, one `load_matcher()` incl. ROR) used by test_crosswalk (3 tests; the D313 test reads `matcher.ridx` instead of a second `ror.load()`), test_supply rebuild, ofc / lit `env`; D303 test uses `copy.copy` + own `by_name` dict instead of `deepcopy` (test_ofc_headers.py:507). Nothing mutates the matcher (checked: orgmatch, scripts/ofc_headers.py, build_supply_seed.py) | test_crosswalk 17.2 s -> 4.5 s incl. the one ROR load; test_org_requests_carry_place 3.52 -> 0.82 s |
| 4 | test_ofc_headers: `MUTATIONS` carry the paper code, run with `only=` ("paper not in batch" keeps the whole batch) (:112); a19 `only="M4E.6"` (the pilot's first `country: GB`) (:229); D284 `only="M1A.3"` (:333, :341); module fixture `clean_pilot` (:98) shared by test_pilot_is_clean_and_stamped, test_grades_by_basis, test_aggregate_skips_stale_batches (copies the run dir before editing) | file ~47 s -> 14.1 s alone (incl. 4.5 s ROR); mutations 0.81 s -> 0.03-0.6 s |
| 5 | test_supply_scan `staged` fixture clones registry + crosswalk + supply only (:227), not all of data/; check-review test takes the script's baseline `validate(ROOT)` from the session report, the staged copy is still validated for real (:473) | test_mutation_product_id_must_match_model 5.34 -> 0.25 s; test_check_review_v2 12.3 s (B) -> 2.84 s; file ~40 -> ~6 s |
| 6 | Seam in validate.py: `TableCheck` + `check_table()` (:150-198, read + header/key/cell checks of one table) and `check_rules()` (:208, FK + rule families); `validate()` (:201) = both, output identical. conftest: `Checked.report(root, tables)` (:34), `check_all` (:51), session `real_checks` / `real_report` (:58, :64). test_people `PeopleData` (:659): mutations on in-memory copies of the committed tables, `root` holds only what rules_people reads (people-dir listing as empty placeholders, CoW clones of the header batches, own queue file); no 51 MB copies | people mutation tests 5.3 s -> 1.0-1.3 s each; test_people file ~126 s -> 28.5 s |
| 6 | Other cheap: test_validate.py:20 and test_supply.py:46 read the session `real_report`; test_ofc_header_rules takes the D216 conflict slot from the committed tables (mixed header / metadata rows, all review) instead of `load_inputs()` (no `needs_inputs` now); import-failure test on a registry + crosswalk root; empty-table half as a direct `rules_people.rules` call (people.py first check); `_errs` once in test_mutation_role_category / _rights_and_length; showcase module base checked once, row appended in memory (4 tests kept); views module fixture `fresh_views` (test_views.py:73); lit module fixture `clean_pilot` (test_lit_headers.py:87) | test_real_registry_has_no_errors 5.21 s -> cached; test_ofc_header_rules 9.1 s (B) -> 1.17 s; test_showcase 3.3 -> 1.6 s; test_views ~10.7 -> ~8.8 s |
| 8 | `clone_tree` moved to src/photonics_atlas/fsclone.py (clonefile argtypes / restype declared); conftest re-exports it. build_supply_staging.py:555 and merge_component_staging.py:66 (same full copy of data/, same fix) clone instead of copy. The copy already sits in `tempfile.TemporaryDirectory()`, whose exit removes it on success and on exceptions (finally semantics); a SIGKILL still leaks it, as any finally would | `--check-review` copy: 123.6 MB real copy -> clones (0 MB until a file is written; two supply tables rewritten) |

### Proof of identical validator output

- `validate(ROOT)` errors / warnings / counts dumped before any change and after each src change: identical (0 errors,
  135 warnings). `scripts/validate_db.py`: 0 errors, 135 warnings before and after, warning lines identical.
- Gate predicate: old vs gated over all 539,137 non-empty people cells and 300,018 synthetic strings (all test forms,
  random strings over at / dot / bracket / full-width / NBSP alphabet; 1,452 hits): 0 differences. No code point is both
  `\s` and `\w` (checked over all of Unicode), which the `\bat\b` alternative relies on.
- `clean_text` old vs gated over 1,381,356 strings (people cells, crosswalk printed strings, staged header rows,
  synthetic): 0 differences.
- Seam: HEAD validate.py vs new on a cloned data/ with 262 errors (missing built table, header mismatch, duplicate key,
  bad cells, orphans, e-mail, status words): errors, warnings and counts identical, order included.
- PeopleData: a one-off pytest plugin re-ran each of the 20 people mutation reports the old way (file copy + write_csv +
  `validate(copy)`): 20 / 20 error and warning lists identical, order included.
- ofc `only=`: for every mutation the single-paper run raises the same errors as the whole-batch run (differences only in
  line numbers of the YAML / header_rows files); each paper run alone is clean; a19 and D284 cases identical.

### Dropped / merged (5 tests fewer)

| Test | Covered by |
|---|---|
| test_people::test_copy_with_queue_is_clean (dropped) | test_validate::test_real_registry_has_no_errors (same inputs: rules_people reads only the people listing, the queue and the header dirs from the root; other rules read ROOT constants) |
| test_people::test_email_is_rejected (merged) | test_phone_spelled_email_and_status_words: plain address added to `rows[0].printed_org`, assertion `>= 3` e-mail errors (one per cell, so all three forms) |
| test_supply_scan::test_mutation_scan_review_quotes_and_category (dropped) | quotes: test_supply test_mutation_rights_and_length, test_mutation_facility_wafer_and_quotes (same `spec + notes` check, rules_supply.py:293-294; no branch on extraction); usage vs product category: test_mutation_product_binding (rules_supply.py:285-286) |
| test_supply_scan::test_mutation_scan_review_locators, lit half (removed, pk half kept) | test_supply test_mutation_evidence_consistency ("need a page locator", same `_evidence` branch for any non-import extraction) |
| test_crosswalk::test_no_org_name_key_collision_among_matchable (dropped) | `_alias_rules` name-key collision on all org rows without no_name_match (validate.py, same filter), asserted by test_real_registry_has_no_errors |
| test_sources::test_non_oa_corpora_are_restricted (dropped) | `_source_rules` RESTRICTED_CORPORA rule + test_real_registry_has_no_errors (a row with a cell error is itself an error) + mutation test_validate::test_rights_rule_for_non_oa_corpora |

Shared instead of merged (test names kept): ofc clean pilot x3, lit clean + rows, views fresh x2, real-data report x2,
showcase base. Made cheap: 36 ofc mutations + a19 + D284 + D303, 19 people tests, 3 crosswalk, 3 supply, 3 scan, 4
showcase, 2 views, 2 lit, 2 real-data reports.

### Not applied

- test_crosswalk::test_acceptance_eo_pk_lin_all_map_and_ofc_rows_90pct kept: it counts the OFC denominator + 1 (the
  empty-affiliation author row), stricter than validate.py's `mapped / tot`; not redundant. Costs 0.01 s.
- `slow` marker / deselect for test_build_is_in_sync_with_inputs (5.6 s): would drop the check from the default run.
- Per-rule split of `rules_people.rules` and `tables=` on `validate()` itself: not needed for the target; the
  `check_table` / `check_rules` split gives the same reuse without changing `validate()`'s signature.
- `functools.cache` on `load_schema` / ROR pickle cache: hoist and session matcher suffice; no new cache files.
- Showcase 4 -> 1 merge: kept 4 tests (bad-role row would collide on key with the valid row); cached base instead.
- test_views flipped-person copy (people only + symlink registry): the clone already makes the copy ~free.
- Free-text-only privacy scan: a semantic change.
- pytest-xdist not added (no dependency change); optional: `-n 6` would bring wall time to ~15-25 s (E, section 9);
  session fixtures load once per worker.

### Checks

ruff check clean; ruff format on touched files; mypy 15 errors (baseline 15, same set); validate_db 0 errors / 135
warnings (unchanged).
