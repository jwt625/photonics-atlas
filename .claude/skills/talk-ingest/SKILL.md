---
name: talk-ingest
description: Ingest conference talk slide decks (corpus `talk`, e.g. IEEE REPP 2026) into the atlas - cache and per-slide text, registry rows, talks table, findings (methods, stress tests, end-of-life criteria, failure mechanisms, standards, field data, roadmap and market figures, lessons), cited-source queue, and component metrics only for the speaker's own device data. Use when adding a new event's slides, extracting or auditing talk findings, resolving talk citations, or changing data/talks/ and its schema.
---

# Conference talk slides ingest

Plan and decisions: `DevLog/DevLog-034-conference-talk-slides-ingest.md` (D1540-D1555). Prompt templates for the
extractor, auditor and final audit agents: `briefs.md` (this folder). Headless UI check: `shot.mjs` (this folder). Schema:
`data/schema/talks.schema.yaml` (rules t1-t5); table rules `src/photonics_atlas/rules_talks.py`.

## Layers

| Layer | Files | Who |
|---|---|---|
| 1 cache + registry | `references/talk/<talk_id>/` (source.pdf, text.md, slides/slide_MM.png local; source.json committed); `data/talks/talks.csv`; `sources.csv` rows `talk:<talk_id>` | coordinator |
| 2 findings | `data/talks/findings.csv` | extractor agents via staging |
| 3 citations | `data/talks/citations.csv` (printed citation, type, DOI when confirmed, route) | extractor records; resolver confirms |
| 4 component metrics | `data/components/` via the pic-component-distill staging route | extractor, rare |

Routing (`talks.route`): `photonics` and `mixed` talks get layers 2-4 here (for `mixed`, only their photonics,
optical-link and co-packaged-optics content); `packaging` talks belong to the advanced-packaging-atlas (its
DevLog-019 TODO).

## Owner gates and feedback (2026-12-13 / 14)

- A new event starts with a pilot of 2-3 decks through every layer, a fresh audit, the local build and screenshots,
  then a stop for the owner's review. The rest follows after his go.
- A go of the form "go on with X, then cmt and deploy when done" covers steps 3-12 below without further questions:
  audit rulings are the coordinator's, recorded as decisions in the DevLog; stop only on a blocker.
- Packaging-route decks: the photonics atlas gets layer 1 only (cache, registry, talks row, summary); their content
  goes to the advanced-packaging-atlas, which has the same route since 2026-12-14 (its `.claude/skills/talk-ingest/`,
  tables `data/talks/`, Talks tab; copy the cache dirs there, write its talks rows, one extractor per deck). Decks
  about neither (e.g. silent data corruption in AI hardware) get layer 1 here only.
- "Run them through the same workflow end to end" (owner, 2026-12-14) = all steps for both atlases through deploy,
  no pilot stop.
  Mixed decks: the extractor lists the packaging-only items, and the coordinator appends them to that repo's DevLog.
- Commit only this run's files; other sessions' uncommitted files (and `.DS_Store`) stay out of the commit.

## Run order (end to end)

