# DevLog-024: reverse-engineered PIC layouts with the gdsjam layout + LVS viewer

| | |
|---|---|
| Date | 2026-12-09 |
| Status | Proposal accepted (owner answers 2026-12-09); execution started |
| Scope | (1) embed the gdsjam layout + LVS viewer in the atlas as a new Chips tab; (2) a repo-local skill for the micrograph -> schematic -> hierarchical layout -> LVS -> viewer workflow, backed by the source paper; (3) re-review the DevLog-023 candidates and pilot the skill on one most-complete and one least-complete chip |
| Related | DevLog-023 (candidate survey, D1250-D1253), DevLog-005 / DevLog-013 (component geometry viewer, D507 figure rule), PlayGround `20261205_infinera_pic_layout` (method and harness), gdsjam repo (`PlayGround/20251117_GDSJam/gdsjam`, DevLog-008-00 contracts C1-C5) |
| Decisions | D1270-D1309 reserved for this DevLog (block extended 2026-12-10) |
| Authors | Claude (coordinator), at Wentao Jiang's request |

## Request (2026-12-09, Wentao)

1. Read gdsjam and propose including a layout and LVS viewer in the atlas, for reverse-engineered PIC layouts.
2. Turn the image -> schematic + layout + LVS workflow into a skill in this repo, augmented with the information in the
   paper each picture comes from (Infinera was the owner's own analysis; curated examples are described in their papers,
   which should be used to back out the schematics).
3. Review the existing PIC candidates again; run the workflow on one of the most complete and one of the least complete
   candidates to test it.
4. Claude is the orchestrator: delegate to subagents, track proposal and progress here.

## Findings from initial research (2026-12-09)

- gdsjam: Svelte 5 + Vite 7 SPA with its own WebGL2 renderer, GPL-3.0-only, deployed to gdsjam.com on `web-v*` tags.
  Not a library (private package, app-wide stores). Iframe-able from any origin today: embed mode switches on inside an
  iframe, hides chrome; `?url= &lvs= &lyp= &sidepanel=1`, `?example=<id>`. postMessage API covers loadFile/getState only.
  Gaps: LVS deep-link state (`lvssel`, `lvsmode`, `lvssvb`) ignored in embed mode (LvsDock passes no initialState when
  URL sync is off); Monaco (3.8 MB) modulepreloaded on every load.
- gdsjam LVS = correspondence/cross-probe viewer, not extraction LVS. Sidecar `gdsjam.lvs/1` JSON (design, hierarchy,
  components with instance paths C1, connections, schematic SVG fragments, nets), matched to the GDS by top cell.
  Schematic pane renders the manifest's SVG fragments.
- Infinera project: 4-level gdsfactory 9.23 hierarchy (576 cells), tagged config yamls ([measured] / [assumed] /
  [estimate]), harness (tiles, crop, geom, render, checks with negative self-tests), LVS export with mapping cascade
  exact -> alias -> geometry -> none, `.lyp` export, HF dataset `jwt625/gdsii` hosting, gdsjam examples entry.
  ~45 subagent runs over 2 days. Generic: harness, gds_tree, LVS export cascade, lyp export. Specific: cells,
  subsystems, routing, catalog, and the hand-traced blog registry used as the topology source.
- Atlas app: SvelteKit static, pnpm, GH Pages at `/photonics-atlas`, no CSP, no iframe yet, no paper detail route; 100 ms
  first-paint target (DevLog-012); existing Layouts tab is the per-component geometry viewer (D505-D510).
- Candidate papers already have distilled component rows in the atlas, usable as a dimension source (corrected counts
  in the re-review below: eo:liu2023 7 rows / 109 metrics, catalalahoz2026 11 / 28; doerr2015 and murakowski2024 0).

## Owner answers (2026-12-09)

1. Embed: iframe gdsjam.com, plus a gdsjam PR (embed LVS deep links, no Monaco preload in embed, postMessage
   select/openExample); new layouts also go into the gdsjam examples gallery.
