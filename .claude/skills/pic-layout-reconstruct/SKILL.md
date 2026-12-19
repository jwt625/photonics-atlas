---
name: pic-layout-reconstruct
description: Reconstruct a photonic integrated circuit as a hierarchical gdsfactory layout from a paper's die picture (or a die micrograph), backed by the paper's text - parameter sheet with locators, tagged netlist and schematic, scale from evidence intervals, cells from stated dimensions, placement and best-effort pixel patch, layout checks with negative tests, gdsjam LVS manifest, KLayout layer properties, Chips-tab entry, Hugging Face publication and gdsjam examples PR. Use when adding, revising or auditing a chip under pic_layouts/chips/, when changing the shared harness in pic_layouts/harness/, or when sizing agent waves for a reconstruction.
---

# PIC layout reconstruction (paper-backed)

Deliverable per chip: a hierarchical GDS whose instances are the paper's components (instance name = netlist id), a
netlist with provenance on every entry, a gdsjam LVS manifest (components, connections, schematic, nets) that
cross-probes the GDS, a `.lyp`, an atlas Chips-tab entry, and the three files on Hugging Face `jwt625/gdsii`.
It is a correspondence model, not a tape-out: the topology and dimensions come from the paper, the picture places
them, and pixel fidelity is patched as far as the picture allows.

Owner rule (2026-12-09): "block level paper backed but still best effort to patch pixel fidelity as possible. Most of
these new PIC pictures are lower res and thus should take fewer agent waves."

Reference build: the Infinera 1.6 Tb/s PIC (576 cells, 489 components, 329 connections, about 45 agent runs over 5
waves), built in a separate project; only its atlas entry `pic_layouts/chips/infinera-1p6t/chip.yaml` lives here. It
had no paper (a 19091 x 20000 px micrograph and a hand-traced component map); the harness here is its generalization
and reproduces its published manifest and `.lyp` byte for byte (LVS with `--lenient`: strict mode flags 29 legacy
findings; checks with `metal.floating_metal: info` for its 169 unlabelled metal islands).

## Files

| Path | What | Owner |
|---|---|---|
| `pic_layouts/harness/` | shared package (`__init__.py` lists the modules), `CONVENTIONS.md` (tags, frame, layers, names, ports, checks) | coordinator only; agents request changes |
| `pic_layouts/harness/templates/` | `config/*.yaml` and `netlist.yaml` to copy (a toy chip, built by the tests) | coordinator |
| `pic_layouts/chips/<slug>/chip.yaml` | atlas entry, fields in `pic_layouts/SCHEMA.md` | coordinator |
| `pic_layouts/chips/<slug>/netlist.yaml` | blocks, instances, ports, connections, stated counts, nets (schema `pic-netlist/2`, reference in `harness/schematic.py`); repeated structures from a committed `netlist_gen.py` | netlist agent, then coordinator |
| `pic_layouts/chips/<slug>/params.md` | parameter sheet: every value with its locator and tag | intake agent |
| `pic_layouts/chips/<slug>/scorecard.yaml` | confidence scorecard, 7 aspects 1-5 with a one-line note (rubric `pic_layouts/SCORECARD.md`) | scoring agent, then coordinator |
| `pic_layouts/chips/<slug>/config/*.yaml` | scale, layers, render, checks, lvs, lyp; `cells.yaml` (dimensions, um) and `placement.yaml` (anchors, image px) | one file (or top-level section) per agent |
| `pic_layouts/chips/<slug>/cells/`, `blocks/`, `build.py` | unit cells, block cells, top assembly (`main()`, package-relative imports) | one module per agent |
| `pic_layouts/chips/<slug>/negtests.py` | negative tests of the checks (`harness/negtest.py` cases) | structure agent |
| `pic_layouts/chips/<slug>/outputs/`, `references/` | GDS, manifest, figures; local pictures and tiles | not committed |
| `app/static/pic_layouts/<slug>/` | `layout.png` preview, web micrograph | coordinator |
| `tests/test_pic_layouts_harness.py`, `tests/test_pic_layouts_frame.py`, `tests/pic_layouts_toy.py` | harness tests on the template chip | coordinator |

Environment: `uv sync --extra layout --extra dev --inexact` (`--inexact` keeps packages installed outside the lock,
such as the fetch extra). Run from the repository root. The one way to build and verify a chip is the runner:
`uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/<slug> build|checks|lvs|lyp|preview|negtests|all`
(build imports `pic_layouts.chips.<slug>.build` with importlib, so relative imports work with a hyphenated slug; logs
`<chip>/.scratch/run_<step>_<ts>.log`). Single modules: `uv run python -m pic_layouts.harness.<module> --chip ...`. Paper inputs (read-only): `references/<paper_id>/text.md` (`<!-- page N -->`),
`figures/page_NN.png`, `img_pNN_k.png`; EO papers under `references/eo/<paper_id>/`. Atlas rows:
`data/components/components.csv` and `component_metrics.csv` (filter by `source_id`, e.g. `eo:liu2023`).

## Owner rules

- Never invent. A value the paper or the picture does not fix is `[assumed]` with its reason (gdsfactory default,
  typical value) or omitted. A plan view the source does not fix is withheld, not drawn dashed as a guess.
- Components, not pixels: identify each device and build it from gdsfactory cells with parameters; never trace
  outlines or edge maps into polygons. Identity matters more than outline fit (a rectangular grating coupler that
  fits a dark square is still wrong if the paper says focusing).
