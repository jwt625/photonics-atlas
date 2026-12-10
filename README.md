# Photonics Atlas

A traceable atlas of integrated photonics built from published work: PIC components with their reported performance
and geometry, a foundry PDK benchmark, the supply chain behind them, the people and organizations that publish them,
and the history of guided-wave and integrated photonics from 1842 on. Live at
https://outside5sigma.com/photonics-atlas/.

![Foundry PDK benchmark: best published value per foundry and platform, row best and second best emphasised](docs/screenshots/benchmark.png)

![History story: the 1960 ruby laser assembled in 3D, with the traced patent drawing and the part list](docs/screenshots/history-story.png)

![History timeline: milestones by era colored by topic, story cards for the showcase milestones](docs/screenshots/history-timeline.png)

![Component layouts: true-scale top views and cross-sections from reported dimensions and source figures](docs/screenshots/layouts.png)

![Dashboard: counts, publications by year and type, fabricating organizations and vendors](docs/screenshots/dashboard.png)

![Chips: a silicon AWG spectrometer die reconstructed from its published picture, in the embedded layout and LVS viewer, one spiral row selected](docs/screenshots/chips.png)

- **PIC components** (couplers, splitters, resonators, WDM, phase shifters, electro-optic modulators, detectors, lasers,
  amplifiers, ...):
  long-format values with conditions, scope, basis and locator, per-class tables, plots and true-scale layouts;
- **foundry PDK benchmark**: foundry x platform columns, building-block rows, the best published value per cell with
  its provenance on hover; also a self-contained page (`app/static/pdk-benchmark.html`);
- **supply chain / vendors** (wafers, foundries, lasers, fiber and connectors, packaging materials and tools, test
  instruments, reliability standards);
- **people / affiliations** (absorbs the photonics lineage graph) on a shared registry of organizations, org events and
  source documents;
- **history**: milestones from 1842 on in seven eras, with scroll-driven 3D stories that assemble landmark devices,
  processes and plots from the original publications.
