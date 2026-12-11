---
name: pic-component-distill
description: Distill photonic integrated circuit component data (couplers, splitters, resonators, WDM filters, reflectors, polarization devices, phase shifters, modulators, photodetectors, lasers, amplifiers, isolators, waveguide loss and inter-layer transitions) from a paper into component rows and long-format metric rows with conditions, scope, basis and locator. Use when adding or auditing component data in this repo, and for the daily literature caching and ingestion run ("run today's caching and ingestion").
---

## Daily caching and ingestion run

For "run today's caching / ingestion", follow `daily-run.md` in this folder. It holds the standing owner
authorization (no questions: open routes, IEEE with `--wait-login`, Optica OA runner all launched at once; publisher
browser not run; no fetch dry run; ingestion only after all caching finishes; commit and push at the end), the exact
commands, helper scripts in `scripts/`, and the five subagent brief templates.

# PIC component distillation

Input: one source already in the registry (`data/registry/sources.csv`: `lit:<paper_id>` for this repo's literature
corpus; also `eo:`, `pk:`, `ofc2026:`) and its cached text.
Output: rows for `components.csv` and `component_metrics.csv` (staging directory named by the task), plus a short
per-paper report. Read before first use: `data/schema/components.schema.yaml` (columns, enums, rules c1-c6),
`data/schema/component_parameters.yaml` (classes, subtypes, parameters, units, conventions),
`DevLog/DevLog-002-p1-component-atlas.md` (decisions D30-D84), and for `lit` batches the DevLog-007 decision tables.

The component rows also feed other views: the fab / facility orgs and `process_name` feed the foundry PDK benchmark
(DevLog-014 / DevLog-015) and the org hub (DevLog-010); author affiliations come from the separate header batches
(DevLog-011) and vendor / product usage from the supply scan (DevLog-003). The contract for those fields is in
"Contract v7" below; the coordinator steps are in "Coordinator workflow".

## Repo layout you need

- `data/registry/`: shared registry. `sources.csv` (source_id, access, redistribution), `organizations.csv` +
  `org_aliases.csv` (org ids for `fab_org_ids` / `facility_org_ids`). Read-only for you.
- `data/components/`: merged component tables. Read-only for you; write only in your staging directory.
- `lit` inputs (this repo, read-only): `references/<paper_id>/text.md`, `figures/page_NN.png`, `source.json` (see
  Contract v6).
- EO paper inputs (moved in 2026-12-02, DevLog-021; read-only): `references/eo/<paper_id>/text.md` (page-delimited by
  `<!-- page N -->`), `references/eo/<paper_id>/figures/page_NN.png` and `img_pNN_k.png`, the frozen EO tables in
  `data/eo/` (`devices.csv`, `evidence/<paper_id>.yaml`, `papers.csv`, `candidates.csv`).

## Hard rules

1. Empty = not reported. Never estimate, never use memory, a review, another paper's table or another version of the
   paper. A value comes from this source's text, table or figure, with a locator, or it is not entered.
2. Modulators are in scope (DevLog-021, 2026-12-02; supersedes the old rule that kept them in the EO atlas):
   family `modulator` (mzm, iq_mzm, ring, cavity, eam, phase, free_space, other), parameters and categorical
   attributes (`component_attributes.csv`) as in `eo-gapfill.md` "Modulator rules". One modulator row per drive
   configuration (Vpi convention); other operating points are metric conditions. Side components of an EO paper list
   the EO device rows they serve in `host_device_ids` (the modulator rows carry their own EO device id there). EO
   papers are re-ingested in `eo_gf_NN` batches (`eo-gapfill.md`).
3. Values cited from earlier work (reference number, "previously reported") are not entered, and neither are values
   computed from them.
4. Basis by how the number was obtained, not by the paper's verb:
   - `measured`: read directly from the source's own measurement, including a dedicated test structure (even if the
     paper says "estimated from test-structure measurements"; quote the word in notes).
   - `derived`: arithmetic on the source's own stated measurements (difference of two structures, cascade divided by
     N, halving); formula in notes.
   - `author_estimate`: the result rests on an assumed, nominal or cited input, or a loss-budget term whose origin the
     paper does not state (note "origin not stated").
   - `simulated`, `design_target` (dimensions stated as design unless SEM/AFM-measured), `extracted_from_figure` (read
     off a plot; note the figure and reading uncertainty), `specification` (datasheet / nominal value of a purchased
     part, e.g. the MFD of the fiber a coupler is designed for).