2. Location: atlas repo (shared harness + one folder per chip) with GDS/LVS/LYP published to HF `jwt625/gdsii`.
3. Micrographs: "publish but ugraph off by default, and show the gds2 layout instead, like the one currently deployed
   as example on gdsjam prod."
4. Fidelity: "block level paper backed but still best effort to patch pixel fidelity as possible. Most of these new PIC
   pictures are lower res and thus should take fewer agent waves."

## Proposal

### A. Chips tab in the atlas (viewer)

- Route `/chips` (nav label "Chips"; the existing "Layouts" tab stays the component geometry viewer). Deep link
  `/chips?id=<slug>`.
- Left: dense list of reconstructed chips (chip, citation, year, platform, die size, cell / component counts, license).
  Right: the chip view. Default view = the GDS layout: a prerendered layout preview PNG paints at once, and the gdsjam
  iframe (`https://gdsjam.com/?url=..&lvs=..&lyp=..&sidepanel=1`) mounts on selection and replaces it when it reports
  `gdsjam:fileLoaded`. Micrograph toggle, off by default; when on, shows the source picture (zoom/pan) with figure
  citation. Hover details: provenance, assumptions count, scale, paper locator.
- Links: paper (DOI), atlas components distilled from the same paper (`/components`), open in gdsjam.com (new tab).
- Data: `pic_layouts/chips/<slug>/chip.yaml` (metadata, citation, URLs) -> `scripts/build_pic_layouts.py` ->
  `app/static/data/pic_layouts.json`; previews and micrographs in `app/static/pic_layouts/<slug>/` (web-sized).
- First entry: Infinera 1.6 Tb/s PIC (existing HF files), then the pilots.

### B. gdsjam PR (collaborative repo: branch + PR, owner merges and tags the release)

1. Embed mode honours `lvsmode/lvssel/lvssvb` from the iframe URL (initialState decoded, no URL writes).
2. Monaco not modulepreloaded; loaded only when the code editor opens (embed never pays for it).
3. postMessage: `gdsjam:openExample {id}`, `gdsjam:select {sel, mode}`, events for LVS selection; origin noted.
4. Later PR: examples gallery entries for the pilot chips.

### C. Skill `pic-layout-reconstruct` (`.claude/skills/pic-layout-reconstruct/`)

- Shared harness `pic_layouts/harness/` generalized from Infinera: tiles/crop (large images), geom (one px<->um knob),
  render (micrograph | layout | overlay, region figures), checks (optical continuity, overlaps, metal nets, bends, ports,
  negative self-tests), gds_tree (C1 paths), LVS manifest export (cascade, parametrized), schematic export (new: Python
  generator from a netlist yaml to `gdsjam.lvs/1` SVG fragments, so no blog registry is needed), lyp export, HF upload
  checklist (size + sha256 verify).
- Per chip `pic_layouts/chips/<slug>/`: `chip.yaml`, `config/*.yaml` (tagged), `netlist.yaml` (schematic), `cells/`,
  `build.py`, `outputs/` (gitignored; published to HF).
- Paper-backed workflow (new vs Infinera): paper intake (text.md, figures, supplement, atlas component/metric rows) ->
  parameter sheet with locators -> schematic/netlist from the paper's block diagram and text -> scale from scale bar,
  stated die size or stated device lengths -> component identification on the picture -> cells from paper dimensions,
  gdsfactory defaults where unstated -> placement from the picture -> best-effort pixel patch -> checks -> LVS export ->
  previews -> publish. Tags: `[paper: p.N Fig/Table]`, `[atlas: component_id]`, `[measured: fig px]`, `[estimate: range]`,
  `[assumed]`.
- Python: optional-dependency group `layout` (gdsfactory 9.23.0, kfactory, klayout, gdstk, scikit-image, shapely,
  scipy, pillow), via uv.

### D. Candidate re-review and pilots

- Re-score the DevLog-023 top 10 + owner adds (murakowski2024, gehl2017) for information completeness (schematic,
  dimension tables, scale bar, die size, stated counts, supplement, atlas rows, picture resolution, license).
