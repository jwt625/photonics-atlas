# DevLog-025: hierarchical schematic views (Simulink-style drill-down) for the LVS schematic

Follow-up to [DevLog-024](DevLog-024-pic-layout-and-lvs-viewer.md). Decision ids D1310-D1329 reserved here.

## Request (2026-12-10, Wentao)

"schematics of the AWG chip is horrible, aspect ratio too extreme. Cant you layer it a few times i.e. high level show
rows of AWG first, and click to further expand? Similar to simulink blocks."

## Findings (2026-12-10)

- The AWG manifest schematic is one flat view, viewBox 616 x 8357 (aspect 1:13.6): the harness lays every drawn
  instance out as a layered flow graph, and star coupler -> 127 parallel arms -> star coupler -> 51 PDs becomes one
  column. 467 items, 15 groups.
- The gdsjam LVS manifest (`gdsjam.lvs/1`, contract C4 in gdsjam DevLog-008-00) has exactly one schematic view
  (`viewBox`, `groups`, `items`); `SchematicPane.svelte` renders it with pan / zoom and zoom-to-group. No nesting, so
  drill-down needs a gdsjam change plus a harness change.
- AWG netlist blocks are flat (no `parent`): star_in (2), row01..row11 (24..57 instances), star_out (1), pd_bus (51),
  logos (4), active (2, withheld). The TFLN transmitter (67 instances) and Infinera (blog schematic) stay as they are.

## Plan

Two streams in parallel, one shared contract (below), coordinator relays.

- Stream G (gdsjam, worktree `gdsjam-schematic-views`, branch `feature/schematic-views`, gdsjam DevLog-008-24):
  viewer support for nested views. Commit + push the branch; coordinator opens the PR.
- Stream H (atlas harness): `schematic.py` emits a root view of blocks and one view per block; `lvs_export.py`
  passes views through with strict checks; opt-in per netlist; enabled for the AWG only; publish revision suffix;
  tests; skill step. No HF upload.
- Then: coordinator review of rendered views, end-to-end check of the AWG manifest in the local gdsjam build,
  fresh-context audit, owner go for merge / release / HF upload.

## Contract: C4 amendment "schematic views" (additive, 2026-12-10)

```json
"schematic": {
  "viewBox": [0, 0, 0, 0], "groups": [], "items": [],
  "title": "optional root view title",
  "views": [
    { "id": "row05", "parent": null, "title": "Arrayed waveguides, spiral row 5",
      "viewBox": [0, 0, 0, 0], "groups": [], "items": [] }
  ]
}
```

- `views` is optional. Without it, behaviour is exactly as today (Infinera, TFLN manifests unchanged).
- The top-level `viewBox / groups / items` are the root view. Each entry of `views` is one nested view: `id` is a
  hierarchy node id (unique among views), `parent` is the id of the view it opens from (`null` = root).
- New item kinds: `block` and `port` (added to `device | wire | label | frame`).
  - `block`: a subsystem box in a view. Fields: `hier` (hierarchy node id it stands for), `open` (view id it opens;
    optional, a block without a view is a plain box), `comps` (every component id inside the block, recursively, so a
    component highlight lights the block in the parent view).
  - `port`: a boundary in / out port inside a nested view (Simulink inport / outport); `comps` empty or the
    component on the other side; optional `label`. Not selectable on its own.
- A component's home view is the view holding its `device` item (exactly one per drawn component, checked by the
  harness). `groups` bboxes are per view, in that view's coordinates.