5. Registry conventions are binding: loss positive dB (quote the source sign in notes); crosstalk, isolation and
   extinction as positive suppression magnitudes; 1-dB vs 3-dB vs FWHM widths never converted; linear % kept in %
   parameters; angles as printed.
6. Scope is mandatory on loss parameters and says what the number refers to; `method` says how it was isolated;
   `excludes` says what was subtracted:
   - `per_component`: one instance of an on-chip component (splitter, MMI, converter, crossing) isolated from a
     cascade or reference structure. A 1xN or 2x2 value below the ideal split is `excess_loss_db`.
   - `per_coupler` / `per_facet`: a fiber coupler or facet isolated individually (cutback, de-embedding).
   - `loopback_half`: half of a two-coupler (loopback, back-to-back) measurement.
   - `per_interface` (chip-chip), `fiber_to_fiber`, `on_chip_excess`, `device_total`, `de_embedded` (a device-level
     value with the couplers removed), `unspecified` (the paper does not say; note, never a guess).
7. Bounds and approximations: `over`, `>`, `below`, `<`, `about`, `~`, `up to` -> number + `qualifier`
   (gt / lt / approx / le); "as low as" -> `statistic: best`; "typical" -> `statistic: typical`. Ranges: `value` and
   `value_max`. Spectral values: one metric row per wavelength, or `wavelength_nm` + `wavelength_max_nm` when one
   value holds over a range. One value stated once for several bands is one row (`band: unspecified` + note), not one
   row per band.
8. Wavelength conditions: when the value has no stated wavelength but the device's operating band is stated, enter that
   band with `wavelength_inferred: true` and the reason in notes; when nothing is stated, `band: unspecified` + note.
9. Row granularity: one component row per physical design; operating points are metric conditions; a sibling design
   (different length) is a new row. Every component row needs at least one performance metric: geometry-only items
   are not rows (mention them in the report). Design-only components: `row_kind: design`; a component that exists on the paper's fabricated chip stays
   `fabricated` even if only simulated values are reported for it (D80e).
10. Classes: on-chip inter-layer / inter-material transitions (Si-SiN, SiN-BTO, Si-TFLN couplers, monolithic or bonded
    on the same chip) are `waveguide_platform.transition` with `transition_loss_db`; `chip_chip_coupler` is between
    separate dies (laser-to-PIC butt, die-to-wafer, photonic wire bond). A ring used as a channel filter is
    `wdm.mrr`; a ring for loss extraction `resonator.ring`; band-stop / Bragg / photonic-crystal mirrors `reflector`.