- Pilot 1 = most complete, pilot 2 = least complete; each run strictly through the skill, gaps fed back into the skill.

## Candidate re-review (2026-12-09)

12 candidates, 8 axes scored 0-3 from text.md and the pictures (topology, counts, dimensions, scale, platform, picture
legibility, atlas rows, electrical); full records with locators in `cache/pic_layout_survey/completeness_20261209.jsonl`
(local).

| # | paper | total /24 | um/px | license (as printed) |
|---|---|---|---|---|
| 1 | eo/liu2023 | 23 | ~0.96 (200 um bar) | CC-BY-4.0 |
| 2 | hu2025a | 22 | ~7 | arXiv nonexclusive; publisher CC-BY-NC-ND |
| 3 | rombouts2024 | 19 | ~3.2 | CC-BY 4.0 |
| 4 | rizzo2023 | 19 | 1.65 Rx / 2.7 Tx | CC-BY 4.0 |
| 5 | gehl2017 | 19 | ~20 | OSA, restricted |
| 6 | chen2012a | 18 | ~3.1 | OSA, restricted |
| 7 | fandino2016 | 17 | ~7.7 | not stated |
| 8 | ikeda2020 | 15 | not stated | OSA OA |
| 9 | catalalahoz2026 | 15 | ~3.6 | arXiv nonexclusive; publisher CC-BY-NC-ND |
| 10 | rombouts2025 | 14 | ~4 | IEEE all rights reserved (see D1276) |
| 11 | doerr2015 | 10 | ~1.7 | CC-BY |
| 12 | murakowski2024 | 10 | not stated | CC-BY 4.0 |

- Pilot 1, eo/liu2023 (4-ch TFLN WDM transmitter): Fig. 1a-c topology, all mode-mux / MWG filter / FP modulator
  dimensions in text p4-5, platform p4-5 + Methods p9, 200 um bar on Fig. 3a p6 (`img_p06_12.png`, 3346 x 1379).
  Unstated: grating coupler geometry, bend radius, pad size. Estimate 8-12 agent runs.
- Pilot 2, murakowski2024 (1 GHz SOI AWG): p3 states 127 arms with 2 mm PIN segments, 51 PDs, ~7 m total waveguide,
  footprint < 2 cm2; FSR 81 GHz (Fig. 9); Fig. 8 p5 is the passive die before Ge and metal, ~130 spiral discs in 11
  rows, no scale, star couplers not visible. Related design values from its ref. gehl2017 (same group) as tagged
  related-paper values. Estimate 6-10 agent runs.

## Decisions