- Viewer behaviour:
  - Pane opens on the root view.
  - Block: hover = hover of its hierarchy node; single click = select that node (same as the tree); double-click, or
    Enter on a focused block, opens its view.
  - The pane shows a view path (root title > ... > current view title) with an Up control; each path entry is
    clickable.
  - A selection from outside the pane (tree, layout, report, URL, postMessage) switches the pane to the selection's
    home view (component: its device's view; hierarchy node: the view holding its block) and zooms to it as today.
    A view the user navigated to is kept while the selection does not change.
  - Deep links / embeds: the current view id is part of the LVS URL state (read once in embeds, like `lvssvb`, which
    then applies to that view).
- Validation: view ids unique and existing as hierarchy nodes, parents exist and form a tree rooted at the root view,
  `open` targets exist, every view's SVG fragments sanitized like the root's.

## Decisions

| id | decision | by |
|---|---|---|
| D1310 | Drill-down is a viewer feature (gdsjam) plus generated views (harness), as an additive C4 amendment; flat manifests keep working unchanged | coordinator |
| D1311 | Opt-in per netlist (`schematic.views: true`), enabled for the AWG only; TFLN and Infinera schematics unchanged (owner's complaint is the AWG) | coordinator |
| D1312 | Republishing a changed manifest on a day already used: published names may carry a revision suffix `_<YYYYMMDD>r<N>` (all three files, so the GDS and manifest names stay paired); URLs already in gdsjam releases are never overwritten | coordinator |
| D1313 | Stream G accepted (2026-12-10; coordinator viewed the fixture root, row view and tree-driven switch): gdsjam `feature/schematic-views` 4948830, URL param `lvsview` (absent at root; `lvssvb` in that view's coordinates); block click pins the hierarchy node without moving the pane, double-click / Enter opens; an outside selection switches to its home view only with Fly on (Fly is on by default; with Fly off the parent block still lights); listed contract checks are load errors, dangling block `hier` and `open`/`parent` mismatch are warnings; svelte-check 0/0, vitest 659 passed / 1 skipped (16 new), e2e `e2e/lvs/` 12/12 incl. Infinera; real-AWG load pending stream H | coordinator |
| D1314 | Stream H accepted (2026-12-10; coordinator viewed root, row05, pd_bus): AWG root = input star coupler -> 11 row blocks (x8..x19) -> output star coupler -> x51 -> output waveguides -> x51 -> active devices, logos as a plain box; 16 views, all w:h in [0.61, 2.51], no wrapping needed (the 51 PDs are one netlist entry); via waveguides are wires with comps only in their block's view (root bundles carry no comps); extra strict check: each view is opened by a block in its parent. TFLN manifest sha256 identical (587dba1ae8ae), flat schematics identical without the flag, AWG GDS identical (7515127f4f93). Staged r2: gds 14018684 B 7515127f4f93, lvs.json 581473 B 754e805662b7, lyp 1863 B f98668a72058; old publish record kept as `publish_20261210.json`. Tests 84 passed, ruff check clean | coordinator |
| D1315 | Real-AWG end to end in the gdsjam dev build (2026-12-10; coordinator viewed root and tree-driven switch): r2 manifest loads with 0 issues; double-click row 5 opens it (`lvsview=row05`); tree selection of arm 41's spiral moves the pane to row 9 and lights A41 while the layout flies to the spiral. Viewer fix a6d9628: home view falls back to the first wire / label / frame item drawing the component (305 of 441 AWG components are drawn only as wires), then the subsystem's block view; vitest 660 passed. Found: at fit in the real pane (atlas embed ~540 x 250 px) root labels render at ~3 px and row-view arm labels at ~4-5 px; sent back to stream H with a target (main labels >= 9 px, secondary >= 7 px at a 540 x 250 fit, landscape w:h ~1.5-2.5, no crossings) | coordinator |
| D1316 | Readability and bus passes accepted (2026-12-10; coordinator viewed root, row05, row11, star_in at the 540 x 250 pane fit): first pass met 9 / 7 px but placed arms side by side, reading as a series chain with ~38 weaving wires (row 11), so parallel stacks are drawn as Simulink-style buses (trunk with xN, one in-bus and out-bus per sub-column, a tap per member carrying its via waveguide's comps; trunks and buses carry none). All 16 views meet 9 / 7 px at the pane fit; label_check: 0 overlaps, 0 crossings; root aspect 2.80:1 (5-column chain, not padded), star_out 2.55:1. r2 manifest 604424 B sha256 8aae592329e9; TFLN manifest and AWG GDS unchanged. Then: real-viewer recheck (stream G) and a fresh-context audit of both diffs | coordinator |
| D1317 | Fresh-context audit (2026-12-10): no contract violation, no load or navigation bug; independent check of the r2 manifest (8aae5923): 16 views, depth-1 tree, each view opened by exactly one block, block comps = recursive members, 437 of 441 components with exactly one comps-bearing item (4 logos undrawn as in the flat manifest), no internal shorthand. Fixes sent: generator - drop in-view titles when views are on (14 of 15 hidden under the viewer's path bar), no `<title>` in block hit fragments (double tooltip), `generatedAt` revision pattern = publish's `r[1-9]\d*`, check_views members by subsystem membership + wire-only components drawn once; viewer - Subsystem-mode layout click keeps a view inside the selected node, focus after Up / Space pins a block, pointer-based double tap for touch, `initialViewBox` only for its own view. Accepted as is: first click of a double-click pins the node (D1313). Audit's test-count remark was wrong (84 = harness 48 + frame 20 + views 16). D1314's manifest size / hash and aspect range are superseded by D1316 | coordinator |
| D1318 | Audit fixes verified (2026-12-10): gdsjam 2bf27b3 (Subsystem-mode keep, focus after Up, Space pins, pointer double tap for touch, scoped initial view box, embed `lvsSelect` beats a link view) and dd9daa9 (the drawing area starts below the 22 px view-path bar; at the atlas embed size 1140 x 812 the bar covered 6-15 px of root / row05 / pd_bus content before), vitest 666 passed, e2e lvs 12 + iPad double tap; generator: no in-view titles, no `<title>` in block hits, revision pattern aligned, members by subsystem, wire-only components drawn once; r2 manifest 598940 B sha256 c17fa613b6eb, tests 85 passed (49 + 20 + 16). Real viewer at 1600 x 900 and 1140 x 812: 0 issues, single tooltip, tree jumps to row09 / pd_bus; coordinator viewed both embed-size shots. gdsjam d5c095c points the AWG example at the r2 files; PR jwt625/gdsjam#85 opened (not merged; r2 not yet on Hugging Face) | coordinator |
| D1319 | Release on the owner's go (2026-12-10): AWG r2 files uploaded to Hugging Face jwt625/gdsii (commit 7443448b), `publish verify` OK for all three (gds 14018684 B 7515127f, lvs.json 598940 B c17fa613, lyp 1863 B f98668a7); jwt625/gdsjam#85 merged (bd7d18c, CI green); release `web-v0.3.8` deployed, live bundle names the r2 files and `lvsview`, no reference to the 20261210 AWG manifest; atlas AWG chip.yaml `files` point at r2, pic_layouts.json rebuilt (3 URLs changed), ruff clean, harness tests 49 passed | owner go, coordinator |

## TODO

- [x] Stream G: gdsjam viewer support (DevLog-008-24), branch pushed (D1313) (2026-12-10)
- [x] Stream H: harness views, AWG manifest regenerated, tests, skill (D1314, D1316, D1318) (2026-12-10)
- [x] Coordinator review of each rendered view; end-to-end in the local gdsjam build (D1315, D1318) (2026-12-10)
- [x] Fresh-context audit (D1317), fixes verified (D1318) (2026-12-10)
- [x] Owner go: gdsjam PR merge + `web-v0.3.8`, HF upload of the AWG revision, gdsjam example URLs, atlas commit (D1319) (2026-12-10)

## Progress log

- 2026-12-10: request received; findings; contract written; streams G and H launched.
- 2026-12-10: Stream H done (not committed). `schematic.py` `build_views` (opt-in `schematic.views: true`): root view
  of top-level blocks (Simulink-style box: name, component count, "opens" glyph), wires merged per (from, to, kind)
  and labelled `xN`; one view per block with drawn members (blocks without drawn instances or via waveguides, e.g.
  logos, stay plain boxes without `open`); boundary connections become left / right `port` items labelled with the
  outside node seen from the nearest common parent view; a via waveguide is the wire of its own block's view
  (wire comps) and only counts elsewhere; slots sorted by the other end and turns staggered per gap (no crossings in
  fans); isolated nodes in a row below; electrical-only sources one column before their target; a view taller than
  3:1 wraps its largest column into sub-columns with routing channels (tested with 64 lanes), else pads to 3:1.
  Flat output byte-identical without the flag (toy sha256 pinned in a test; TFLN manifest regenerated, sha256
  587dba1a... equal to its publish copy). `lvs_export`: `title` / `views` passed through, groups per view, strict
  `check_views` (one device item per drawn component across views, block comps = members, `open` targets, view ids
  are hierarchy nodes, parents form a tree, each view opened from its parent view), key order table extended;
  `generatedAt` reads `_YYYYMMDDrN.gds`. `publish.py`: revision suffix `_<YYYYMMDD>r<N>` (D1312). AWG: views on in
  `gen_netlist.py`; runner build / checks / lvs / lyp / negtests PASS; GDS sha256 7515127f... unchanged; manifest
  `murakowski2024-si-awg_layout_20261210r2.lvs.json` 581473 B, 16 views (root 16 blocks, 937.6 x 997; widest 2.51:1
  active devices, tallest 1:1.65 row 11); staged as `_20261210r2` (gds, lvs.json, lyp); the 20261210 files untouched,
  their publish record kept as `outputs/publish/publish_20261210.json`. `chip.yaml` URLs still name the 20261210
  files (switch after the HF upload). Tests: 84 passed (harness, frame, views). Views rendered to the chip's
  `.scratch/views/awg*.png`.
- 2026-12-10: Stream H readability rework (coordinator: views unreadable at fit in the gdsjam pane, root labels about
  3 px). Each view is now sized for the pane: fitted (contain) into 540 x 250 css px (`schematic.pane`), main text
  (block, device, port labels) >= 9 px and secondary (counts, `xN`) >= 7 px (`schematic.min_px`); per view the
  harness searches label modes (wrap 20 / 11 characters, short labels inline) and sub-column wraps (1-4), keeps the
  smallest font meeting the target and prefers 1.5:1 to 2.5:1. Block `short:` labels (AWG: "Spiral row N",
  "Output waveguides", "Active devices"), full names kept as SVG `<title>`; wrapped-column `xN` labels sit beside the
  column instead of in the routing channel. `schematic --pane` writes pane-size PNGs. All 16 AWG views meet 9 / 7 px
  (root 9.01 / 7.21 px at 1.80:1, wrap 2); star_in 1.08:1 and star_out 1.44:1 stay below the preferred aspect (11
  ports in one column) but meet the font target. Scripted check: 0 text overlaps, 0 text-on-wire, 0 wire crossings in
  all views. GDS 7515127f unchanged; flat output and TFLN manifest (587dba1a) unchanged. r2 manifest 600530 B, sha256
  7f77bfc9df3fdc9b2be0599283431f075229ced76d6444b2085413c5624b2f87, restaged; 20261210 files untouched. Runner
  build/checks/lvs/lyp/negtests PASS; tests 84 passed.
- 2026-12-10: Stream H bus pass (coordinator: wrapped row views read as series chains, about 38 weaving wires in row
  11 and 22 in the root). Parallel stacks (3 or more members, one source and/or one sink, no links among them) are
  drawn Simulink style: thick trunk with the total `xN`, one vertical bus per sub-column with its own `xN`, a short
  tap per member; wrapped, the in trunk feeds a line above the sub-columns and the out buses join a line below, so
  sub-columns are separate groups and no wire passes between another group's boxes. Trunks and buses carry no comps;
  a tap carries its member wire's comps (arm route vias) and highlights the path back to the trunk. Port columns
  (star views) use the same buses and may wrap. Labels: no orphan line ("Spiral row 1" stays one line), new label
  mode "fit" (wrap at the count line width); Logos at the bottom left; strokes scale with the font above 9 units.
  All 16 views meet 9 / 7 px; root 2.80:1 (above the preferred 2.5, a 5-column chain), others 1.50-2.55:1. 0
  overlaps, 0 text-on-wire, 0 crossings in every AWG view. GDS 7515127f, TFLN manifest 587dba1a and flat output
  unchanged. r2 manifest 604424 B, sha256 8aae592329e9ed4f8ef7417e18c3a1d8aa7209fb548ec8ea052fb643ce012adf,
  restaged (20261210 files untouched). Runner PASS; tests 84 passed.
- 2026-12-10: Stream H audit fixes. Views draw no title (the viewer's view-path bar shows it; flat output keeps its
  title) and the pane-fit search re-ran without it; block hit fragments carry no `<title>` (ports keep theirs in
  `draw`); lvs_export generatedAt accepts only `r[1-9]\d*` (as publish stage); check_views takes block members from
  component `subsystem` ancestry and checks that every wire-only component (via) sits in exactly one comps-bearing
  item, with negative tests for both and for r0 / r01. All 16 views meet 9 / 7 px; 0 overlaps, 0 crossings. GDS
  7515127f, TFLN manifest 587dba1a and flat output unchanged. r2 manifest 598940 B, sha256
  c17fa613b6eb40a5b1ea71047d2adc0017afe8937998763a638b7e45c12b1a9e, restaged (20261210 files untouched). Runner PASS;
  tests 85 passed (harness 49, frame 20, views 16).
- 2026-12-10 evening: owner said "release". HF upload and verify, gdsjam#85 merged, `web-v0.3.8` live and checked, atlas chip URLs switched to r2 and committed to main (D1319).
- 2026-12-10 evening: atlas deploy of 5803939 failed first on an unrelated app test timeout (`src/lib/layout/layout.test.ts` "scene geometry is finite": 5115 ms against the 5000 ms default; 4372 ms on the last green run; it loops over every served component, so it grows with each bench day). The deploy of bf89152 (DevLog-024 close-out) had failed the same way unnoticed. Re-run of the failed job passed; live `pic_layouts.json` names the r2 files and a headless load of the live Chips tab shows the AWG root view (Spiral row blocks). Open: that test needs a longer timeout before it fails deploys routinely.
