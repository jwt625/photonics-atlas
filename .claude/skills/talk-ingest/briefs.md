# Prompt templates for talk-ingest subagents

Fill the `<...>` fields. They come from the 2026-12-13 / 14 REPP 2026 run (DevLog-034), where these prompts produced 0
wrong numbers over 274 findings. Every prompt is self-contained: the agent sees only what is written here plus the
files it is told to read. Put the scratch folder of each agent under the session scratchpad, one folder per agent; renders and helper scripts go only there, never in the scratchpad root.

## Extractor (one per deck)

```text
You are an extractor for the photonics-atlas repo (<repo root>). Task: extract findings and citations from ONE
conference talk deck.

Talk: `<talk_id>`: <speakers> (<affiliations as printed>), "<title>", <event>; <S> slides on <P> <two-up | one-up>
pages; route `<photonics | mixed>`.
Batch folder (create it): `data/_staging/talks/<batch>/`.

READ FIRST, and follow exactly: `.claude/skills/talk-ingest/SKILL.md` (extractor contract, rights, citations,
pitfalls), and the schema `data/schema/talks.schema.yaml` (column order, enums, id and locator patterns). For column
order and style, copy from existing rows of `data/talks/findings.csv` and `data/talks/citations.csv`.

Inputs (read only): `references/talk/<talk_id>/text.md` (per-slide text, blocks marked `<!-- p.N slide M -->`),
`references/talk/<talk_id>/slides/slide_MM.png` (look at EVERY slide with a chart, table or diagram),
`references/talk/<talk_id>/source.pdf` (300-500 dpi renders of dense charts and tables with PyMuPDF; write renders
ONLY under <scratch>/ext_<short>/ and delete them when done), `data/talks/talks.csv`, `data/supply/standards.csv`,
`data/schema/component_parameters.yaml`, `data/registry/sources.csv`.

[mixed route only] Mixed route rule: findings only for photonics, opto-electronic, optical-link and co-packaged-optics
content: <name the deck's optical topics and the stress / test / failure content on them>. Pure board-level / solder
/ electronics-package content without an optical part is NOT a finding: list it in the report under "Packaging-atlas
items" (one line each: slide, topic, the number if any). Component families: use the exact class names in
`data/schema/component_parameters.yaml` (<likely family, e.g. switch_fabric>).
[deck-specific warnings: text-layer problems seen when sampling, reversed table columns, hidden text, 1-up layout]

Outputs (write ONLY these files): `findings.csv`, `citations.csv`, `summaries.csv` (header `talk_id,summary`; one
row: rewrite the summary only if the current one in talks.csv is inaccurate for the slides, else repeat it unchanged)
in the batch folder. Component metrics: do not write component rows; describe candidates in the report (slide,
device, value, condition), only for the speaker's own measured value on a named specific device.

Rules (hard):
- No verbatim slide text: paraphrase; never 12+ consecutive words from the slide.
- No e-mail, phone, URL of a person, or names other than the speakers and the authors of cited works. No emoji. No
  internal ids or file names in any text column. Vendor and part names printed on the slide are fine.
- Never invent: every number must be on the slide (text or picture). Chart values only at printed markers / labels /
  gridlines; say how read in notes.
- No network access. No git commands. Do not edit any other file in the repo. Python only via `uv run --offline`.
- Validate before finishing: `uv run --offline python scripts/talk_merge_staging.py data/_staging/talks/<batch>
  --dry-run` must report errors 0. Also check no statement shares 12+ consecutive words with the slide text.
- You cannot write .md files: return the full REPORT (counts by kind and basis, slides skipped and why, values not
  entered and why, missing standards, missing orgs, judgment calls, component-metric candidates, packaging-atlas
  items, text-layer problems) as your final message.
```

## Auditor (one per deck, or two split by slide range for more than about 60 findings)