| # | Step | Command / output | Check |
|---|---|---|---|
| 0 | DevLog | new `DevLog/DevLog-NNN-<event>-talks.md`: request quote, input, plan, TODO; decisions continue the D series | plan written before any run |
| 1 | Cache | `talk_extract.py --inbox <download dir> --event <slug> --url-base <public folder URL> [--dry-run]` | inbox untouched; per deck `source.json` layout (2-up / 1-up), empty and low-text slides, the no-frame-text warning |
| 2 | Talks table | one row per deck in `data/talks/talks.csv`: title, speakers, affiliations and session as printed on the event's program / abstracts page (fetched once, saved under the scratchpad) and the title slide (co-authors there count), `org_ids` only for existing orgs, route, notes (title / speaker differences between program and deck) | missing orgs listed in the DevLog TODO |
| 3 | Register | `talk_register_sources.py` (idempotent) | `sources.csv` rows `talk:<talk_id>`, `slides` filled |
| 4 | Summaries | packaging decks: one summaries agent (`briefs.md`); photonics / mixed decks: the extractor | `validate_db.py` 0 errors |
| 5 | Extract | one extractor per photonics / mixed deck, batch `talk_<phase>_<short>` (`briefs.md`); at most 10 agents at once | extractor dry-run 0 errors; save its final message as `<batch>/REPORT.md` |
| 6 | Audit | one fresh auditor per deck, two split by slide range above about 60 findings (`briefs.md`) | save the report as `DevLog/audits/<date>-talk-<batch>-audit.md` |
| 7 | Rulings | answer the auditor's questions (decision ids in the DevLog), copy the corrected CSVs into `<batch>/audited/` | rulings appended to the audit file |
| 8 | Merge | `talk_merge_staging.py <batch>/audited --dry-run`, then without | 0 errors; totals per talk |
| 9 | Citations, standards | Crossref, one request per work, generic client name; confirmed `lit_queue` papers as `adds:` in `config/literature/curation/talks_<event>.yaml` (`lit_curator_adds.py --dry-run --offline`; adds outside the local pool show unresolved until the daily online run); designations printed on slides and missing from `standards.csv` added by hand (append-only); then `standard_ids` from `standard_printed` | citation status matches its record |
| 10 | Views and checks | `build_views.py`; restore any view whose only diff is `generated_on`; `validate_db.py --quiet` (0 errors; warnings vs the baseline explained); `pytest -q tests/test_talks.py tests/test_views.py`; `ruff check`, `ruff format --check`, `mypy`; in `app/`: `pnpm check`, `pnpm test`, `pnpm build` | all pass; record counts in the DevLog |
| 11 | Privacy and local look | grep committed files for e-mails, phones, internal ids, emoji; dev server in tmux on a free port (`pnpm dev --port <p> --host 127.0.0.1`); `node .claude/skills/talk-ingest/shot.mjs <local url> <scratch dir> <a new finding id> "<family>"`; look at every PNG | 0 console errors; deep link reveals its row and keeps `?view=reliability`; detail panel readable |
| 12 | Commit, deploy, live check | `git add` the run's files by name; one-line message; push to main (Pages deploy workflow); watch the run in the background; wait 5 min for the Cloudflare edge; `curl -sI` the page and `data/talks.json` (size equals the local build); `shot.mjs` against the live URL; stop the dev server; DevLog progress entry, commit and push | live matches local |

Also after step 8 for mixed decks: append the extractors' "Packaging-atlas items" to the advanced-packaging-atlas
DevLog (that file alone committed there). Open items (unlinked multi-source rows, missing orgs, standards the id
pattern rejects, component metrics found) go into the DevLog TODO.

## Commands (detail)

```sh
uv run python scripts/talk_extract.py --inbox <download dir> --event <event slug> --url-base <public folder URL> \
    --only <stem,stem,..> [--strip-prefix REPP-]   # --only when the inbox holds other PDFs (a Downloads folder)
uv run python scripts/talk_register_sources.py
uv run python scripts/talk_merge_staging.py data/_staging/talks/<batch>/audited --dry-run
uv run python scripts/build_views.py
uv run python scripts/validate_db.py --quiet
```

The download folder is the owner's and stays untouched (the extractor copies). Slide locators: `p.N slide M`
(N = PDF page, M = slide index in PDF order; 2-up handouts: top 2N-1, bottom 2N). Handout pages without slide frames
(PowerPoint comment pages, blank halves) are skipped.

## Rights (owner, 2026-12-13)

Public downloads, no login; the site is educational. Publish numbers, facts and plain-word statements; never slide
images or crops; no verbatim slide text beyond a few words. Never copy e-mail addresses, phone numbers or personal
names other than the speakers (slides carry contact e-mails and reviewer comments).

## Extractor contract (one agent per talk or per small batch)

Inputs (read only): `references/talk/<talk_id>/text.md` (per-slide text) and `slides/slide_MM.png` (look at every
slide with a chart, table or diagram: text layers miss chart values, table structure and labels in pictures),
`data/talks/talks.csv`, `data/supply/standards.csv`, `data/schema/component_parameters.yaml` (families),
`data/registry/sources.csv` (is a cited work already in the registry?). Outputs: `data/_staging/talks/<batch>/`
`findings.csv`, `citations.csv`, `summaries.csv` (talk_id,summary), `REPORT.md`; component rows, if any, in
`data/_staging/components/<batch>/` per the pic-component-distill skill. Nothing else is written.

Skip the organizer slides (session agenda, speaker introduction) and title / agenda / thank-you slides.

### Findings: one row per claim a reader would look up