- **chips**: whole-chip layouts reconstructed from published die pictures, backed by the paper's text, shown in an
  embedded [gdsjam](https://gdsjam.com) layout and LVS viewer (GDS, netlist manifest and layer properties on Hugging Face).

All of it is one SvelteKit static app (GitHub Pages, built by `.github/workflows/deploy.yml` on every push to `main`).
The [EO modulator atlas](https://github.com/jwt625/eo-modulator-atlas) data now live here as the `modulator` family
(its tables frozen in `data/eo/`; the EO repo keeps the simulation engine). The
[advanced packaging atlas](https://github.com/jwt625/advanced-packaging-atlas) stays canonical for its own tables;
this repo reads it through a read-only adapter and maps its organizations into the shared registry.

## Current state (2026-12-02)

- Counts (computed by `scripts/build_views.py` from the tables): 9654 components (109 classes in 21 families, 33
  platforms) with 65042 values (18737 measured) from 2299 publications, years 1962-2026; 2193 organizations; 11007
  public people with 22941 published affiliations in 2954 publications; supply: 5686 stated uses, 807 vendors, 2241
  products, 39 foundry processes, 24 standards, 407 reliability tests; 3355 publications cited in all. Since
  2026-11-07 (3982 components / 23730 values / 1080 organizations): daily literature rounds, an organization round
  (+999 organizations, +562 aliases), a supply scanner re-run over the grown corpus (+722 products, +1449 uses), and
  parameter registry additions (+76 parameters) with a back-fill over the merged batches. On 2026-12-02 the EO
  modulator atlas was consolidated as the `modulator` family: 522 modulator components from 216 of its 235 papers,
  each paper re-read for missing values (extinction ratio, operating points, geometry) and audited, with categorical
  facts in a new attribute table ([DevLog-021](DevLog/DevLog-021-eo-modulator-consolidation.md)).
- Foundations: shared registry of organizations, org events and source documents
  ([DevLog-001](DevLog/DevLog-001-p0-foundation.md)); component atlas with a per-class parameter registry
  ([DevLog-002](DevLog/DevLog-002-p1-component-atlas.md)); supply chain ([DevLog-003](DevLog/DevLog-003-p2-supply-chain.md));
  people and dated affiliation observations ([DevLog-004](DevLog/DevLog-004-p3-people.md); review queue and derived
  transitions stay local and git-ignored).
- Literature corpus: 2043 registered `lit:` papers, started from a scored, curated list (OpenAlex / Crossref / arXiv
  harvest, owner adds), fetched politely, extracted to page-marked text and figure renders (OCR for scans)
  ([DevLog-006](DevLog/DevLog-006-literature-scouting.md)); a daily retrieval and ingestion run (`scripts/lit_daily.sh`,
  runbook in [.claude/skills/pic-component-distill/daily-run.md](.claude/skills/pic-component-distill/daily-run.md));
  OFC 2026 papers and author headers
  ([DevLog-008](DevLog/DevLog-008-ofc-header-extraction.md), [DevLog-011](DevLog/DevLog-011-lit-author-affiliations.md)).
- Next caching rounds come from the corpus itself: works cited in the comparison tables and trend plots of cached papers
  (benchmark-citation snowball, 1249 new works; [DevLog-019](DevLog/DevLog-019-benchmark-citation-snowball.md)) and
  from their parsed reference sections, matched offline against the corpus and ranked by citing count (reference
  graph, 2640 new works cited by 3+ corpus papers; [DevLog-020](DevLog/DevLog-020-reference-graph.md)).
- Historical layer ([DevLog-016](DevLog/DevLog-016-historical-literature.md)): a 523-paper list (295 core, with DOIs
  and directly responsible individuals) over seven eras, 1842-2020; 188 pre-2000 papers registered (archive.org volume
  cuts and OCR for scans); 79 milestones with key figures, plus component rows for the historical devices.
- Distillation: every paper goes through a distill agent and an independent fresh-context audit before merge; audit
  corrections are replayable `patch.yaml` files per staging batch ([DevLog-007](DevLog/DevLog-007-lit-distill.md)).
- App ([DevLog-010](DevLog/DevLog-010-views-and-org-hub.md), [DevLog-012](DevLog/DevLog-012-load-performance.md),
  [DevLog-013](DevLog/DevLog-013-ui-tables-and-layouts.md)): dashboard, organizations and org hub, per-class
  component tables with column filters, explore plots, curated true-scale layouts (a layout the source does not fix
  is not drawn), supply, people. Viewer-facing: sources are shown as publications; no pipeline fields are served.
- Foundry PDK benchmark ([DevLog-014](DevLog/DevLog-014-pdk-benchmark-table.md),
  [DevLog-015](DevLog/DevLog-015-foundry-coverage-tsmc-tower.md)): 29 foundry x platform columns (SiPh 16, SiN 11,
  TFLN 1, InP 1; SiN columns for AMF / IME, IHP, imec and LioniX added since 2026-11-07), 18 rows, 104 publications;
  rules and choices in `config/benchmark.yaml` (basis filter, telecom window, ranges ranked at their
  midpoint, pinned columns, foundry by author affiliation when a paper names no fab, marked customer-spec and
  private-communication values).
- History tab ([DevLog-017](DevLog/DevLog-017-history-showcases.md), [DevLog-018](DevLog/DevLog-018-history-stories-video.md)):
  expanded view (default: eras with milestone cards and 16 scroll-driven stories, from Colladon's 1842 water jet to
  2018 TFLN modulators, each with Play, part hover and the traced public-domain drawing where one exists) and compact
  view (serpentine timeline); color by topic, institution, material or era; search; detail panel with the event, the
  people and the key figure. Story specs live in `data/history/showcases/`, scene modules in
  `app/src/lib/history/showcases/`, the runtime contract in `app/src/lib/history/showcase/README.txt`; authoring and
  audit workflow in [.claude/skills/history-showcase/SKILL.md](.claude/skills/history-showcase/SKILL.md).
- Chips tab ([DevLog-024](DevLog/DevLog-024-pic-layout-and-lvs-viewer.md), candidates in
  [DevLog-023](DevLog/DevLog-023-pic-micrograph-layout-candidates.md)): 3 reconstructed chips in an embedded gdsjam.com
  viewer with the LVS view; the Infinera 1.6T PIC (from a die micrograph) plus two pilots of the paper-backed workflow,
  a four-channel TFLN WDM transmitter (67 components, 8 nets) and a 127-arm silicon AWG spectrometer die (441
  components). Workflow and shared harness in
  [.claude/skills/pic-layout-reconstruct/SKILL.md](.claude/skills/pic-layout-reconstruct/SKILL.md).

## Data conventions

Schema and binding rules: [data/schema/registry.schema.yaml](data/schema/registry.schema.yaml). In short: empty cell =
not stated by any source; renames, spin-offs, acquisitions and mergers are events between separate organizations,
never aliases; printed strings map by normalized name, curated alias or exact ROR name match (no fuzzy matching);
ISO dates (`YYYY`, `YYYY-MM`, `YYYY-MM-DD`); evidence grades A-D, X. Non-open-access sources contribute facts and
locators only: cached PDFs, extracted text and figure renders stay local and git-ignored (`references/*/source.json`
metadata is committed).

## Workflow

Python 3.12 with [uv](https://docs.astral.sh/uv/):

```sh
uv sync --extra dev
uv run python scripts/validate_db.py
uv run pytest -q
uv run ruff check . && uv run mypy
```

Building the registry needs the input repos next to this one (paths in `config/inputs.yaml`, relative to the parent
directory; override with `PHOTONICS_ATLAS_INPUTS_ROOT`) and the pinned ROR data dump (CC0; version in
`config/inputs.yaml`, Zenodo record 23500708) unpacked in `cache/ror/`. Writers support `--dry-run` and write
timestamped logs plus JSONL progress to `logs/`. The registry is curated data, not a from-scratch build: every hand
decision lives in a config file (`config/org_seed_overrides.yaml`, `config/org_curation_overrides.yaml`,
`config/event_participant_map.yaml`, `config/registry_corrections.yaml`). Run in this order:

| step | script | writes |
|---|---|---|
| 1 | `seed_org_registry.py` | appends new EO / packaging / lineage orgs and aliases (existing rows untouched) |
| 2 | `add_ror_orgs.py` | appends orgs/aliases resolved through ROR; writes the unmapped OFC strings to `data/_staging/org_curation/unmapped_<run>.csv` |
| 3 | `merge_org_curation.py` | appends reviewed curation decisions (`data/_staging/org_curation/batch_*/decisions.csv`); regenerates `skipped.csv` |
| 4 | `build_sources.py` | regenerates the eo/pk/ofc2026/blog/lin rows of `sources.csv`; keeps rows of other corpora (web, ds) |
| 5 | `merge_org_events.py` | regenerates `org_events.csv` / participants from lineage + staged research (hand-added event ids are kept), appends orgs it needs, replaces the web rows of `sources.csv` (cited sources only); needs step 4 |
| 6 | `apply_registry_corrections.py` | applies `config/registry_corrections.yaml` in place (idempotent) |
| 7 | `build_org_crosswalk.py` | regenerates `data/crosswalk/org_crosswalk.csv`; exit 1 when the P0 acceptance fails |
| 8 | `build_views.py` | regenerates `app/static/data/{registry,components,supply,people}.json` (committed; the Pages build serves them; people: public rows only) |

Atlas tranches on top of the registry (each validated by `validate_db.py` through its schema file and rules module):

| script | writes |
|---|---|
| `scan_component_candidates.py`, `scan_ofc_candidates.py` | candidate lists and batch files in `data/_staging/components/` |
| `merge_component_staging.py <batch>` | appends a validated distillation batch to `data/components/` (`--replace` for patched batches) |
| `patch_component_staging.py <batch> <patch.yaml>` | applies coordinator / audit corrections to a staging batch (idempotent) |
| `build_supply_seed.py` | append-only supply tables in `data/supply/` from EO papers and packaging metrics (`data/supply/curation.yaml`) |
| `scan_vendor_models.py` | vendor / model candidates from cached paper texts (`config/supply_scanner.yaml`): git-ignored JSONL with context in `data/_local/supply/scan/`, text-free `candidates.csv` per batch in `data/_staging/supply/products/<batch>/` |
| `build_supply_staging.py <batch>` | reviewed batch (`review.csv`) -> staged `products.csv` / `product_usage.csv` with page checks and validation; vendor gaps to `data/_staging/supply/org_requests.csv`; `--merge` appends to `data/supply/` (after audit) |
| `build_people.py`, then `derive_transitions.py` | people tables in `data/people/`; review queue and transitions in git-ignored `data/_local/people/` |

Literature and benchmark:

| script | writes |
|---|---|
| `lit_curator_adds.py`, `lit_select.py --delta`, `lit_build_queue.py --delta` | curated cache list and retrieval queue in `data/_staging/literature/` (previous rows kept verbatim) |
| `lit_fetch_oa.py`, `lit_fetch_browser.py`, `lit_ingest_inbox.py`, `lit_extract.py`, `lit_ocr.py` | `references/<paper_id>/` (PDF, `text.md`, figures; only `source.json` is committed); `lit_ocr.py` rewrites `text.md` of scans (macOS Vision) |
| `lit_register_sources.py` | `lit:` rows of `data/registry/sources.csv` |
| `lit_daily.sh <day>` | one day of the retrieval queue end to end (fetchers, extraction, inbox ingest, registration, validation); timestamped log in `logs/` |
| `bench_prefilter.py`, `bench_resolve.py`, `bench_curate.py`, `bench_prepare.py` | benchmark-citation snowball: comparison-table / trend-plot citations -> `data/_staging/literature/bench_cache_list.csv` -> cache list and retrieval queue |
| `lit_refgraph.py`, `refgraph_prepare.py`, `refgraph_queue.py` | reference graph: parsed reference sections matched offline to the corpus -> `data/_staging/literature/refgraph_cache_list.csv` -> cache list and retrieval queue |
| `build_benchmark.py` | `app/static/data/benchmark.json` from `config/benchmark.yaml`; then `cd app && node scripts/build-benchmark-html.mjs` for the standalone page |

History:

| script | writes |
|---|---|
| `hist_prepare.py`, `hist_ia_extract.py` | historical selection queued into the lit pipeline; papers cut from archive.org volume scans into `references/_inbox/` |
| `hist_make_batches.py`, `hist_apply_patch.py`, `hist_merge_milestones.py` | `data/_staging/history/hist_NN/` batches, audit patches, merged `data/history/milestones.csv` |
| `build_history_view.py` | `app/static/data/history.json` (eras, milestones, tags, linked components) |
| `app/scripts/showcase-thumbs.mjs` | story thumbnails for the compact view (`app/static/data/showcases/thumbs/`, dark and light) |
| `app/scripts/showcase-video.mjs`, `showcase_video_downsample.py`, `showcase_video_grid.py` | stories video: frame-exact capture, supersampling, grid compositor (output in git-ignored `cache/showcase_video/`) |

Chips (gdsfactory, KLayout: `uv sync --extra layout`):

| script | writes |
|---|---|
| `python -m pic_layouts.harness.run --chip pic_layouts/chips/<slug> all` | build, layout checks, LVS manifest, layer properties, negative tests (outputs git-ignored in `pic_layouts/chips/<slug>/outputs/`, published to the Hugging Face dataset `jwt625/gdsii`) and the preview in `app/static/pic_layouts/<slug>/` |
| `build_pic_layouts.py` | `app/static/data/pic_layouts.json` from each `chip.yaml` (checks images and the paper's source row; read-only inputs) |

`validate_db.py` (reader) checks everything against the schema.

App (Node 22+, pnpm):

```sh
cd app
pnpm install
pnpm dev        # or: pnpm check && pnpm test && pnpm build
```

## Rights

Registry data: facts with source locators. ROR data is CC0. Source documents keep their own rights; see `access`,
`license` and `redistribution` in `sources.csv`.