| ID | Decision | Source |
|---|---|---|
| D1270 | Embed gdsjam.com by iframe (no vendored GPL code); new atlas route `/chips`, separate from the component Layouts tab | owner Q1 + coordinator |
| D1271 | gdsjam changes go through a branch + PR in the gdsjam repo; owner merges and tags `web-v*`; atlas works against current prod meanwhile | owner Q1, coding.md git rule |
| D1272 | Reconstruction code in the atlas (`pic_layouts/harness/`, `pic_layouts/chips/<slug>/`); GDS/LVS/LYP on HF `jwt625/gdsii` as `<slug>_layout_<YYYYMMDD>.*`; outputs dir gitignored. `pic_layouts/` kept outside strict-mypy `files` (gdsfactory typing), ruff applies | owner Q2 + coordinator |
| D1273 | Micrographs published (overrides D507 for this tab only), hidden by default; default view is the GDS layout. Read as an atlas-side toggle, since gdsjam has no image underlay | owner Q3 (interpretation by coordinator) |
| D1275 | Pilots: eo/liu2023 (most complete, publishable picture, small circuit) and murakowski2024 (least complete; owner-requested). Runners-up for later: rombouts2024 (best CC-BY InP), rizzo2023 Rx | coordinator, from re-review |
| D1276 | Corrections to DevLog-023: rombouts2025 cached PDF prints IEEE all rights reserved (source.json cc-by from OpenAlex green copy; do not treat its picture as CC-BY until the green copy is checked); murakowski2024 does state counts (127 arms, 51 PDs, p3); hu2025a and catalalahoz2026 publisher licenses are CC-BY-NC-ND (already in source.json) | re-review |
| D1277 | Chips tab as built: `pic_layouts/SCHEMA.md`, `pic_layouts/chips/<slug>/chip.yaml` -> `scripts/build_pic_layouts.py` -> `app/static/data/pic_layouts.json` (imported as its own chunk); served key `rights` instead of `license` (privacy gate forbids `license` keys); layout preview rendered by KLayout (`pic_layouts/render_preview.py`) from the published GDS + .lyp instead of gdsjam's preview PNG (that one has FPS readouts baked in and predates the .lyp colours); micrograph web copy 3910 x 4096 q80 2.3 MB, loaded only when toggled; iframe revealed 900 ms after `gdsjam:fileLoaded` (10 s fallback) until gdsjam ships a render event; components linked as `/components#<id>`. Infinera micrograph credit "evilmonkeyz, siliconpr0n.org"; no license text found, field left empty | stream 2 |
| D1278 | gdsjam PR scope extended (embed only): open the LVS tab by default when a manifest is active, post `gdsjam:rendered` after first draw, hide the FPS/Mem readout | coordinator, from the stream 2 screenshots |
| D1279 | gdsjam#83 contents: embed reads lvsmode/lvssel/lvssvb once (no URL writes); Monaco chunk no longer preloaded (index.html preload 3.77 MB -> none; loads on editor open); postMessage in `loadFile {url, lvsUrl?, lypUrl?}`, `openExample {id}`, `lvsSelect {sel, mode}`; out `rendered`, `lvsSelection {sel, mode}`; LVS tab default in embed when a manifest is active; FPS/Mem hidden in embed. No origin allowlist (unchanged). Atlas switches to `gdsjam:rendered` (keeping the 900 ms fallback for older prod) once the release is live | stream 1 |
| D1280 | Harness `pic_layouts/harness/` (chipcfg, geom, tiles, render, checks, gds_tree, lvs_export, lyp, schematic, publish) + skill `pic-layout-reconstruct` accepted for piloting. Verified on Infinera: gds_tree 60/60 golden paths; LVS export 97 exact / 339 alias / 50 geometry / 3 none and manifest + golden_paths byte-identical with generated_at pinned; .lyp byte-identical; checks PASS identical; selftest 43 PASS; HF resolve URLs match sha256; gdsjam's own validateManifest + sanitize on toy and Infinera 0/0/0; 15 pytest. New: `netlist.yaml` (`pic-netlist/1`) replaces the hand-traced blog registry; `publish.py` stages and verifies, never uploads | stream 3 |
| D1281 | `layout` extra accepted with pydantic downgraded 2.14.1 -> 2.12.5 (kfactory 2.1.0 needs <2.13); sync with `--inexact` to keep the fetch extra's packages. `pic_layouts` stays a repo-root namespace package (not in the hatch wheel), outside strict-mypy files. `.gitignore`: chip `outputs/`, `references/`, `.scratch/` | coordinator (stream 3 questions 1-3) |
| D1282 | Skill edits by coordinator before the pilots: Infinera named as a separate-project reference (only its chip.yaml here); micrographs published hidden by default per D1273 (draft said license-gated). HF upload after audit and coordinator acceptance (destination approved by owner Q2) | coordinator |
| D1283 | Skill + harness audit (fresh context, 2026-12-10): no regression vs Infinera (byte-identical outputs, checks.py logic unchanged, sanitize allowlists match sanitize.ts); gaps in what is checked. Fix wave after the pilots finish (harness must not change under running pilots): M1 repeated-block ids (fail on exact match with >1 path, reject case-only and dotted ids, document joined ids); M2 build entry point (`python -m pic_layouts.chips.<slug>.build`, relative imports); M3 netlist structural validation (cycles, port reuse, electrical-on-optical, tag locator/reason); M4 schema: stated counts as checked constraints, explicit withheld marker, nets, repeat construct; M5 netlist-vs-layout electrical connectivity check; M6 real tests (gdsfactory-built GDS, publish stage, gdsjam validator); M7 silent fallbacks raise (die_px, containers, picture size vs image_px); L1-L6 minor. Pilots got M1-M5 workarounds by message. mypy: ~+1 net error from pillow types in untouched montage/showcase scripts, none in new files; pydantic 2.12.5 applies to every env incl. CI (tests pass) | audit + coordinator |
| D1284 | Pilot 1 structure audit (2026-12-10): deterministic (2 builds + existing GDS sha256-identical, XOR 0), checks / LVS / lyp / gdsjam validator reproduce; 20+ extra negative variants caught. Findings -> chip fix pass: H1 all 63 netlist `bbox_px` copied from the built layout, so "measured" claim and IoU notes are circular (store independently measured L boxes or relabel); M1 hard-coded port widths in blocks; L3 FP ports e1/e2 not in GDS; L4-L7 hard-coded values, dead key, uncommitted netlist generator, negtests paths; L9 tag count. Findings -> harness wave: M1 width check in port mating; M2 strict LVS mode (none, low-IoU exact on L, block membership, same-cell swaps are errors); M3 expected net names checked; M4 `--check` must not write; L1 per-cell port groups for 3+ port cells; L2 floating metal pieces. Do not deploy the Chips tab with a chip before its HF files exist (links 404) | audit + coordinator |
| D1285 | Pilot 1 fidelity audit (2026-12-10): all paper values and locators verified except Methods p.9 -> p.8 (M3, user-facing in manifest provenance). H1 confirmed by coordinator on the 4x crop and darkness profiles: the 8 mode muxes and 4 MWGs sit 31-38 px (30-36 um) left of the picture's L23 end (placement assumed a 10 um taper after the bend tangent); fix = mux end at the measured darkness drop, MWG directly after per Fig. 1(c). M1 FP start at the mux end per Fig. 1(b), "2 um link" means width; M2 "B bends away after L23" is not in the paper (B ends with L23, already drawn so). Low: gold marks outline only (quadrant cross visible), FP schematic symbol not a ring glyph, "unused ports" wording, tooth count tag, mislabelled params row, slab tag. Fix pass after the harness wave | audit + coordinator |
| D1286 | Reconstruction license wording, all chips: "derived reconstruction, educational use" (owner's Infinera precedent) plus the source figure's license as printed, e.g. "source figure CC BY 4.0" | coordinator |
| D1287 | Owner request 2026-12-10: "add the logos for the pilot 2 gds as well". The four logos on the murakowski2024 die (NASA, Phase Sensitive Innovations, Sandia, JPL) are drawn in the pilot 2 fix pass (not during its running audits, which rebuild from the chip code): own layer (LOGO, toggleable), each logo rebuilt shape by shape in the original's style (circles, text, swoosh, wave, emblem), placed and sized from the picture, tagged [measured]; no pixel or edge-map tracing | owner |
| D1288 | Owner 2026-12-10: "there is also an array of modulator waveguides below the logos that seems missing, plus the input and output star couplers of the AWG, tell the subagent to enhance the image and iterate." Pilot 2 structure audit stopped (layout about to change; outputs verified sha256-identical to the pre-audit list); fidelity audit told to enhance and locate both features; pilot 2 builder resumed for the fix pass (enhancement recipe as a committed script; modulator array, measured star couplers, logos; iterate into `.scratch/v2/` until the fidelity audit finishes reading outputs/). Structure audit reruns after the fix pass | owner + coordinator |
| D1289 | Owner 2026-12-10: "the pitch (separation) between the horizontal waveguides are also too small, e.g. for the first few rows the waveguides fill better and differently in actual image vs in the layout". Forwarded to the pilot 2 builder (measure the bands per row on the enhanced picture; routing pitch per row from measurement, not the single 0.945 px-per-waveguide tie) and the fidelity audit (fold into the scale / pitch / L0 / ng analysis). block extended to D1309 | owner |
| D1290 | Owner 2026-12-10: "there is no additional vertical connection from the horizontal waveguides to the spirals, they are directly aligned to the corresponding spiral min max height location as the IO ports." Pilot 2: remove the vertical stubs; spiral I/O ports at the disc top and bottom points, tangent into the horizontal bands, which run at the disc tops and bottoms of each row. Forwarded to builder and fidelity audit | owner |
| D1291 | Pilot 2 fidelity audit (2026-12-10), H1-H3 confirmed by coordinator on the enhanced crops: H1 the strip below the logos is on the die: output slab (dark gap y 1650-1745), output fan (inverted V, apex (1612, 1748)), output bus (y 1800-1830), and a dot row at y ~1870 with comb pitch 27.61 px = 51 slots, matching the paper's 51 PDs (p.3) rather than 127 phase segments; die bottom moves to ~1955+. H2 star couplers misplaced (taper overshoots the neck by 60-70 px; IoU 0.05). H3 bus bands 3-5x wider than drawn: ~0.95 px per waveguide, same as the side bundles (independent support for the scale line). H4 owner's tangent-port reading confirmed; solved inner radius has a sawtooth the picture does not show (flat 23-28 px): linear dL kept (paper over measured), disclosed as [estimate] with an open item. M1 ~7 m vs FSR are two paper values in tension at any physical ng (minimum reachable ~8.7 m; 8001 dL = 7.07 m suggests ~7 m counts increments only [speculation]); ng kept 4.2 [assumed], range widened to 3.7-4.4 with the companion's values recorded. M2 thin arc behind the logos, identity unknown (looks like a fibre or hair), listed as visible-not-drawn. Forwarded to the builder in full | audit + coordinator |
| D1292 | Owner 2026-12-10: "when done, release both of the two pilots onto gdsjam as well, and then create pr and merge the photonics atlas updates." Sequence: pilot 2 fix pass; pilot 1 fix pass (started now, chip-local); harness fix wave (D1283, D1284, D1285 harness items, pilot feedback); rerun both chips under the stricter harness + final structure re-audit; HF upload + verify; gdsjam examples PR, merge, `web-v*` release tag (also ships gdsjam#83); atlas feature branch, PR, merge, deploy check | owner + coordinator |
| D1293 | Pilot 1 fix pass accepted (2026-12-10): L23 ends measured at 408.5/1205.5/2007.5/2811.5 px (bus) and within 1 px on the modulator rows; muxes start 200 um before; MWGs placed 23.4 um and FP cavities 7.5 um after the L23 end from envelope fits of the line darkness (MWG 16-31 px, FP 6-9.5 px; zero outside the 5 % residual band), overriding the coordinator's "directly after" because Fig. 1(b,c) draw them adjacent without a dimension and [measured] outranks a schematic drawing; weak signal (~11 counts), tagged as such, one knob `grating_gap_px`. Netlist boxes now measured on the picture by the committed `netlist_gen.py` (IoU vs build 0.68-1.00); widths through params(); Methods p.8; marks as outlines; FP symbol box; chip-local `preview.py` at the layout aspect until the shared preview gets a fit option. 67 instances all exact, 58 connections, 8 nets, checks 0, negative tests 6/6 | coordinator |
| D1294 | Pilot 2 fix pass accepted (2026-12-10; coordinator viewed logos, top bands and preview): enhancement recipe committed (`measure.py enhance`); die bottom 1955 px; 51 output waveguides to the 51 photodiode sites (comb x = 168.3 + 27.67 i, y 1871), output bus and fan, output star coupler slab as measured (y 1650-1748, 103 px), input slab assumed equal; four logos on LOGO 70/0 + 70/1 shape by shape; per-row band pitch from measurement; spiral ports tangent at disc top/bottom, no stubs; row 11 re-placed onto its band (was a placeholder y); total 9.376 m ("two paper values in tension"); 441 instances, LVS 439 exact + 2 withheld, checks pass, negative tests 4/4. Remaining: NASA "S" glyph malformed (fixed in the harness wave's chip migration), inner-radius sawtooth and the line-11 left gap open. Published file names use the publish date | coordinator |
| D1295 | Harness fix wave launched (one agent, owns harness / skill / tests / templates / render_preview / build_pic_layouts; then migrates both chips: withheld markers, stated counts, expected nets, strict LVS). Chips tab: viewer revealed on `gdsjam:rendered`, `fileLoaded` arms a 3 s fallback (older gdsjam) instead of the fixed 900 ms; pnpm check 0/0 | coordinator |
| D1296 | Harness fix wave done (2026-12-10): repeated-block ids, the runner as the one build entry point, netlist validation (withheld markers, stated counts, expected nets), strict LVS export by default, `render_preview.py --fit`; both chips migrated and rerun under the strict harness (pilot 1: 67 instances all exact, 58 connections, 8 nets, 50 cells; pilot 2: 441 instances, 439 exact + 2 withheld (PIN phase shifters, photodiodes), 611 connections, 455 cells); NASA "S" glyph redrawn; 63 harness tests and 62 self-test cases pass | coordinator |
| D1297 | Final pre-publish audit fixes, applied by coordinator (2026-12-10): pilot 2 logo layers moved 70/0, 70/1 -> 82/0, 82/1 (70 was taken); LVS credit carries the paper DOI; spiral description states the inner radius as an estimate (the picture shows a 23-28 px flat centre); logo description lists each logo's colours plus a trademark line (logos drawn as on the pictured die, no endorsement), also in `chip.yaml` attribution; README runner commands; chip publish names use the publish date `_layout_20261210` | coordinator |
| D1298 | HF publication (2026-12-10): 6 files to dataset `jwt625/gdsii` (commits 47fe195a, f0201d0e), each verified on its resolve URL (HTTP 200, size, sha256): liu gds 274666 B 67bbce1a328b, lvs.json 83808 B 587dba1ae8ae, lyp 1864 B c4ddf8f5dff9; murakowski gds 14018684 B 7515127f4f93, lvs.json 524910 B a7a50e837403, lyp 1863 B f98668a72058 | coordinator |
| D1299 | gdsjam examples (2026-12-10): jwt625/gdsjam#84 (two gallery entries in Photonics / Reconstructions with LVS and layer-properties URLs, attribution sections, KLayout previews; old LVS links without an example id pinned to `infinera-pic`, which a second LVS example would otherwise break); CI pass, merged (main 88b7a4f); release `web-v0.3.7` (also ships #83); worktree and branch removed. `gdsjam_example_id` set in both chips' `chip.yaml` | owner D1292 + coordinator |
| D1300 | Atlas release (2026-12-10): jwt625/photonics-atlas#4 merged (main f6ac66d); the repo's workflow runs only on push to main, so the gate ran locally first (pytest views + harness 79 passed, ruff clean, pnpm check 0/0, vitest 727 passed, base-path build, headless load against live gdsjam.com); Pages deploy succeeded, `/chips`, `pic_layouts.json` and previews HTTP 200 live. Skill step k now records the gdsjam release procedure (previews, EXAMPLES_README, exampleTree test list, pre-push checks, `web-vX.Y.Z` release, live bundle check) | owner D1292 + coordinator |
| D1274 | Fidelity: block level, paper backed, then best-effort pixel patch; fewer agent waves for low-res pictures | owner Q4 |

## TODO

- [x] Initial research: gdsjam, Infinera project, atlas app (2026-12-09)
- [x] Owner answers to 4 questions (2026-12-09)
- [x] Stream 1: gdsjam embed PR jwt625/gdsjam#83, branch `feature/embed-lvs-api` (2026-12-09; owner merges + tags web-v*)
- [x] Stream 2: atlas Chips tab + `build_pic_layouts.py` + Infinera entry (2026-12-09; local, not committed)
- [x] Stream 3: harness port + schematic generator + `layout` dependency group + skill draft (2026-12-10)
- [x] Stream 4: candidate completeness re-review; pilots picked (D1275) (2026-12-09)
- [x] Pilot 1 (eo/liu2023) through the skill, steps a-i (2026-12-10): 63 instances all exact (1 path each), 33 netlist connections (paper 28 / measured 5 / assumed 4), 8 nets, checks 0, 6/6 negative tests caught; scale 0.9556 um/px [0.941, 0.970] from the 200 um bar (a PDF vector overlay, 209.29 image px); tags paper 161 / measured 129 / assumed 70 / estimate 6 / atlas 4; one agent session, no subagents. Coordinator check: full-die overlay within ~1.5 px; electrodes are 8 polygons (2 per modulator) though the compare render's WG grow hides the 5 um gap; layout.png preview square with the 2.4:1 die letterboxed (fix in harness wave)
- [x] Pilot 2 (murakowski2024) through the skill (2026-12-10)
- [x] Skill revision from pilot feedback (D1296) (2026-12-10)
- [x] HF upload of pilot outputs (D1298); gdsjam gallery PR #84 + release web-v0.3.7 (D1299); Chips tab entries (2026-12-10)
- [x] Fresh-context audit of skill + harness (D1283) (2026-12-10)
- [x] Harness fix wave + chip migration (D1295, D1296) (2026-12-10)
- [x] Pilot 1 audits, fidelity (D1285) + structure (D1284) (2026-12-10)
- [x] Pilot 1 fix pass, chip-local (D1293) (2026-12-10); rerun under the strict harness after the wave
- [x] Pilot 2 (murakowski2024) steps a-i (2026-12-10): 386 instances, LVS 384 exact + 2 withheld, checks PASS, 4/4 negative tests; scale 6.5 um/px [4.8, 8.9] (no bar); drawn total 9.62 m vs paper ~7 m (open); 0 subagents
- [x] Pilot 2 audits (fidelity D1291; final pre-publish audit D1297) (2026-12-10)
- [x] Pilot 2 fix pass incl. logos (D1294) (2026-12-10)
- [x] README Chips sections + screenshot `docs/screenshots/chips.png` (2026-12-10)
- [x] Atlas PR #4, merge, Pages deploy check (D1300) (2026-12-10)

## Progress log

- 2026-12-10: atlas#4 merged and deployed; Chips tab live with 3 chips (D1300).
- 2026-12-10: final audit fixes (D1297); HF upload verified (D1298); gdsjam#84 merged, web-v0.3.7 released (D1299); README Chips sections.
- 2026-12-10: pilot 1 steps a-i done and checked by coordinator; fidelity + structure audits launched. Pilot 1 skill feedback (12 items) queued for the harness fix wave.
- 2026-12-10: harness + skill landed (D1280-D1282); pilots launched (liu2023-tfln-wdm-tx, murakowski2024-si-awg); fresh-context audit of skill + harness launched.
- 2026-12-10: gdsjam#83 merged by owner (main a3e39ce); local worktree and branch `feature/embed-lvs-api` removed. Prod gdsjam.com changes only after a `web-v*` tag.
- 2026-12-09: gdsjam#83 opened (6 items, 640 unit tests + 2 new e2e pass; CI pending at hand-off) (D1279).
- 2026-12-09: Chips tab built and checked (pnpm check 0/0, 727 tests, build with base path, test_views 16 passed, FCP 80-116 ms local, screenshots reviewed by coordinator); gdsjam PR scope extended (D1277, D1278).
- 2026-12-09: re-review done (12 papers, 8 axes); pilots eo/liu2023 and murakowski2024 (D1275); corrections D1276.
- 2026-12-09: request received; 3 read-only explorers (gdsjam, Infinera workflow, atlas app); 4 questions answered;
  proposal written; streams 1-4 launched.