- `kind`: `failure_mechanism` (mechanism + where + accelerating factor + how detected), `stress_test` (test name and
  conditions: temperature, bias, humidity, duration, cycles, sample size), `end_of_life_criterion` (threshold that
  defines failure), `qualification_rule` (lot counts, zero-failure rules, sample sizes, who owns qualification),
  `screening` (burn-in, production screens), `test_method` (how something is measured or tested at volume),
  `design_for_test` (on-chip test structures, monitors, test access), `design_rule`, `field_data` (fleet / field
  failure statistics), `performance_value` (a device or system figure), `roadmap` (dated product or technology
  plans), `market_figure` (market sizes, volumes, costs), `lesson` (the speaker's takeaway, one line).
- `level`: device / chip / module / link / package / system / industry. `families`: component families
  (`;`-separated, component atlas class names) when the finding is about a component kind, else empty.
- `subject`: a few plain words ("Silicon ring modulator heater"); `statement`: your own plain-word paraphrase, at
  most about 240 characters, complete enough to read alone; never a copy of the slide wording.
- Numbers: `parameter` (plain words), `value`, `value_max` (ranges), `unit` as printed (SI symbols), `qualifier`
  (lt / gt / le / ge / approx for "<", ">", "up to", "about"), `condition`. A table of N conditions is N rows only
  when each row is a separate lookup (e.g. one stress test per row); otherwise one row with the set in `condition`.
- `basis`: `speaker_data` (own measurement, test or field data shown), `speaker_statement` (own rule, method or claim
  without data), `standard` (the slide restates a named standard: `standard_printed` = designation and clause as
  printed; `standard_ids` only for rows in `data/supply/standards.csv`), `relayed` (the slide attributes it to
  another source: `cited` = the printed attribution, `citation_id` = its citations row). A number from a chart whose
  caption names a source is relayed. A generic textbook value (dn/dT of silicon) is relayed when cited, else
  `speaker_statement`; prefer skipping textbook facts unless the slide uses them for a reliability argument.
- Ids `fd_<talk_id>-fNN` in slide order; rows an auditor adds get f201+ (second auditor f301+) and are not renumbered; the app sorts by slide. `locator` the slide the claim is on (one slide).
- Plain words for atlas users: no internal ids, decision ids or file names; expand acronyms on first use in a
  statement when they are not standard in photonics (MTTF, HTOL, HAST, EM, TDDB are fine after first use).

### Citations

One row per distinct cited work (`ref_<talk_id>-rNN`), `locators` = every slide citing it, `printed` = the
attribution as printed (short), `citation_type`, `route` (`lit_queue` = a photonic-component or optical-link paper
worth caching for component data; `packaging_atlas` = packaging / FA / thermal papers; `standard`; `none` = market
reports, press, product pages, talks), `status` `unresolved` unless you confirmed the record. `title`, `year`, `doi`,
`url` only from a confirmed record (no network for extractors: leave them for the resolver), `registry_source_id`
when the work is already in `sources.csv` (search by title words or DOI).

### Component metrics (rare)

Only when the speaker shows their own measured value for a named, specific device (a product, a test chip); never for
relayed or generic platform values (component rule: values cited from earlier work are not entered). Follow the
pic-component-distill skill, component id `cmp_talk_<talk_id>_<label>`, locator `p.N slide M`. Report each one.

### Report

`REPORT.md`: per talk, counts by kind and basis, slides skipped and why, values not entered and why, missing
standards (designation + slide), missing orgs, judgment calls, anything the text layer garbled. Final message 5-10
lines.

## Audit (fresh context, read only)

Check every finding at its slide (text.md and the slide PNG): kind, level, families, statement faithful and not
copied, numbers and units, qualifier, basis (relayed vs speaker), citation link, standard. Look for misses (every
slide with a number, criterion, test condition or mechanism table). Write `DevLog/audits/<date>-talk-<batch>-audit.md`
(per-finding ok / imprecise / wrong counts, misses, numbered questions with a recommendation) and
`<batch>/patch.yaml` or a corrected copy of the staging CSVs in a scratch folder; the coordinator applies rulings.

## Pitfalls (pilot, 2026-12-13)

- Handout PDFs carry REPP headers / footers and slide numbers outside the frames: dropped by the extractor; printed
  "Slide: N" footers inside frames differ from the locator index M (use M).
- Text layers list chart tick labels and legend entries as loose lines: read the PNG before entering any chart value;
  render the PDF page at 300-500 dpi for dense charts and tables (`source.pdf`, PyMuPDF).
- Mixed talks: roadmap or product rows without an optical part (electrical interconnect bandwidth, NIC speeds,
  non-CPO switches) are not findings; mention them only as the baseline in the optical row's text or notes.
- A number a later slide repeats without attribution from a relayed slide is entered once, on the relayed row.
- Dimensionless ratios (magnification "15 x"): empty unit, the ratio named in `parameter`.
- Chart values: only points on a printed marker, gridline or label; reference ticks on an axis are not gridlines (say
  which in notes).
- Subagents cannot write `.md` files here: extractors and auditors return REPORT.md / the audit report as their final
  message and the coordinator saves it. Audited CSVs go to `<batch>/audited/` and are merged from there.
- A long deck (more than about 60 findings) is audited by two agents split by slide range; one of them owns the
  citations and the summary.
- Count rows per slide range from the staging CSV before writing split-audit briefs (the CL Lou brief said 68 / 64;
  the CSV held 59 / 73).
- Basis `standard` needs a standard printed on that slide. A clause named on another slide goes into notes, and the
  row stays `speaker_statement`. `standard_printed` holds only what the slide prints.
- Standard-basis rows set `citation_id` to the standard's citation row when the talk has one. Fill `standard_ids`
  from `standard_printed` as soon as the standards rows exist; add missing designations to `standards.csv` by hand
  (D1551).
- One citation row per cited work: "JESD61 / JESD63" is two rows. A citation with no title and no authors (for
  example "IEEE JLT (2023)") routes to `none`.
- Names: keep the authors of cited works, which identify the work. Drop people quoted in press pieces, and never
  copy contact data.
- Resolver: one Crossref request per work (generic client name, no personal data) confirms DOI, title and year.
  Confirmed `lit_queue` papers not yet in the registry go as `adds:` into
  `config/literature/curation/talks_<event>.yaml`. Dry-run with `scripts/lit_curator_adds.py --dry-run --offline`.
- Merging several measurements of one exercise table into a single row is fine; keep the other values in
  `condition`.
- The validator (`rules_talks.py`) now enforces:
  - errors: locator page / slide against the deck layout in `source.json`; internal tokens, e-mail, phone or emoji in
    any served text (findings `cited` and `standard_printed`, citations `printed` and `title` included); citation
    status against its record; standard type with standard route.
  - warnings: a relayed row without a citation link; a statement over 260 characters; a statement sharing 12 or more
    consecutive words with its slide's `text.md`. The verbatim check runs only where the local cache exists, so run
    `validate_db.py` on the machine that holds `references/talk/`.
- A merge batch replaces a table only when it carries that file: a findings-only patch keeps the talk's citations.
- Served finding `notes` appear in the detail panel: describe the slide, never the pipeline ("rows merged").
- Figure-source convention (D1553): a `speaker_statement` row illustrated by a figure credited to another source
  links that source in `citation_id` and leaves `cited` empty (the claim is the speaker's own, so not relayed).
- Never write pipeline words ("relayed", "merged", "extractor") into served statements or notes; describe the slide.
- A framework slide that only lists "photonics" as one tag among many is not a finding of a mixed talk.
- Joint credits (D1555): a slide that prints several sources under several panels without marking which is which
  gets no `citation_id` on its rows (`cited` holds the joint label); never guess a panel-to-source mapping.
- `locators` may include continuation slides with no source line when the data ties them to the source (matching
  numbers, a "(cont'd)" title); say so in notes.
- Text present in the PDF text layer but covered in the rendered slide is not entered (the speaker hid it).
- Micro-LED rows use family `laser` ("Laser / light source"). System-scale failure rates (FIT, MTBF, interruption
  rates) are `field_data` whether the test was stressed or not; the stress goes in `condition`.
- A FIT derived from zero observed failures (1e9 / device-hours) is a bound: say so in `parameter` and notes.

## Pitfalls (phase 2 and deploy, 2026-12-14)

- Write split-audit and merge steps against `<batch>/audited/`; an auditor's scratch copy is not a batch.
- Rebuilding views after midnight changes `generated_on` in every view: restore the views the run did not change
  (compare as JSON without `generated_on`) so the commit holds only real changes.
- In zsh, a file list in one variable is not word-split: use an array (`files=(a b); grep -l x $files`).
- A detail panel value and its parameter need a separator; check the detail screenshot of a row with a parameter.
- A finding deep link (`/components#fd_...`) must switch to Reliability mode and keep `?view=reliability` after the
  panel closes; `shot.mjs` prints both URLs.
- The Cloudflare edge serves the previous build for several minutes after the deploy run ends: check the live site
  after 5 minutes, never sooner.

- Modelled or assumed failure-rate budgets (a waterfall of per-part FIT bounds) are `performance_value`;
  `field_data` is for observed fleet or test statistics. System operating targets (uptime, failover time, MTTR,
  diagnostics coverage) are `design_rule`; `qualification_rule` only for targets parts are qualified against (D1559).
- A footnote naming the source of one input of the speaker's own model makes only that input's row relayed; rows
  derived from it keep the link with `cited` empty (D1559).
- Model or simulation output (simulated curves, model lifetimes) is basis `speaker_statement`; `speaker_data` only for
  measured, test or field data (D1560).
- Gridline brackets go in `value` / `value_max` when they are the honest reading; a marker on a gridline is `approx`
  at that gridline (D1560). Served citations print a site name and date, not a bare URL path.
- One row per lookup: a qualification table (AEC-Q100 Table 2) is one row per test with grades, alternatives and the
  sample plan in `condition`, not one row per grade; a mission-profile table is one row per profile quantity (D1561).
- Acronyms and region codes stay as printed unless the slide expands them (ME, NA, HTD, BPM, CIP); a guessed
  expansion counts as wrong. A value without a printed unit goes to notes, not `value` (D1561).
- Protocol or interface labels on a diagram (GEM, SECS) are not cited works: keep them in `standard_printed` when they
  name the interface, no citation row. Vehicle-architecture counts, vendor product maps, publication-count charts
  and intro taglines are removed. A hedged slide claim ("may be") keeps the hedge (D1561).
- Mixed decks (photonics plus packaging): the photonics extraction drops rows without an optical part; a second
  extractor takes those items, listed by the coordinator, into the advanced-packaging-atlas batch
  `talk_r25_<name>_pkg`.
- Auditors write only inside their own `audit_<short>/` folder, never in the scratchpad root: two auditors overwrote
  each other's `render.py` (2026-12-14). Extractor reports may quote ids that differ from the CSV; audit by the CSV ids.
- New `standards.csv` ids follow D59: `std_` plus the designation without the body prefix (`std_dr_4_14` for JEDEC
  DR 4.14); the validator rejects `std_jedec_dr_4_14`.
- Packaging atlas (since 2026-12-14): `validate_talks.py`, `talk_merge_staging.py`, `build_talks_view.py`; never run its
  `build_views.py` while its paper tables carry uncommitted work; commit only the talk files by name.

## Pitfalls (REPP 2024, 2026-12-15, DevLog-038)

- File names without a separator (`REPP18Bhattacharya.pdf`): `--strip-prefix REPP`; `talk_extract.py` splits the number from the name.
- A deck known only by a web page (tutorials): the talks row and the finding links use the page address without a `#page=` anchor; never
  invent a file address. A year-only `given_on` is valid when no date is printed.
- Simulated thermal cycles are `test_method`; `stress_test` is for tests that were run or specified; measured results of such a test are
  `performance_value` (D1606, D1607).
- Product or software talks: download, contributor and integration counts, logo walls, speed claims against a competitor and feature
  lists are not findings (D1605); a handful of rows is a fine result.
- A slide its author marks as restricted gives no row, in the staging files too, even when the file is public; tell the owner.
- `speaker_data` needs "measured", "fabricated" or an own test on that slide; a heading on another slide does not carry over (D1608).
- A reference number inside a table copied from another paper ("[3]") belongs to that paper's list: no citation link (D1611). An author-year
  label can be identified through the reference list of the speaker's own cited paper (one Crossref request).
- Two printed conditions or two packages are two rows, never a `value` to `value_max` range.
- A legend box can hide the end of a curve: check the embedded picture before reading "the curve stops".
- A tutorial of hundreds of slides: one extractor with a fixed slide range found by text search; packaging parts as a slide-range list.