11. Platform = the stack that guides light in this component (not blindly the EO host's): single-layer parts take
    their layer's value (`soi`, `sin`, `lnoi_strip` for fully etched TFLN, `suspended_gaas`), inter-layer transitions
    the hybrid value, with details in `core_material`. Report EO platform values that look wrong.
12. Organizations: `fab_org_ids` = the org the paper states fabricated this component (foundry, company, MPW service,
    "fabricated by X"), or the authors' own org when the paper says the authors fabricated it and that org is
    unambiguous (all authors at one company or institution); the vendor of a purchased device under test; a company
    that only supplied a wafer or film is a note. `facility_org_ids` = a shared facility
    where the work was performed or whose use or fabrication support is acknowledged ("performed at", "made use of",
    "support for the fabrication"); thanks to staff, operations teams or for training are not entered. Use registry org ids; an org missing from
    the registry goes in the report (name as printed + locator).
13. Measurement equipment (lasers, detectors, amplifiers of the setup) is not a component row.
14. Locators: `p.N` = page of the EO `text.md` (`references/eo/<paper_id>/text.md`) (packaging atlas texts the same), plus `Fig. 3(b)` / `Table I` /
    `Sec. 2`; OFC extracted text has no page markers: `p.~N` (nearest preceding `_page_K_` image reference, N = K + 1)
    or `pNA` before the first one, always followed by the section / figure (D4). Rights: most sources are not
    open-licence: facts and locators only, no quotes beyond a few words in notes, never figures or text. Never copy
    e-mail addresses. No emoji. ISO dates. No network requests.
15. Notes are read by atlas users: give the reason in plain words ("not one org: authors at Southampton and Tianjin",
    "measured: the paper prints it as its own result"). Never cite this guide or the repo's bookkeeping in notes or
    `why` text that ends up in notes: no rule numbers ("rule 12"), contract versions ("Contract v7"), decision ids
    ("D851"), batch or audit ids, EO lettered conventions or component / metric ids. These go in the batch report.

## Contract v4 additions (D80-D82, 2026-10-20)

- Basis: explicit arithmetic or any value that differs from the printed number -> `derived`; standard fit of own data ->
  `measured`; design-stated performance -> `simulated` if computed / simulated, else `author_estimate`.
- fab_org_ids needs an explicit fabrication statement naming the authors or an org; "we developed" / passive
  "fabricated" / all authors at one org are not enough. Grant / program acknowledgements are not facilities; the owner
  of a named facility is not a facility.
- Pre-merger papers point to the time-correct facility orgs (SNSF / SNF, not nano@stanford).
- Supplement locators: `p.N Supp. <label>` (N = page in text.md). Fiber-only passive parts in scope; fiber amplifiers /
  lasers not. On-chip mirror couplers between layers = `waveguide_platform.transition`.
- New parameters and allowances: see D81 in DevLog-002 (wdm.other, statistic `std`, avalanche_gain, gbp_ghz,
  breakdown_voltage_v, saturation_photocurrent_ma, relaxation_oscillation_ghz, fm_efficiency_ghz_per_ma,
  forward_voltage_v, pump_to_comb_efficiency_pct, beam_divergence_deg, phase_shift_pi, retention_time_s,
  mech_resonance_khz).

## Contract v5 additions: layout geometry (DevLog-005 D102-D107, 2026-10-20)

- Layout templates: `data/schema/component_layouts.yaml` (which subtypes each template serves, the dimensions its top
  view and cross-section need, the primary metric). Use the role-specific geometry parameters (`mmi_width_um` vs
  `width_nm`, `bus_width_nm` vs ring `width_nm`, `heater_*`, `absorber_*`, `lower_tip_width_nm` vs `tip_width_nm`,
  `layer2_thickness_nm`, `box_thickness_um`, `cladding_thickness_um`, ...): a drawing must never guess which width is
  which.
- Geometry pass for showcase components: every template dimension from text, tables and figure annotations. A figure
  dimension only when the figure labels it (`extracted_from_figure`, reading uncertainty in notes); never measured off
  a micrograph or a scale bar. Design dimensions `design_target`, SEM / AFM-measured `measured`. For showcase
  components the cross-section may restate an EO row's geometry when verified at the paper locator (cross-note).
- Showcase rows (`data/components/component_showcase.csv`): per template up to 2 `typical` (foundry / PDK / MPW
  component with measured performance, or the median performer when the subtype has >= 5 rows) and up to 2 `hero`
  (best measured primary metric with enough geometry for a to-scale top view), across >= 2 platforms where possible;
  record the criterion, rank and rationale.

## Contract v6 additions: `lit` corpus batches (DevLog-007 D150-D523, 2026-10-30, extended through 2026-11-06)

- Inputs: `references/<paper_id>/text.md` (`<!-- page N -->`), `figures/page_NN.png`, `source.json`; source rows
  `lit:<paper_id>`; ids `cmp_lit_<paper_id>_<label>`; `host_device_ids` empty. `garbled_text_layer` in source.json:
  values only from clean passages or page renders. A cached file that is another paper or only a correction / erratum:
  stop on it and report (D397 / D409). Do not mention how a PDF was obtained in any output.
- Most-hit rulings (read the DevLog-007 tables for the rest): D159 ambiguous sample identity -> value not entered,
  bound in component notes; D259 / D259a / D408 values (and figures) the paper reproduces from the authors' own
  earlier work are removed, a journal extension of their conference paper keeps its values; D393 "around 1550 nm" is a
  stated wavelength; D396 one physical device used in several classes = one row per class with a cross-note; D400
  rings inside laser cavities and test / radius-series rings are `resonator.ring`, `wdm.mrr` only for channel filters
  in a WDM path; D401 per-port "3 +/- x dB" is a split deviation, not imbalance / IL; D402 purchased-wafer and foundry
  thicknesses `design_target`; D403 `q_intrinsic` (and finesse / Q_c from it) `author_estimate` unless the coupling
  regime is determined from the data; D404 pure rotator = `polarization.psr`; D158 / D407 single switch element =
  `switch_fabric.other`; D411 scope = integrated / chip-scale parts and fiber-coupled passive parts (bulk crystal parts
  out; D424: free-space switch fabrics with fiber I/O built on lithographic MEMS / LCoS chips stay in as
  `switch_fabric`, platform `other`); D422 / D423 a platform the paper does not state is left empty, never defaulted;
  D259 / D408 also cover a figure or value the paper assigns to another (even forthcoming) paper of the authors; D398 MPW access providers named for fabrication support are fab orgs; D395 / D399 fab = the org of the
  authors the fabrication sentence names.
- D435: a value from a fit extended beyond the range of its own data (bandwidth fitted past the instrument limit,
  retention extrapolated to 10 years) is `author_estimate`; a fit inside the data range stays `measured` (D80a).
- Figure-labelled dimensions only (`extracted_from_figure`), never scale-bar measurements; figure-read performance
  values `extracted_from_figure` with the reading uncertainty in notes. D454: a simulated curve read off a plot stays
  `simulated` (D80a), with the figure and reading uncertainty in notes.
- Report: write `<batch>/BATCH_REPORT.md` yourself (D392): per paper components / metric rows, values not entered and
  why, missing fab / facility orgs (check `organizations.csv` / `org_aliases.csv` first; name as printed + locator),
  judgment calls, registry gaps with the skipped value + locator and a proposed definition. Final message 5-10 lines.

## Contract v7 additions: foundry, process, vendor and affiliation data (2026-11-08, DevLog-007 D531)

The fab / facility orgs and `process_name` of component rows feed the foundry PDK benchmark (`/benchmark`,
DevLog-014 / DevLog-015) and the org hub; a wrong or guessed fab moves a value into the wrong foundry column.

- Fab = what the paper states for this component (rule 12, D80b, D84). Name the org with the process: "on imec's 300-mm
  platform", "taped out with" a foundry flow, a named foundry process (D455, D453, D470); a passive sentence that names
  the org ("fabricated on imec's 300-mm platform") counts. Passive "was fabricated" with no org named (the authors'
  own org is not inferred, D80b) or a cited PDK with no fab statement leaves fab empty (D433; lit_42 audit
  morichetti2021).
- A renamed org's former name maps by alias (TowerJazz / Tower-Jazz -> `org_tower_semiconductor`, D912, D934);
  acquired companies and facilities stay as printed (org_oclaro D515, org_elenion D453, SNSF / SNF D80d, NCTU D458).
  A missing alias goes in the report, never a new id.
- MPW access providers and brokers named for fabrication (CMC, TSRI, Europractice, OpSIS, MOSIS) are fab orgs next to
  the foundry (D83d, D398, D420, D439, D458, D470). The benchmark drops brokers as columns (D900, view only).
- Foundry chip post-processed by the authors (first-person "we etched / released / bonded"): both the foundry and the
  authors' org are fab (D440, D419 precedent); note what was post-processed (the coordinator may list such a row in
  `exclude_values` of `config/benchmark.yaml`, D933).