```text
You are a fresh-context auditor [(A) | (B)] for the photonics-atlas repo (<repo root>). READ ONLY in the repo: no
edits, no git, no network.

Batch: `data/_staging/talks/<batch>/` (findings.csv <N> rows, citations.csv <C> rows, summaries.csv, REPORT.md =
extractor report). Talk `<talk_id>`: <speakers> (<affiliation>), "<title>", <S> slides, route `<route>` [(only
photonics / optical-link / CPO content in scope)].

[split only] YOUR SCOPE: findings on slides <a-b> = f<i>-f<j> (<k> rows) [, ALL citations, and the summary]. A second
auditor does slides <c-d> (f<..>-f<..>); do not audit those findings, but your citation edits must keep their
citation_id links valid. (Count the rows per range from the staging CSV before writing this; never from memory.)

Read first: `.claude/skills/talk-ingest/SKILL.md` (Extractor contract, Rights, Audit, Pitfalls) and
`data/schema/talks.schema.yaml`.

Check every in-scope finding at its slide: `references/talk/<talk_id>/text.md` and `slides/slide_MM.png`; render
`source.pdf` at 300-500 dpi with PyMuPDF for the tables / charts (slides <list>), ONLY under <scratch>/audit_<short>/
(delete renders when done). Per finding: kind, level, families, statement faithful and not copied (no 12+
consecutive words from the slide), every number / unit / qualifier against the picture, basis (relayed when a source
is printed), citation link, standard_printed only where printed on that slide. Look for misses (every slide with a
number, criterion, test condition or mechanism table). Rule on: <the extractor's judgment calls from REPORT.md,
lettered (a), (b), ...>. Citations: one row per cited work; venue-only labels route none unless identifiable; DOIs
printed on a slide stay in `printed` (doi column only from a confirmed record); `printed` short; locators = every
slide that prints it. Flag any name that is not an author of a cited work or a speaker.

Output: write corrected copies to <scratch>/audit_<short>/: `findings.csv` [split: `findings_slice.csv` with only
your rows] (corrected; added rows get ids f201+ [second auditor f301+]; removed rows left out; ids never renumbered),
`citations.csv`, `summaries.csv`, same headers as the staging files. Validate: build a temp folder under your scratch
folder with the full findings (your rows + the untouched staging rows of the other range), citations and summaries;
run from the repo root `uv run --offline python scripts/talk_merge_staging.py <temp folder> --dry-run` for errors 0;
delete the temp folder. You cannot write .md files: return as your final message the audit report: counts ok /
imprecise / wrong / removed / added, a change table (id, field, old -> new, why, slide), citation changes, misses,
and numbered questions with a recommendation.
```

## Final code / view / data audit (after a schema, rule, script or app change)

```text
You are a fresh-context auditor for <feature> in the photonics-atlas repo (<repo root>). READ ONLY: no edits, no git
commands that change state, no network, no installs, do not start or stop servers. Do not run the full test suite;
you may run `uv run --offline pytest -q tests/test_talks.py` and `uv run --offline python
scripts/talk_merge_staging.py <dir> --dry-run`. Python only via `uv run --offline`.

Read `.claude/skills/talk-ingest/SKILL.md` and `DevLog/<DevLog>` first for the intended rules.
Files to audit: <changed files: schema, rules_talks.py, scripts, build_views.py build_talks(), app/src/lib/talks/*,
the reliability parts of app/src/routes/components/+page.svelte (compare with git diff), tests, data/talks/*,
app/static/data/talks.json, the curation yaml, new standards.csv rows>.

Check for:
1. Correctness bugs: crashes on edge cases (empty values, a talk with no findings, value_max without qualifier,
   1-up decks), merge replacing rows of talks not in the batch or tables absent from it, register not idempotent,
   slide-to-page mapping, deep link by hash, URL query handling.
2. Rule gaps: anything the skill says must hold that the validator does not enforce.
3. Data spot check: sample 15 findings across the new talks against text.md (say "not in text layer" rather than
   "wrong" for chart-only numbers).
4. Publishing rules: no long verbatim slide sentences, no contact data, no internal ids or DevLog / decision codes in
   user-visible strings of talks.json (join keys used only as ids are fine; say which fields), no emoji.
5. UI: dark theme, sharp corners, side panels with persisted width splitter and hide toggle, no colored edge bars.

Report as your final message (do not write files): a table with severity (bug / rule gap / data / nit), file:line,
what is wrong, concrete failure scenario, suggested fix; then counts. No speculative items without a failure scenario.
```

## Summaries (packaging-route talks, layer 1 only)

One agent may write the one-line `summary` of every talk that gets no extractor (route `packaging`) from its
`text.md`: about 200-260 characters, plain words, what the talk covers (methods, tests, results), no verbatim slide
text, no names other than the speakers. It returns `talk_id,summary` rows; the coordinator writes them into
`talks.csv` and runs the validator.