- Electrical I/O is critical, above all the high-speed lines (RF / GSG pads and their transmission lines to the dies):
  trace them on 6-8x enhanced crops before calling anything "not resolved"; a feature a human sees on the picture is
  drawn, not withheld under a blanket reason. Withheld entries are specific (which feature, where, why). Owner
  2026-12-10, POET 800G Rx: "why are the high speed electrodes on the left edge ... missing?? they are one of the most
  critical ones ... they are almost perfectly visible to me. Tell it to try harder."
- Connect the signal chain end to end, best effort, in the netlist, the schematic and the metal: every lane runs as
  one continuous path from its optical input to its electrical output (for a receiver: coupler -> demux -> lane
  waveguide -> photodiode -> PD-to-TIA pair -> TIA -> output pads). A component the picture hides (photodiodes under a
  flip-chip die) is still placed as a schematic / LVS component at its lane, tagged `[assumed]` with the reason, so the
  chain connects; only its geometry is withheld. Short die-to-die interconnects (PD die to TIA, laser to driver) are
  high-speed lines and are traced like the edge pads. Physics tells what must connect; the picture tells where. Owner
  2026-12-11, POET 800G Rx: "the differential pairs between the PD chip and the TIA chip are also missing ... the
  schematics of the chip should be connected to best effort. It is obvious the PD output should go to the TIA chip,
  and the traces are clearly identifiable on the picture."
- Strongest evidence wins: `[paper]` > `[atlas]` > `[measured]` > `[estimate]` > `[assumed]` (CONVENTIONS.md).
- User-facing text (chip.yaml, figure headers, schematic labels, manifest names and notes) in plain words and real
  citations: no decision ids, DevLog references, internal ids, agent or wave names.
- No absolute local paths, personal data or emoji in committed files. ISO dates.
- Micrographs are published as a web copy with credit and figure locator, hidden by default in the Chips tab (owner
  2026-12-09: "publish but ugraph off by default, and show the gds2 layout instead"); record the license as printed in
  the paper in `chip.yaml` `micrograph.license`. Full-resolution pictures, tiles and crops stay local.
- Public vendor die pictures without a paper are valid sources and publishable the same way (owner 2026-12-10:
  "pictures are fine, they are public and this is for educational purpose, all open access"). Within the current tag
  set: the owner's reading of the picture is `[measured: owner reading <date>, ...]`, vendor press values are
  `[estimate: <vendor> press <year>, ...]`; chip.yaml uses `source:` instead of `citation:`.
- Render only when asked or at an inspection point; one figure per question, looked at before it is cited.
- The coordinator orchestrates and does not do detailed fixes: geometry, cells, config and `.lyp` changes go to fix
  subagents (one per chip folder, one for the harness); the coordinator confirms findings, writes the briefs, checks
  the results on the figures and records decisions. A finding the coordinator confirms, or one the owner reports, is
  fixed at once without asking the owner (owner 2026-12-13: "WHY ARE YOU EVEN ASKING??? Go ahead. Let the subagents
  do it.").
- Active devices: every laser section, modulator, phase-shifter, heater and photodiode contact lies on its waveguide
  (physics), and the picture usually shows the contact metal on the ridge or arm; pads beside the guide feed it, they
  are not the electrode. Owner 2026-12-13, fandino2016: "the top two groups of electrodes are not even in touch with
  the waveguides" (laser pads drawn 36-40 um off the guide; the bright segmented bar under them was the contact
  metal; both audits passed it).

## Workflow

Each step lists its output; the coordinator records decisions and progress in the chip's DevLog.

### a. Paper intake and parameter sheet
Read the whole `text.md` (methods, captions, supplement, references to companion papers) and look at every figure that
shows the chip. Write `params.md`: one row per value (quantity, value, unit, locator `p.N Fig/Table/eq`, tag), plus
the atlas rows from the same paper (`[atlas: component_id]`) and values from a companion paper of the same group
(tagged `[paper: <citation> p.N]`, flagged as related, not this chip). List what the paper does not state (bend
radius, pad size, grating period, layer stack) and the die figure: page, image file, native px, scale bar, license.