- Fab is per component: an org named for one part's process goes on that part's rows only (D515, D463), assembled
  rows only where stated (D399); a photonic wire bond or assembly step with no named maker leaves fab empty (D450).
- Staff thanks for help with device fabrication at an org: borderline fab kept with a note (D84b, D463, D469); staff
  thanks never set a facility (D84b, D72). An acknowledgment naming where samples were processed is a stated place:
  fab (D448); a named shared facility there is also `facility_org_ids` (D448, D470).
- `process_name` = the PDK / process as printed ("imec MPW, 193 nm DUV PDK", "IBM 12SOI", "45RFSOI", "PH18DA",
  "COUPE"); never a guessed or generic word ("passive", "standard CMOS" with no node or flow). Printed wording that
  names a node or flow without a foundry is kept ("commercial 180 nm CMOS process", D536). Named process with no named foundry: keep
  `process_name`, fab empty, and say so in notes (lit_24 audit, gentry2015); a PDK only cited:
  `process_name` "(<foundry> PDK cited, ref. N)" style note, fab empty. Shown in the benchmark tooltip.
- Platform the paper does not state stays empty (D422 / D423); the benchmark places such rows with
  `family_override` in `config/benchmark.yaml` (D914, D930, D933). Distillers never default a platform for it.
- Never fill fab from author affiliation alone (D80b; a first-person fabrication statement is rule 12). The
  affiliation-foundry rule (NVIDIA / Broadcom / Lightmatter / Ayar Labs ->
  TSMC, PsiQuantum -> GF, D925 / D929) lives only in `config/benchmark.yaml` and applies only to rows with no fab and
  no facility. `private_values` and `customer_spec` overlay values (D910, D927) are config-only, never data rows.
