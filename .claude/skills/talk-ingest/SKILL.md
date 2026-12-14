---
name: talk-ingest
description: Ingest conference talk slide decks (corpus `talk`, e.g. IEEE REPP 2026) into the atlas - cache and per-slide text, registry rows, talks table, findings (methods, stress tests, end-of-life criteria, failure mechanisms, standards, field data, roadmap and market figures, lessons), cited-source queue, and component metrics only for the speaker's own device data. Use when adding a new event's slides, extracting or auditing talk findings, resolving talk citations, or changing data/talks/ and its schema.
---

# Conference talk slides ingest

Plan and decisions: `DevLog/DevLog-034-conference-talk-slides-ingest.md` (D1540-D1546). Schema:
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

## Coordinator commands

```sh
uv run python scripts/talk_extract.py --inbox <download dir> --event <event slug> --url-base <public folder URL>
# edit data/talks/talks.csv (title, speakers, affiliations as printed, org ids, route, session) for new talks
uv run python scripts/talk_register_sources.py            # sources.csv rows + talks.slides; idempotent
uv run python scripts/talk_merge_staging.py data/_staging/talks/<batch> --dry-run   # 0 errors, then without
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