### b. Netlist
`netlist.yaml` from the paper's block diagram and text: blocks (subsystems), instances (one per component the paper
names or counts), ports, optical and electrical connections. Every entry has `source`: `[paper: p.3 Fig. 1(b)]` for
stated topology, `[measured: ...]` for links only the picture shows, `[assumed]` for links neither shows (say why).
Before the validator: walk each lane / channel through the netlist from input to output and list every break; a break
needs a specific reason the picture and physics cannot close, otherwise connect it (owner rule above). Validator errors (pic-netlist/2; /1 files get the same rules): block / instance cycles, ids with dots or differing
only in case, an optical port in two connections, an electrical connection on an optical port (or the reverse),
`[paper]` without a page locator, `[assumed]` without its reason. Described-but-not-drawn components carry
`withheld: <reason>` (no layout, LVS match none with the reason); aggregates carry `count: N`. Stated counts are hard
constraints: `stated_counts:` (kind -> count, selector category / ids regex, source with locator; checked by the
validator and the LVS export, tabled in report.md). Expected electrical nets: `nets:` (instance-path qualified
NET_LABEL names; checks and LVS compare them); each electrical connection names its net in `net:` (checked against
the label on the metal of each drawn end, so a consistent swap of two names fails; set it in the generator; give
line cells electrical ports at their ends, or a swap inside one pair is AMBIGUOUS). A withheld part drawn as its parent
names its parent port in `parent_port:`. A leaf shared by repeated block copies gets the joined id
`<block>_<leaf>`. Repeated structures: write netlist.yaml from a committed generator (`netlist_gen.py`, "generated, do
not edit" header); the schema has no repeat construct. Give each functional block an `at` hint only when the automatic
band layout misplaces it (band heights follow symbol heights). Check: `uv run python -m pic_layouts.harness.schematic
<netlist> --svg <scratch>.svg [--png <scratch>.png]` (0 errors, 0 warnings) and look at it.

### c. Scale (evidence intervals)
One knob, `config/scale.yaml` `um_per_px`. For each evidence line compute an implied interval (physical size /
measured px, with both errors): scale bar > stated die size > stated device lengths (MMI, ring diameter, electrode
length) > pad and bond-wire standards (assumed physical sizes). Intersect the strong lines; weaker ones are
consistency checks. Record central value, range and every line in `evidence:`. Measure on the full-resolution figure
(half-intensity edge crossings), never on a page render when the embedded image exists. Scale bars drawn as PDF vector
lines over the figure are absent from the extracted image: `pdfscale PDF --page N --image-name img_pNN_k.png` gives
their length in image px. A tilted picture: `scale.yaml` `rotation_deg` (CCW on screen, PIL sign) or a deskewed copy
(`tiles deskew SRC OUT --deg D`, then rotation_deg 0); every picture read must be exactly `image_px`.

### c2. Enhancement per figure
Before identification, make an enhanced reading copy of each figure (`enhance --chip <dir> --out <png>`: percentile
stretch, optional CLAHE, gamma, unsharp; `--bbox ... --scale S` for a crop). Measure positions on it, never
intensities; `render --picture <png>` compares against it.

### d. Component identification
Locate every netlist instance on the picture: `bbox_px` and `conf: L` (located) or `I` (inferred). `bbox_px` is
measured on the picture, never copied back from the build output; a conf I box may come from paper dimensions placed
at measured anchors (say so in the source). Classify by function and the paper's words first, shape second.
Unlocatable instances stay in the netlist without a box. Count check: `stated_counts` against the instances.

### e. Cells and hierarchy
One parametric `@gf.cell` per component family; parameters from `params.md` (tag in the docstring or config),
gdsfactory defaults where unstated (`[assumed] gdsfactory default`). Hierarchy = netlist blocks: top cell (= `chip.id`),
block cells, unit cells. Instance names = netlist ids (`c.add_ref(cell, name=id)`), so the LVS export matches them
exactly. Repeated blocks are one cell instanced (mirrored where the picture is mirrored) with per-instance parameters.
Ports named per CONVENTIONS.md; block ports are the seams between agents and are listed in the block docstring.
Dimensions (um, tagged) go in `config/cells.yaml`, picture anchors (image px, measured) in `config/placement.yaml`
(templates in `harness/templates/config/`).
Waveguide bends (owner, 2026-12-10): Euler bends (gdsfactory `euler`, p = 0.5, minimum radius = the chip's bend
radius) on every route corner by default, never `gf.path.arc`; a lateral offset between parallel runs is ONE
S-bend over the whole offset run (curvature-continuous, no arc + straight + arc); use a larger radius wherever the
room allows (2-3x the minimum on sparse fan-outs); no tangent break anywhere, including seams between routes and cells. Exception: a bend shape measured on the source (e.g.
circle fits of the picture's bends) is drawn as measured, with its tag. The chip checks must fail on a kink or an
under-radius bend, with negative tests. Name every waveguide cell (routes, fans, loops, AWG arms) in `bends.smooth.cells`; measured tight bends get a cell-only `bends.exceptions` floor, which the smooth check also applies. Look at zoomed renders of a jog, a corner and a fan before publishing.

### f. Placement, then best-effort pixel patch
Place blocks and cells at measured anchors (px through `geom`), route with gdsfactory routing fitted to the band
centres on the picture. Then patch: compare (`render --compare`, picture | layout | overlay) region by region and fix
what the picture resolves (positions, lengths, bend radii, pad rows, metal fields), each fix with its measurement.
Stop where the picture stops resolving a feature: unresolved features keep paper or default values.
At 1-10 um/px (typical paper figures) a waveguide is sub-pixel: place by band centre, never fit widths to blur.
Render classes with `grow_px` close narrow gaps in the default panels: judge gaps and widths on `--no-grow` or `--roi`.
Insets and close-ups (the paper's magnified panels of this die) are the cell-level source: build each imaged cell from
its inset and compare it at the inset's own scale (`render --roi --no-grow --scale <die um/px / inset um/px>` stacked
with the inset) before acceptance; die-scale crops cannot show cell detail. Every feature the inset resolves is drawn
or withheld with a specific reason, including the dummy fill: identify each fill class (size, pitch, grid offset,
exclusion windows around waveguides) and draw at least two classes on their own layers. Owner 2026-12-11, rizzo2023
Rx: "ring and PD does not match what the inset has", "also does not match monitor inset", "looks like there are three
layers of dummies. You should implement at least two layers of them."
Layer model follows the process, not the function: one device-silicon layer carries waveguides, MEMS, tethers and
islands alike when the paper has one silicon film; etches are their own layers and never overlap the core except where
the device needs it (grating teeth). Etch shapes are clipped at port planes, never grown past them; no polygon with a
hole (keyhole outlines render solid in some viewers). Look at the finished layout in gdsjam's draw order (ascending
layer / datatype, the core under every etch), not only the harness render, which draws the core on top. Owner
2026-12-12, hu2025a: "the waveguide crossings are all missing" (crossing trench keyhole and ring drawn over the core
in gdsjam), "the tether and the waveguides should be on the same layer, and there are two additional small square
that should be removed" (assumed-width stoppers below the picture's resolution).

### g. Checks and negative tests
`checks --chip <dir> <gds>` must pass: WG overlaps 0, core pieces
facing each other across a gap up to 10 nm 0 (a cut guide, counted under `wg`), optical ports mated (equal widths within `ports.width_tol_um`)
or allowlisted, `port_groups` intact, metal SHORT / split / OPEN / FLOATING / SPACING / HEATER contact 0, expected
`nets` present and no extra, unlabelled floating islands allowlisted by box or declared `floating_metal: info` with a
reason, electrical ports on metal, bends at or above the minimum or excepted. Port findings (unmated, width) count
under `ports`. Startup errors, no silent defaults: missing `containers`, an allowlist entry without `reason`, a bad
layers.yaml, a picture not `image_px`, no `die_px`. Layers absent from layers.yaml are skipped (info). Every entry
reports its use count; unused entries warn. Connectivity LVS: `conn` (each netlist optical connection joins exactly
its ports through the drawn core, each `via` lies on its own connection, devices of one netlist kind join their ports
alike; `conn.kinds` rules, built-in for crossings, on every member), `nets` (each `net:` on its ends' metal) and
`etch` (etch layers over the core only inside `etch.overlap_allow` cells; every layers.yaml entry has a `role`, and a
non-etch layer over the core an `over_core:` reason) must report 0; a keyhole on the core fails, elsewhere it warns:
draw such a shape as separate polygons. `active` (2026-12-13): each configured active cell (laser sections, modulator
and phase-shifter electrodes, heaters, photodiode contacts; `active.devices` in checks.yaml, rules `min_overlap_um`
over the guide or `max_gap_um` beside it, each with a `reason`) has its contact / heater metal on its waveguide;
OFF-CORE / THIN / FAR findings give the gap in um; every chip with active devices configures it and carries one
`shift_layer` negtest that moves a contact off its guide (away from every other guide; `core: chip` cells can pass
a shift onto a neighbouring arm). `checks --selftest` (143 cases, about 3 s) must pass
after any harness
change. A new failure class found by an audit gets a negative self-test case first, then the fix.
Speed: about 1 s on a 70-instance chip, about 130 s on a 127-spiral chip (conn, nets and etch about 5 s of it; about
15 s on the 6727-instance hu2025a): negative tests run `--only <class>`.
`negtests.py` lists `negtest.Case(tag, expect, note, edit)` with edits on a GDS copy (`delete_instance` with prune,
`move`, `rename`, `swap_names`, `rewire`, `delete_label`, `move_label`, `swap_labels`, `add_box`, `cut_metal`) or a
config copy; every chip carries a route-name swap (`conn`), a crossing-to-bar case where it has crossings (`conn`)
and a consistent label swap where it has labelled nets (`nets`), and an etch box over the core where it has etch
layers (`etch`); `run_cases` writes copies to
`<chip>/.scratch/negtests/`, removes them when every case is caught (logs stay) and keeps them when one is not.

### h. LVS export and schematic
Fill `config/lvs.yaml` (template), registry and schematic `source: netlist`. `lvs_export --chip <dir>` writes the
manifest, `golden_paths.json` and `report.md`, then checks. Strict by default (exit 1): `none` that is not
`withheld`, a withheld id found in the GDS, `exact` with more than one path, `exact` on a conf L box with IoU below
`iou_low_note`, a block with not all member paths inside, expected nets missing or extra; always errors: ids colliding
ignoring case, `stated_counts` mismatches, a polygon over 8190 vertices (GDSII XY limit). `--lenient` reports the
strict findings as warnings (legacy builds only), `--check` verifies without writing. `generatedAt`: `--date`, else
`provenance.generated_at`, else the date in `published_gds_name`; never today, so reruns are byte-identical. Target:
every drawn instance `exact`; `alias` only with a note; `geometry` (picture box IoU) a fallback. Look at the schematic
in the report and in gdsjam. Net names come from NET_LABEL texts on metal. The manifest passes the netlist
connections through; their comparison with the drawn geometry is the checks classes `conn` and `nets`.
Hierarchical schematic: set netlist `schematic: {views: true}` (in the generator for generated netlists) when the chip
has more than about 60 drawn instances or the flat schematic is beyond 1:3 (the flat AWG view was 1:13.6). The export
then writes a root view of block boxes (wires merged per block pair, `xN`) and one view per block with boundary ports;
strict checks: one `device` item per drawn component across all views, block comps equal to their members, `open`
targets exist, view ids are hierarchy nodes, parents form a tree. Render every view and look at each:
`schematic <netlist> --png <out.png>` writes `<out>.png` (root) and `<out>.<block id>.png`; add `--pane` for
`<out>[.<id>].pane.png` at exactly the gdsjam pane fit (540 x 250 css px), and read the printed per-view fit lines
(viewBox, w:h, fit scale, main and secondary px; target >= 9 and >= 7 px). Look at the pane PNGs, not only the large
ones: give long block names a `short:` label (full name stays the hover title). A long stack of parallel lanes is
drawn with buses (trunk, one bus per sub-column, taps) and wraps into separate sub-column groups; check that each
group reads as parallel, not as a series chain. A view still beyond 3:1 is padded and should be split into child
blocks instead.

### i. Previews and chip.yaml
`lyp --chip <dir>` writes, `--check` verifies the file against the config without rewriting it (KLayout round
trip). Preview: `run ... preview` (`pic_layouts/render_preview.py <gds> <lyp> <png>`, layout aspect by default,
`--square` for 1600 x 1600). Web micrograph: `tiles web <src>
app/static/pic_layouts/<slug>/micrograph.jpg` (at most 4096 px, quality 80). `chip.yaml` per `pic_layouts/SCHEMA.md`
(citation, `paper_id`, scale and die notes with ranges, counts from the manifest, files, credit); then
`uv run python scripts/build_pic_layouts.py --check`.
Layer styles (`lyp.yaml`): metal and electrode layers get a light standard hatch (shaded, not solid and not outline
only), so the guide under them stays visible (owner 2026-12-13: "make the electrodes shaded but not filled. Right now
they are boundary only ... and it is confusing"); look at the result in gdsjam, not only in the KLayout preview.
Owner review before publishing: serve gdsjam locally (its repo's dev server, `pnpm exec vite --port <free> --strictPort
--host 127.0.0.1`, in tmux) and the three outputs from a small CORS file server on another free port, linked under
their published names; give the owner `?url=&lvs=&lyp=` links (owner 2026-12-13: "local gdsjam. No need to run both").

### j. Audit and coordinator check (before anything is published)
Fresh-context audit agents, read-only, two lenses (fidelity; structure), each writing a report with severities:
- Fidelity: netlist against the paper (every stated count and dimension, locators open to the cited page), component
  identities, placement against the picture at 1:1 crops, every inset / close-up against its cell at the inset's
  scale, withheld items not drawn, plain-word text, every
  lane connected end to end in the schematic, and every electrical line the picture shows (edge pads, die-to-die
  interconnects) drawn: list each electrical region of the die and say drawn / withheld with the reason.
- Structure: build determinism (two builds, XOR 0), checks and self-test rerun, negative tests of the checker on this
  chip (break a via, swap a label, shift a port), manifest against the GDS, no paths / ids / emoji in committed files.
The coordinator confirms each high finding itself before a fix wave, rules on the rest in the DevLog, and reruns the
checks, LVS export and figures after the fixes. Expect findings: both Infinera audit rounds and both history-showcase
pilots came back with real errors.

### j2. Confidence scorecard
After acceptance, score the chip against `pic_layouts/SCORECARD.md` from the record only (params.md, netlist tags,
check / LVS results, audit reports, the owner's feedback in the DevLog and session logs; no new paper or picture reads,
owner 2026-12-13). One fresh agent writes `scorecard.yaml` (notes: plain words, one line, about 100 characters; internal
references only in `basis:`, last line naming the calibration and audit); each score cites its evidence in `basis:`.
Eval: (1) the coordinator calibrates it against the other chips' scorecards (the same situation gets the same level;
read the rubric's anchor clarifications: a stated scale line counts only when its extent is located on the picture,
"audits passed" = high findings fixed and checked, level 5 review also needs a final audit, completeness counts LVS
exact + alias + geometry, optical 4 allows withheld end parts); (2) one fresh-context audit agent re-scores every aspect
from the cited evidence and reports disagreements; (3) the coordinator rules on each disagreement in the DevLog
(accepted / not accepted with the reason) and tightens the rubric wording when a ruling exposes an ambiguous anchor,
then rescores every chip the clarification touches; (4) `uv run python -m pic_layouts.harness.scorecard check` (all
valid, keys in order, no internal tokens in notes). Rescore when the chip is rebuilt or the owner reviews it: the
owner's own review of schematic or components is evidence for optical / completeness / review, cite it. Shown as a radar
plot (7 axes, overall, note of the hovered axis): atlas Chips list Score column (hover, click pins), gdsjam LVS "i"
popover, gallery card "i" (click pins) and the side-panel example hover card. The scorecard is not in the manifest and
nothing goes to Hugging Face for it (owner 2026-12-13: "only gdsii and lyp goes into huggingface", with the LVS
manifest).

### k. Publish and gdsjam examples PR
Names: `<slug>_layout_<YYYYMMDD>.{gds,lvs.json,lyp}` (`lvs.yaml` `published_gds_name`, `lyp.yaml` `hf_name`; the
manifest's `design.gdsFile` must name the GDS). A changed file set republished on a day already used carries a
revision suffix on all three names, `<slug>_layout_<YYYYMMDD>r<N>` (N = 2, 3, ...); names already on Hugging Face or in
a gdsjam release are never overwritten. `publish --chip <dir> stage --date YYYY-MM-DD` (lyp.yaml required;
the names must carry that date) copies the three files to `outputs/publish/` and records size, sha256 and source;
upload with the printed `hf upload` command after the coordinator's acceptance (a request to run chips from the
queue is the owner's go to publish them: do not ask again, owner 2026-12-13 "why are you asking? is the instruction in
the skill not clear enough?"; when the owner asks to review first, publish once the review's fixes are accepted); then `publish
--chip <dir> verify` (fails when the build changed since staging; each resolve URL: HTTP 200, same size, same sha256;
404 and network errors are FAIL lines) and record the commit and hashes in the DevLog. A changed layout or manifest is published under a new date.
gdsjam examples: branch + PR in the gdsjam repo adding the chip to `src/lib/examples/examples.ts` (`url`, `lvsUrl`,
`lypUrl`, `license`, `attribution`, `sourceUrl`, `fileSizeMB`, `folder: "photonics/reconstructions"`, preview
`public/previews/<slug>.png` copied from the chip's `layout.png`), an attribution section in
`src/lib/examples/EXAMPLES_README.md`, and the new id in the expected list of `tests/sidepanel/exampleTree.test.ts`.
Before pushing: biome format, `pnpm check`, `pnpm test`, `pnpm build`, and a headless `vite preview` load of
`?example=<slug>`. Gallery card text: `description` and `attribution` at most 15 words each (enforced by
`tests/sidepanel/exampleCardText.test.ts`; owner 2026-12-11: the cards were "too much, and they are getting
longer"); the full credit (citation, what is measured, assumed, withheld) goes in the example's `details` field, shown
behind the card's "i" icon popover (owner 2026-12-11: "put additional text into a "i" icon with hovering tooltip"),
and in EXAMPLES_README.md. Old LVS links without an example id open `infinera-pic` (pinned in `lvsIntegration.ts`). A
queue run goes end to end: after the coordinator's acceptance and green CI the coordinator merges the examples PR and
publishes the release itself, no question (owner 2026-12-15: "follow last night and go end to end ... unless the rubric eval is below 3": the audited
scorecard comes before any upload, and a chip with an overall score below 3.0 is not published anywhere, it is held and
reported to the owner with its weak aspects); any other gdsjam PR
(app code) still waits for the owner's word. The release is a GitHub release `web-vX.Y.Z` (patch bump, notes in the New /
Changes / Fixes style of the previous release) which triggers the gdsjam.com deploy; check the live bundle names the
new files. After merge delete the PR branch on GitHub and locally, and any worktree made for it (owner 2026-12-13:
"they should always be cleaned up right after merge"; both repos have delete-on-merge on). After every gdsjam or atlas
deploy, size-check every built file live against the deploy artifact (`gh run download`), not one page load: GitHub
Pages served 0-byte JS after successful deploys on 2026-12-13 and Cloudflare kept them; an empty file means re-run the
deploy, and if an edge or browser still holds it, a patch release on a new commit renames the main bundle (Pages keys a deployment by commit, so a release on the same commit is not served; DevLog-032). A broken live site is
fixed first, without asking. Then set `gdsjam_example_id` in `chip.yaml` and rerun `scripts/build_pic_layouts.py`.
Scorecards in gdsjam: regenerate `src/lib/examples/scorecards.ts` with `uv run python -m pic_layouts.harness.scorecard ts
<gdsjam>/src/lib/examples/scorecards.ts` (keyed by `gdsjam_example_id`, biome-stable output) in the same PR; gdsjam finds
the card by the loaded manifest's file name, so `?example=` and the Chips-tab `?url=&lvs=` loads both show it.
Practicalities (2026-12-19, DevLog-042): the gdsjam repo is the sibling checkout `../PlayGround/20251117_GDSJam/gdsjam`
(GitHub jwt625/gdsjam, base `main`); its main checkout may hold another session's uncommitted work, so build the PR in
a `git worktree` beside it and never stash, commit or reset the main checkout. `sourceUrl` is the atlas chip page
`https://outside5sigma.com/photonics-atlas/chips?id=<slug>`, as on the existing reconstruction cards (the DOI goes in
`details` and EXAMPLES_README.md). `gh release create --target` takes a branch or a full commit hash, not a short
one. Merge examples PRs with a merge commit, as before. `scripts/build_pic_layouts.py` reads every
`pic_layouts/chips/*/chip.yaml` and has no hold flag: while a chip is held, build the Chips data with its folder left
out (a scratch wrapper that filters the glob) and commit nothing of the held chip.

## Candidate queue

Survey of 2026-12-16 (DevLog-040; pictures and licenses in its table). Built: 21 chips (ding2017 and stabile2016 on
2026-12-19, DevLog-042). Held: guo2017a (16 x 16 silicon dilated Benes switch, audited overall 2.9; geometry 2, most
link guides and all crossings withheld; DevLog-042), waiting for the owner. Next, in this order: the two
POET / SPX transmit dies from weekly OFS #32 item 1, 400G FR4 Tx then 100G CWDM4 Tx (owner 2026-12-18: "put the POET Tx dies first
in the queue"; vendor pictures, same route as poet-800g-2xfr4-rx), chen2011a (40-channel SiN AWG receiver), ma2015, doerr2009. "The next two" = the first two not built; confirm the picture resolution first. Survey again when the list is empty.

## Agent waves

Size the waves by what the picture resolves, not by chip complexity alone. Concurrency at most 10.

| Picture | Typical | Waves |
|---|---|---|
| Paper figure, 0.3-3.4k px, about 1-10 um/px | most candidates | One build session (intake, netlist, scale, cells, placement, checks, LVS) + one fix pass + audits. Pilots: liu2023 (67 components) 1 session + 1 fix pass, about 3 runs incl. 2 audits; murakowski2024 (127-arm AWG) 1 session + 1 fix pass with owner feedback, about 4 runs incl. audits; rombouts2024 (310 components, InP) 1 session + 1 fix pass + 2 audits; poet-800g-2xfr4-rx (vendor picture, no paper) 1 session + 3 owner-driven fix passes (alignment marks, high-speed GSG lines, dark metal) + 2 audits; gehl2017 (35-arm AWG, packaged die under red light, about 22 um/px) 1 session + 4 fix rounds + 3 audits (the metal was misread twice: guessed routes through the column, then assumed column-edge paths an inset contradicted; resolved by withholding them); chen2012a (3844 instances, 3.1 um/px) 1 session + 1 fix pass + 3 audits (assumed 2 um wires where the picture resolves 28 um leads); fandino2016 (InP MWP filter, 194 components, 7.8 um/px, dark-field) and ikeda2020 (Si 16-ch WSS, 291 components, 4.35 um/px) each 1 session + 2 fix passes + 3 audits, about 6 runs (both builds withheld leads the picture shows or drew them too thin; the final audit found more traceable leads and a 5 px misplaced line: budget the second fix pass); catalalahoz2026 (barium titanate mesh, 58 unit cells, 1060 components, 3.77 um/px, regular lattice) 1 session + 1 fix pass + 3 audits, about 5 runs; rombouts2025 (InP 8 x 8 switch, 2095 components, 519 crossings, 4.0 um/px, hand-routed shuffle) 1 session + 2 fix passes + 3 audits, about 6 runs (first build drew S-bends at half the radius the picture shows; the final audit found three open guides drawn across the die in a bundle where the picture shows five lines, not eight); doerr2015 (Si DQPSK receiver, 142 components, 1.75 um/px) 1 session + 1 fix pass + 2 small rounds + 3 audits, about 7 runs (capacitor metal read upside down; wires drawn with the wrong kind found only in gdsjam); akazawa2026 (InGaAsP/Si 4 x 4 mesh, 397 components, 1.324 um/px, 7310 px picture) 1 session + 1 fix pass + 1 small text round + 3 audits, about 6 runs; doerr2011b (Si diversity receiver, 227 components, 4.028 um/px, printed waveguide layout plus photograph) 1 session + 1 fix pass + 1 small text round + 3 audits, about 6 runs, no high finding |
| Paper figure with close-up insets or SEM | rings, gratings, switch cells | as above, plus one agent per inset family to fix cell geometry. rizzo2023 transmitter (422 components, 2.718 um/px, six close-ups, cell families of the receiver reused): 1 session + 1 fix pass + 1 small round + 3 audits, about 6 runs, no high finding. geravand2025 (Si microring I/Q transmitter, 189 components, 1.922 um/px, three close-ups) 1 session + 1 fix pass + 2 small rounds + 3 audits, about 7 runs, no high finding left after the final audit. jayatilleka2019 (Si 16 x 16 ring crossbar, 2417 components, 1.934 um/px, one-cell close-up) 1 session + 2 fix passes (the second a lattice refit) + 2 schematic rounds after the local gdsjam look + 3 audits, about 8 runs |
| Die micrograph above 10k px, under 1 um/px | Infinera class | 5 waves: scale + catalog; unit cells by family; blocks; chip + routing + metal by region + fill; two audit rounds with fix waves. About 45 runs |

Revise the paper-figure sizing after each chip.
Each agent gets: the chip folder, the files it owns, the block ports it must meet (names, positions in px), the
relevant `params.md` rows, the commands to verify, and the rule to stop at the picture's resolution.

## Acceptance per level

- Unit cell: gdsfactory cells or primitives, no traced polygons; parameters tagged; compared with its reference
  instance and one other instance on the picture; gallery PNG in `outputs/cells/`.
- Block: all instances placed at measured transforms; internal optical ports mated; WG overlap 0; block checks pass;
  one region figure against the picture.
- Chip: all optical ports mated except stated I/O; checks pass; LVS export 0 errors with every netlist instance
  mapped; full-die compare; three or more region figures of different kinds; counts equal the paper's.

## Common pitfalls

- Metal net identity: a heater is a resistor, so its two ends are two nets with two label names; HEATER is not a
  conductor in `connectivity`.
- Missing vias that pass every check: on Infinera 16 tuner tabs ended in M2 under pad M3 without VIA2. Unlabelled nets
  hid it until the checker gave every electrical port an automatic net identity (OPEN terminal class). Label nets, and
  scan a whole class of device once one instance shows the defect.
- Mirrored cells: a mirrored copy (TM = mirrored TE) swaps left and right labels, port names and pad order. Check
  labels and net names per copy, and place text so it reads after mirroring.
- Bend minimum vs measured: the project minimum (Infinera 381 px = 110.5 um) did not hold everywhere (292-323 px
  bundles). Keep the minimum; add measured exceptions per route with both path and cell filters; an unresolvable bend
  may rest on an estimate only with that reason stated.
- Seams between agents: explicit block port names and boundaries (Infinera split metal at x 5700 / 9900); a trace that
  straddles a boundary gets one owner by decision.
- Shared walls and frames drawn twice (two blocks both drawing a trench wall): one owner per shared feature.
- A box on the picture (map registry, annotation box) is not a measurement; die box and anchors come from scale.yaml
  and measured edges.
- Silent fallbacks (missing config read as a default, a failed module skipped in the build) hide errors: raise.
- Metal routes the picture does not show (pad to device lead, common grounds): draw the measured ends (pads, risers,
  fans, device leads to where an inset shows them), withhold the path as a line instance between them with the same
  `net:` on each connection; the metal check reads the drawn ends as one node (no split, no OPEN) and the nets check
  still checks each end's label. Never draw an `[assumed]` path that an inset or the die contradicts, and never add
  an assumed metal level to make it fit (gehl2017, 2026-12-13).
- Guides in a bundle: count the lines on an enhanced crop where the bundle spreads or slants, before drawing the number the topology
  suggests; open inputs often end at the combiner. Checks and LVS cannot see an extra guide that is also in the netlist (rombouts2025,
  2026-12-15: three false guides, 12 false crossings, every check clean).
- Bend radii come from the picture (fit arcs on the ridge), never from a small default that passes the checks; an exception to the bend
  floor names its piece and its measurement, and a rule that grants itself a lower floor is a defect (rombouts2025).
- An allowlist entry can read "used 0 times" and still be needed: the use counter of `electrical_open_allow` counts
  OPEN uses only, while the FLOATING check also reads it (ikeda2020: deleting a "stale" entry gave 32 FLOATING
  findings). Delete an entry only after a check run without it.
- Leads sharing a band the picture does not separate: draw each lead at the measured band edges / pitch with an
  `[estimate]` tag, never withhold the band (ikeda2020: 11 leads first withheld as "no line leaves it there").
- An `[assumed]` value the picture resolves is a defect: measure line and lead widths on enhanced crops before
  assuming them (chen2012a pad leads 28 um, drawn 2 um at first).
- Placement coordinates off the 1 nm grid leave 1-2 nm core gaps at seams that every check class passes: snap at the
  source and merge the whole core layer to count pieces before calling routing done.
- Guides ending at 45 degree ports off the 1 nm grid leave 1 nm cuts at the seam (doerr2015, 2026-12-15: eight cuts, every check clean;
  the `wg` class finds them since then).
- Stacked metal (capacitor, bias plates): decide per plate which metal is on top from which edges run through on an 8x crop, then check the
  pad order against probe standards and any published pad label. Reading it upside down gave 12 pads the wrong net while nets and LVS
  agreed with each other (doerr2015). Every metal layer is a conductor in the checks, so a hidden short shows.
- Photodiodes in series need mirrored contact plans; copied cells put them back to back (doerr2015).
- A stated count that disagrees with the picture (rizzo2023 transmitter: 96 wirebonds stated, 88 pads visible): draw what the picture shows,
  record the conflict in params.md and in the published notes.
- A separate netlist for drawing (`netlist_schematic.yaml`) needs a build guard that it equals the text regenerated from `netlist.yaml`,
  with negative cases; otherwise a swapped lead reaches the manifest (doerr2015).
- A schematic whose port boxes take more wires than fit needs `schematic: {fit_ports: true}`; the export warns about wire ends off their box
  (must be 0 on new chips). `route: flow` on an electrical connection lays it out left to right and keeps it dashed.
- Schematic wires that cross foreign boxes or share a line with another net: set `schematic: {views: true, clear_wires: true}` on new chips;
  `--clashes` counts them (must be 0). For views of up to about 40 wires; four large chips did not finish with it (2026-12-17). jayatilleka2019
  (295 views, 2417 components) finished with it in the fix pass after `fit_ports` had left 5665 clashes: try `clear_wires` before falling back.
- Repeated arrays (crossbars): the schematic takes a box's column from the longest optical path, so a 2 x 4 tile of crossbar cells comes out
  as a wide staircase with small text (jayatilleka2019 tiles 6.6-9.05 px); no placement hint for view boxes exists yet (harness round). For a
  chip with hundreds of views, the local gdsjam look runs on a sample: root, every band, a corner tile, the centre tile, unit cells, ground.
- A cell lattice fitted on pad centroids alone is biased by a light rim that widens across the die (jayatilleka2019: columns 12-16 drawn up to
  2.8 px west); fit on several edge features per cell (guide line, dark bar, light square, pad edges) and report per-column medians.
- The coordinator's builder brief is not a source: take counts and figure numbers from the paper's text and captions (doerr2011b: the brief
  said 28 photodiodes and mapped Fig. 4 wrong; the builder followed the paper, 14).
- Publish the original picture, never a warped copy. Picture distortion goes into a small comparison-only shift with few nodes, its rms and
  maximum in params.md (akazawa2026: a 1,700-value shift table hid the residual).
- Guides measured on a frame or dashed line the authors drew over the picture are wrong: check each measured edge against the paper's
  annotations first (geravand2025, two guides).
- Dummy fill has its own lattice per block and may be one row only beside a device: count the rows on the close-up (geravand2025).
- What the shared checks do not see (leads in no connection, closed-ring continuity, heater centring, via enclosure) gets a build guard in the
  chip's `guards.py` with a negative test.
- Wires in the schematic show their true kind: dashed electrical, solid optical. Never mark an electrical link optical to get a better
  route. Load the manifest in a local gdsjam (`?url=&lvs=&lyp=`) and look at the root and every block view before the upload, not after
  (doerr2015, 2026-12-16: 30 heater and diode wires read as waveguides; the audit passed it and the first upload had to be superseded).
- Page renders vs embedded images: measure on the embedded full-resolution image; page renders resample.
- Annotation overlays on paper figures (white block boxes, labels, arrows) are not chip features.
- Render pitfalls: a slab drawn above grating teeth hides them; an upscaled native render cannot show sub-pixel
  features; region figures render the GDS at the target zoom with true geometry.
- gdsfactory: `grating_coupler_rectangular` ignores its width arguments when given a CrossSection object; pass a
  cross-section name or check the drawn widths.
- GDSII BOUNDARY holds at most 8190 vertices; long spirals or smooth outlines above it must be split (gdsfactory /
  KLayout split above 8000 points on write unless multi-XY records are enabled); the LVS export fails on them.
- KLayout texts: setting `Shape.text_dtrans` on a centred text dropped its position (0.30.5); copy `dtext`, set x / y,
  assign back (`negtest.move_label`).

## Commands

```sh
uv run python -m pic_layouts.harness.run --chip <chip> all [--lenient] [--date YYYY-MM-DD]   # or single steps
uv run python -m pic_layouts.harness.schematic <netlist.yaml> --svg <out.svg> [--png <out.png>] --json <out.json>
uv run python -m pic_layouts.harness.pdfscale <pdf> --page N --image-name img_pNN_k.png         # vector scale bars
uv run python -m pic_layouts.harness.enhance --chip <chip> --out <png> [--bbox x0 y0 x1 y1 --scale 2] [--clahe]
uv run python -m pic_layouts.harness.tiles make <picture> <chip>/references/tiles      # large pictures only
uv run python -m pic_layouts.harness.tiles deskew <src> <out> --deg D
uv run python -m pic_layouts.harness.tiles crop --chip <chip> x0 y0 x1 y1 --scale 2 --out <png> [--picture P]
uv run python -m pic_layouts.harness.render --chip <chip> <gds> --bbox x0 y0 x1 y1 --scale 2 --compare --out <png>
uv run python -m pic_layouts.harness.render --chip <chip> <gds> --die-compare --out <png> [--picture P]
uv run python -m pic_layouts.harness.checks --chip <chip> <gds> [--only wg,optical,metal,ports,bends,conn,nets,etch,active]
uv run python -m pic_layouts.harness.checks --selftest
uv run python -m pic_layouts.harness.lvs_export --chip <chip> [--check] [--lenient] [--date D]
uv run python -m pic_layouts.harness.lyp --chip <chip> [--check]
uv run python -m pic_layouts.harness.publish --chip <chip> stage --date YYYY-MM-DD | verify
uv run pytest tests/test_pic_layouts_harness.py tests/test_pic_layouts_frame.py
```