- Vendors: a purchased device under test -> vendor as fab (rule 12); wafer / film / material suppliers (commercial
  SOI, LNOI, fibers, epoxies) -> component notes, name as printed (D428, D431, D439); their layer thicknesses
  `design_target` (D161, D402). Setup instruments are not rows (rule 13). Vendor / product usage facts are not distiller
  output: they come from the supply scan and its review (DevLog-003 D205, D207, D328; `REVIEW_CONTRACT.md`).
- Affiliations are not distiller output: the header batches (`data/_staging/people/lit_headers/CONTRACT.md` +
  `ofc_headers/CONTRACT.md`, DevLog-011) record authors and printed orgs. Distillers report missing fab / facility orgs
  in `BATCH_REPORT.md` only (name as printed + locator + fab or facility role), never edit `org_requests.csv`.

## Audit workflow (fresh context, per batch; D50, D391)

- Read-only on the real batch. Confirm each cached text is its source row's paper (page-1 title). Check every metric
  row at its locator (figure renders for figure values): class / subtype, platform, scope / method / excludes, basis
  (rule 4, D80-D82, D157 / D256 unit conversions, D403), conditions, fab / facility orgs, D159 / D259 / D408, D411;
  look for misses (stated performance, D153 geometry). Verify the distiller's report; do not trust it.
- Output: `DevLog/audits/<date>-<batch>-audit.md` (front matter title / date / mode / patch; per-paper findings with
  locators; counts ok / imprecise / wrong per metric and component; misses; numbered coordinator questions with a
  recommendation; registry gaps confirmed; missing orgs) and `<batch>/patch.yaml` (`components` / `metrics` changes,
  `delete_components`, `delete_metrics`, `add_metrics`; every op with `why` + locator).
- Validate on a scratchpad copy only: `patch_component_staging.py <copy> <batch>/patch.yaml`, re-run (0 changes),
  `merge_component_staging.py <copy> --dry-run` (0 errors). Privacy grep of the outputs before finishing.
- Grep every note in the batch for internal references (rule numbers, "Contract v", decision ids, batch / audit ids,
  component ids) and rewrite any hit in plain words (hard rule 15).

## Coordinator workflow (D390, D391, D415, D421, D457, D512, D530, D531)

Decision ids are one sequence across DevLogs: take the next free id in the lit-ingest range (D5xx; D500-D510 belong
to DevLog-013; `grep -ho '^| D5[0-9]*' DevLog/*.md | sort -V | tail -1`).

1. New cached PDFs: `lit_extract.py --pending` (or `--paper-ids`), page-1 title / correction check,
   `lit_register_sources.py`, `validate_db.py`. Start only after every caching route of the run has finished (owner
   2026-11-16); no ingestion waves overlapping a fetch. Snapshot the paper list.
2. Batches `lit_NN` of <= 8-10 papers grouped by `primary_class` family (amplifier / frequency_converter /
   nonreciprocal; laser / chip_chip_coupler / micro_optics / free_space_emitter; phase_shifter / photodetector /
   waveguide_platform; resonator / splitter / mode_converter / reflector; crossing / fiber_chip_coupler /
   fiber_interface / polarization; wdm / switch_fabric), balanced by pages; table + decision in DevLog-007 before
   dispatch.
3. One distill subagent per batch, then one fresh-context audit per batch, coordinator rulings recorded as decisions,
   then per batch: backup zip of `data/components/` (once), `patch_component_staging.py` (re-run 0 changes),
   `merge_component_staging.py --dry-run`, merge; merges serialized. At most 10 subagents at once (all streams
   together).
4. Header batches (affiliations, DevLog-011), in parallel with step 3: `ofc_headers.py queue --corpus lit --size N`
   (incremental: every `lit` paper in no `lit_hNN/papers.csv`; N about 20-35); one extractor per batch under
   `data/_staging/people/lit_headers/CONTRACT.md` + `ofc_headers/CONTRACT.md` (tools: `ofc_headers.py show <batch>
   --corpus lit --codes <id> [--pdf]`), `ofc_headers.py check lit_hNN --corpus lit` to 0 errors, one fresh audit per
   batch (`DevLog/audits/<date>-lit-header-batch-hNN-audit.md`), fixes as decisions. After the last batch:
   `ofc_headers.py aggregate --corpus lit` (writes `lit_headers/org_requests.csv`), `check all --corpus lit
   --dry-run`, backup zip of `data/people/`, `build_people.py --dry-run`, `build_people.py` (a second run is
   byte-identical), `derive_transitions.py`.
5. Vendor / product scan (DevLog-003): `scan_vendor_models.py --only <the round's lit ids> --batch <name>
   --batch-new-only` writes `data/_staging/supply/products/<name>/candidates.csv` + `sources.csv`; one reviewer per
   batch writes only `review.csv` under `data/_staging/supply/products/REVIEW_CONTRACT.md` + `COORD_RULINGS.md`;
   `build_supply_staging.py <name> --check-review`, then a zip backup and `build_supply_staging.py <name> --merge`,
   merges sequential (D299, D345). Most `lit` sources up to 2026-11-08 were never scanned (backlog; coordinator policy: ask
   the owner before a full-corpus split run, which is the D328 mode).
6. Org round: missing fab / facility orgs from batch reports and audits, plus header `org_requests.csv` strings ->
   `data/_staging/org_curation/batch_N/decisions.csv` (columns in `data/_staging/org_curation/INSTRUCTIONS.md`, optional
   columns incl. `origin` in the `merge_org_curation.py` docstring; origin `lit`,
   evidence `lit:<id> p.N`; names as printed unless an exact ROR record exists), `merge_org_curation.py --dry-run`,
   then the real run; then a component fix batch (`fix_<name>_orgs`, `patch.yaml`, `merge_component_staging.py
   --replace`) for rows waiting on the new org ids (D912, D934). Run it when the owner asks or the queue is large.
7. After the last merge: `build_views.py`; `build_benchmark.py` then, in `app/`, `node
   scripts/build-benchmark-html.mjs` (after the people rebuild: the affiliation-foundry rule reads
   `data/people/affiliation_observations.csv`); app `pnpm build` + `pnpm test` (the git-ignored `app/build` is checked
   by `test_no_review_ids_in_committed_views`), `validate_db.py`, ruff, mypy, pytest, privacy scan (e-mail, street,
   postal / P.O. box, local paths) of every changed file.

## Workflow (per paper)

1. Find the source row (`lit:<paper_id>`, `eo:<paper_id>`, ...) in `sources.csv`; check
   `data/components/components.csv` for existing rows.
2. Read the whole `text.md` (methods, results, appendices, captions, acknowledgments, author contributions). List
   every non-EO component with a quantitative result.
3. For each component: `class.subtype`, `platform`, `core_material`, `cladding` (only if stated), `test_structure`,
   `host_device_ids`, `fab_org_ids`, `facility_org_ids`, `process_name` (Contract v7).
4. Metric rows: parameter (exact registry name), value, unit (exact registry unit), conditions (wavelength_nm or band,
   wavelength_inferred, polarization, temperature_k, bias_v, ref_plane, condition text incl. test fiber), scope /
   includes / excludes, statistic + n_samples, method, basis, locator, notes. `bias_v` is the junction voltage with
   reverse bias negative (a source that prints a reverse-bias magnitude is entered negative, its wording quoted in notes).
5. Ids: `component_id = cmp_<paper_id>_<short_label_slug>` for EO and packaging sources and
   `cmp_<corpus>_<native id slug>_<label>` for other corpora (e.g. `cmp_ofc2026_w1b3_tosa`), lowercase ascii, `_`;
   `metric_id = <component_id>-m1, -m2, ...`. A value you compute (radius from a diameter, dB from %) is `derived`; a simulated result converted to another unit (simulated % to dB) stays `simulated`, formula in notes (D1186). `verified_on` = today (ISO).
6. Validate: `uv run python scripts/merge_component_staging.py data/_staging/components/<batch> --dry-run` until it
   reports 0 errors. Report per paper what you did not enter and why.

Helper scripts: keep them in a private subfolder of the scratchpad named after your batch; other agents share the
scratchpad. Some text.md files contain stray bytes: use `grep -a`. Run Python as `uv run --offline`; `uv run --with`,
`uv add` and `pip` reach the package index, which breaks the no-network rule (2026-11-04, lit_81).

## Common pitfalls

Halved loopback values scoped `per_coupler`; fiber-to-fiber totals entered as per-coupler; GC efficiency in % entered
as dB; FWHM of a field (not power) profile taken as 3-dB width; loaded vs intrinsic Q (unqualified Q -> q_loaded with a
note); dB/m or dB/mm (convert to dB/cm, basis derived); values from comparison tables of other works; simulated loss in
the abstract and the measured value later; PD responsivity internal vs fiber-referred (`ref_plane`); thermo-optic
power per 2 pi vs per pi; pre- vs post-processing values not distinguished (say "not stated"); a test-pair spacing
entered as a pitch.
