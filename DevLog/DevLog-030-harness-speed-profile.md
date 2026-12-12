# DevLog-030: harness speed profile and fix outline (fix postponed to the next release)

Created 2026-12-12. Follows D1407 (DevLog-029). Status: profile done, fix postponed; nothing under `pic_layouts/`
or `tests/` was changed.

## Request (2026-12-12, Wentao)

"why is the full harness run taking so long? Profile it, and improve the speed at least 10x. Try hard."

Then paused, and: "sum up the bad scaling and profile/fix outline into a devlog, and postpone the fix to next
release".

The run in question: `uv run python -m pic_layouts.harness.run --chip pic_layouts/chips/<slug> all` (steps build,
checks, lvs, lyp, preview, negtests; each step but build is a `python -m ...` subprocess; negtests start one checks
subprocess per case with `--only <class>`).

## Method

- cProfile per check class, each class in a fresh process (`checks.run(top, [cls])` after `load`), on snapshots of
  the chip folders taken at 08:30 (config, yaml files and `outputs/layout.gds` of the 08:15 / 08:25 builds; the
  hu2025a run of agent A was still going in the repo). Same for `lvs_export` (outputs written into the snapshot)
  and for the chip builds (`--out` pointed at scratch, so the repo outputs were not touched).
- A 6-chip baseline of the unchanged code: `run ... all` per chip, wall clock, console, sha256 of every file under
  `outputs/` and `app/static/pic_layouts/<slug>/`, copies of the json / md / lyp / csv outputs, the per-case negtest
  logs. All 6 chips passed. The regenerated outputs match each other and the repo state at 98a70f3.
- Machine: 12 cores, 24 GB. Caveat: an 8-thread KLayout benchmark of mine overlapped the hu2025a baseline during its
  checks and lvs steps, so that row is about 10 % high (the 08:25 log of the same code: 300 s; per step build 12,
  checks 65, lvs 53, negtests 170). A clean re-time of hu2025a, and the `checks --selftest` / pytest baselines, were
  stopped by the pause and are not recorded.
- cProfile inflates pure-Python time (lvs: 119 s profiled vs 53 s plain); the class tables below are plain
  `time.time()` around the class, the profile only ranks the causes.

## Before: wall time per chip and step (baseline, unchanged code, 2026-12-12)

| chip | build | checks | lvs | lyp | preview | negtests | run all (wall) |
|---|---|---|---|---|---|---|---|
| liu2023-tfln-wdm-tx | 1.1 | 1.1 | 0.2 | 0.2 | 0.1 | 7.3 | 10.1 |
| poet-800g-2xfr4-rx | 1.4 | 1.7 | 0.5 | 0.3 | 0.1 | 22.1 | 26.3 |
| rombouts2024-inp-bs-switch | 1.9 | 1.6 | 0.9 | 0.2 | 0.2 | 14.8 | 19.8 |
| rizzo2023-kerr-dwdm-rx | 27.0 | 4.6 | 16.0 | 0.7 | 0.2 | 32.3 | 81.1 |
| hu2025a-mems-benes-switch | 13.0 | 75.9 | 62.2 | 0.6 | 0.3 | 181.0 | 333.3 (about 300 unloaded) |
| murakowski2024-si-awg | 12.8 | 155.1 | 1.5 | 0.3 | 0.4 | 172.8 | 343.2 |

Seconds. The 10x goal means about 30 s on hu2025a and 34 s on murakowski2024.

### Checks per class (s, fresh process each; plus about 0.4 s harness import and 0.6 s GDS import per process)

| class | hu2025a | murakowski2024 |
|---|---|---|
| wg | 3.8 | 120.3 |
| optical | 3.9 | 14.9 |
| metal | 12.9 | 0.6 |
| ports | 47.7 | 0.6 |
| bends | 0.7 | 15.8 |
| conn | 2.4 | 2.3 |
| nets | 0.9 | 0.1 |
| etch | 2.9 | 1.4 |

### Negative test cases (s, baseline run; each case = one checks process on one class)

- hu2025a (16 cases + 2 local): a, b (ports) 48 each; h-k (metal) 9 each; c, e, f, g, p6 4-5; d, p2-p5, p7 2-3.
- murakowski2024 (7 cases): overlap (wg) 124; radius / kink / tight (bends) 15-16 each; swap (conn) 4; shift,
  allow (ports) 2.
- liu, poet, rombouts, rizzo: 8 / 21 / 13 / 18 cases at 1-2 s each: process start and GDS import, run one after
  the other.

## Bad scaling: findings

### Generic overhead (independent of layout size)

| finding | cost | complexity |
|---|---|---|
| One subprocess per negtest case: import of the harness and gdsfactory (about 1.0-1.4 s) plus `gf.import_gds` (0.5-0.6 s on the large chips) | 1-2 s per case; on poet 21 cases = 22 s, the whole negtests step | O(cases) x process start |
| Cases and classes run one after the other on a 12-core machine | negtests = sum of the cases; checks = sum of the classes | serial |
| `run` starts one process per step | about 1.5 s per step (5 steps) | O(steps) |
| Each negtest case reads and writes a full GDS copy (Variant) | about 0.5 s on the 9 MB hu2025a GDS | O(cases x GDS size) |

Rejected suspect: negtests do not rerun the full checks; they already pass `--only <class>`. The cost is that the
targeted class is itself slow (ports on hu2025a, wg on murakowski2024), and that cases run serially.

### Code that scales badly with layout size

| # | where | cause | measured | complexity |
|---|---|---|---|---|
| 1 | checks ports, `unconnected_ports` | optical port mating: for every port a Python list comprehension over all ports of the container with numpy scalar `hypot` per pair. hu2025a containers hold 4096 (shuffle01, shuffle10), 2048 (shuffle02, 09), 2816 (top) ports: about 52 M pair tests | 44 s of 47.7 s (hu2025a); negtest cases a, b pay it again (48 s each) | O(n^2) per container |
| 2 | yaml, netlist reads | `yaml.safe_load` (pure Python) of the 5 MB hu2025a `netlist.yaml`, parsed again by every caller: lvs 9 parses (load_registry, load_schematic, load_netlist_raw x3, nl_drawn, nl_vias ...), metal 1 (expected_nets), conn / nets 1. Measured: pure Python 2.8 s per parse, libyaml (`CSafeLoader`) 0.48 s, same document (dict equality checked) | about 45 % of lvs (hu2025a), 8 s of metal (hu2025a, profiled); rizzo2023 lvs 16 s mostly the same | O(file size) x number of parses; lvs_conn already uses CSafeLoader, the others do not |
| 3 | lvs, `schematic._Hier.segments / loc / chain` | every view (439 on hu2025a) walks every connection (about 4400); `loc` rebuilds the block chain list on each call: 1.94 M `segments`, 5.8 M `loc`, 11.5 M `chain` calls | 23 s profiled (about 10 s plain) | O(views x connections x depth) |
| 4 | lvs, `lvs_export.view_groups` | per view, per subsystem a scan of the whole parent map to find its children | 21.7 s profiled over 439 views | O(views x H^2), H = hierarchy nodes |
| 5 | lvs, `check_views.members` | members of each block item recomputed by scanning all components with a parent walk | 4.8 s profiled | O(block items x components x depth) |
| 6 | checks wg, `wg_overlaps` | top container of murakowski2024: 14 groups (11 rows of spiral delay lines, 2 star couplers, PD bus) with overlapping bboxes = 78 pairs; each `row_i & row_j` is a full scanline boolean on 150-185 k point merged regions, 1.2-1.8 s per AND (92 s); merging the 11 rows costs another 13 s, row-internal pairs 13 s. Dense concentric spiral edges make the KLayout scanline slow (about 9 us per point; whole-chip WG merge, 1.83 M points in one polygon: 16 s) | 120 s (murakowski2024); negtest `overlap` 124 s | O(pairs x points), pairs O(groups^2) |
| 7 | checks optical, `optical_continuity` | merges the WG of every child cell with optical ports, the 11 rows included (1-1.7 s each), although for a row only "is WG under this probe point" is used (piece identity is used only for passive two-port cells and port_groups cells) | 12.8 s of 14.9 s (murakowski2024); hu2025a: 2.2 s merges + 1.6 s `Polygon.inside` over all pieces per probe | O(cell points) per cell, O(ports x pieces) probes |
| 8 | checks bends, `bend_report` / `smooth_report` | `_outline_caps` tests every outline vertex against every port in a Python generator (5.5 M calls, 3.3 s); `min_curvature_radius` window loop in Python with small numpy calls (6.6 s, 273 k circumradius calls); the own-shape WG merge of each cell done twice (once per report, 868 merges, 3.5 s); point lists built vertex by vertex | 15.8 s (murakowski2024); negtests radius / kink / tight 15 s each | O(vertices x ports) and O(windows) in Python |
| 9 | chip builds (chip code, not harness) | murakowski2024 `build.py gap()` pure Python 6.8 s, spiral length solve 3.1 s; hu2025a `blocks/ground.py` `Region.sized` 4.0 s (33 calls), merges 1.7 s; rizzo2023 `blocks/field.py fine_fill_blocks` `Region.not_interacting` 16.4 s (7 calls) + `sized` 6.1 s on about 270 k fill squares | 13 / 13 / 27 s; becomes the floor once the harness is fast | chip-specific |

Small items: `lvs_export.nl_drawn` / `nl_vias` re-load the netlist (counted in row 2); `etch_report` and
`polygon_holes` 1-3 s; metal `Extract` (LayoutToNetlist) 2.9 s on hu2025a, built separately by metal and ports
when they run in different processes.

## Bench results (scratch scripts, murakowski2024 rows 04 and 05 unless noted)

| approach | result | verdict |
|---|---|---|
| `and_bench.py`: merge both rows | 3.0 s | the cost to avoid |
| AND of merged rows / of raw rows | 1.64 s / 1.65 s, empty | merging first saves nothing |
| AND per child pair with bbox overlap (410 pairs of spiral / route children) | 1.75 s | no gain: the children are long arcs with chip-wide bboxes |
| `wg_rawpairs.py`: prefilter on raw polygon bboxes | all 78 top pairs survive | no gain, same reason |
| `and_bench2.py`: coverage >= 2 over all groups with a TilingProcessor, 200 um tiles, 8 threads | stopped after more than 4 min (35 CPU-minutes) | do not tile: every tile clips the huge spiral polygons |
| `and_bench3.py`: hierarchical (DeepShapeStore) AND | 6.65 s | slower than flat |
| `and_bench3.py`: raw edges (`Edges`, merged_semantics off) `interacting` | 0.025 s (build 0.011 s), 0 hits | the fast exact first test |
| `wg_prefilter2.py`: full prefilter (raw edge contact or vertex containment, then `Region.overlapping` on raw polygons, then a sliver test) | whole wg class 3.6 s on murakowski2024 (was 120 s), 2.2 s on hu2025a (was 3.8 s); 4600 / 7584 candidate pairs, 277 / 7300 with edge contact, 15 with shared area (star coupler x row, thin abutment slivers), 0 needing the exact merged AND | adopt |
| YAML: libyaml vs pure Python on the hu2025a netlist | 0.48 s vs 2.8 s, equal dicts; a pickle copy 0.006 s (deepcopy 0.037 s) | adopt, one parse per content |

Learned, changes the plan: (1) no bbox or tiling trick helps the spiral rows; only edge-level contact tests (box
scanner over short edges) are cheap. (2) An unrestricted `interacting` + AND on abutting pairs costs 20 ms per
spiral pair (5.5 s in all on murakowski2024, 6 s on hu2025a, slower than today on hu2025a); `overlapping`
(shared area, not touching) on the raw polygons is what makes it 2-4 s. (3) `kdb.Region` has no copy constructor
in KLayout 0.30.5 (`dup()`). (4) Parallel class processes cost about 1.5 s each to start, so small chips
(GDS under about 2 MB) should keep one process.

## Fix outline for the next release (priority order)

Each fix: expected gain, risk, proof of no change. The proof for every item is the regression harness (item 1):
identical check findings and info lines per class, identical output hashes, identical negtest catches.

- [ ] 1. Regression harness first. Records per chip (6 chips): console of `run ... all` (check sections per class,
      LVS report lines, negtest lines; times stripped before diffing), sha256 of every file under `outputs/` (GDS,
      LVS manifest, golden list, report.md, .lyp, murakowski arms.csv) and of the preview under
      `app/static/pic_layouts/<slug>/`, copies of the text outputs, each case's `neg_<tag>.log`; plus
      `checks --selftest` and `uv run pytest -q tests/test_pic_layouts_harness.py tests/test_pic_layouts_frame.py`
      (both still to record on the old code). Baseline of the old code: scratch `speed/reg/base/` (see below; may be
      lost, then regenerate it from this commit before changing code). Gain: none. Risk: none. Proof: two runs of the
      old code compare equal (they did today for the outputs).
- [ ] 2. YAML loader: one helper (chipcfg) with `CSafeLoader`, parsed once per file content in a process (cache keyed
      on the sha256 of the bytes, a pickle copy per call), used by `schematic.load_netlist`, `expected_nets`,
      `lvs_conn`, `ChipConfig.load`. Gain: lvs hu2025a about 25 s, metal about 6 s, rizzo2023 lvs most of 16 s.
      Risk: low (libyaml edge cases in odd yaml). Proof: dict equality on all chip yaml files, then item 1.
- [ ] 3. Ports mating: ports sorted by x, candidates from a `searchsorted` window of 2 tol, then the unchanged
      predicate per candidate in ascending index order. Gain: 44 s -> well under 1 s on hu2025a (checks and negtests a,
      b). Risk: low (window is a strict superset of the exact test). Proof: item 1, plus negtests a / b counts.
- [ ] 4. Schematic and lvs views: memoize `_Hier.chain`; index connections by the views their stations reach
      (segments of any other connection is empty); children map in `view_groups`; memoized members in
      `check_views`. Gain: about 20-25 s of the hu2025a lvs. Risk: low (pure functions). Proof: manifest sha256 and
      report.md identical.
- [ ] 5. wg prefilter: groups as raw placed polygons; a candidate pair goes to the unchanged merged AND only when
      raw edges touch or a contour vertex lies inside the other group, then `overlapping` finds shared area, then
      the shared area survives sized(-(tol - 3 dbu)) (3 dbu bound on merged-vs-raw rounding; tol <= 3 dbu: always
      exact). Gain: murakowski2024 wg 120 -> about 4 s, negtest `overlap` 124 -> about 6 s. Risk: medium (the
      argument that only slivers thinner than 2 tol are skipped must hold; a pair that passes is computed exactly as
      today). Proof: item 1, the negtest wg cases on all chips (murakowski overlap, hu2025a c, rizzo c, poet c / k,
      liu d, rombouts d) with identical lines and areas, the selftest wg cases.
- [ ] 6. Optical probes: full merge only for cells whose piece identity is used (passive two-port by unique port
      name, port_groups match); elsewhere merge only the raw polygons whose bbox holds the probe point. Gain:
      murakowski2024 15 -> about 2 s, hu2025a 3.9 -> about 1 s. Risk: low-medium (a probe within 1 dbu of a merge
      vertex). Proof: item 1, negtests with optical cases (rizzo d, poet d / i).
- [ ] 7. Bends: vectorize the `_outline_caps` port test (same elementwise numpy ops); one own-shape merge and point
      array per cell shared by both reports; `min_curvature_radius` with the window ends found vectorized and the
      exact per-window numpy sum kept wherever a decision is within a rounding bound (or keep the loop and only cut
      per-window overhead). Gain: murakowski2024 16 -> about 5 s (and its three bends negtests). Risk: medium
      (float order must not change). Proof: item 1, bend tables identical to the last digit.
- [ ] 8. Bounded parallelism: `checks` runs each class in its own process (at most 8, only for a GDS of 2 MB or
      more), prints the class sections in class order and one CHECKS line, so the console is unchanged; negtest
      edits stay sequential in the runner, each case's checks process starts as soon as its copy is written (at most
      8 at a time), lines printed in case order. Memory: about 0.5 GB per process on the large chips. Gain: checks
      -> slowest class plus about 1.5 s; negtests -> about 1/6 on every chip (poet 22 -> about 5 s). Risk: low
      (stderr order of warnings; config errors raised once in the parent). Proof: item 1, selftest, pytest.
- [ ] 9. Chip builds (chip code): rizzo2023 fill (`not_interacting` on 270 k squares), hu2025a ground `sized`,
      murakowski2024 `gap()`. Gain: up to about 20 s on rizzo2023, a few s each on the others; build is the floor
      for 10x on hu2025a and murakowski2024 (12-13 s of a 30-34 s budget). Risk: medium (the GDS must stay
      byte-identical). Proof: sha256 of `outputs/layout.gds` unchanged.
- [ ] 10. If 10x is still short after 2-9: run negtests concurrently with checks / lvs / lyp / preview after the
      build (negtests write only `.scratch/`), reported in step order and dropped when an earlier step fails.
- [ ] Docs: `pic_layouts/harness/CONVENTIONS.md` speed notes and the timings / commands in
      `.claude/skills/pic-layout-reconstruct/SKILL.md` (the checks docstring still says the AWG chip takes
      130-150 s); new `--jobs` flags.

Estimate after 2-8 (not measured end to end): hu2025a build 12 + checks about 6 + lvs about 8 + lyp / preview 1 +
negtests about 12 = about 39 s (8x); murakowski2024 13 + 6 + 1.5 + 1 + about 10 = about 32 s (11x). Item 9 or 10 is
needed for 10x on hu2025a.

## Scratch artifacts (session scratchpad, not committed, may be lost)

All under `speed/` in the session scratchpad:

- `PROFILE.md`: the first profile summary.
- `prof/`: cProfile dumps, `mur_<class>.prof`, `hu_<class>.prof`, `hu_lvs.prof`, `build_<chip>.prof`.
- `prof_class.py`, `wg_detail.py`, `merge_detail.py`, `opt_detail.py`, `ports_detail.py`: profiling scripts.
- `and_bench.py`, `and_bench2.py`, `and_bench3.py`, `wg_rawpairs.py`, `wg_prefilter.py`, `wg_prefilter2.py`: benches.
- `snap/<slug>/`: chip folder snapshots (hu2025a, murakowski2024) used for profiling.
- `reg/base/<slug>/`: baseline of the unchanged code (console.txt, hashes.json, files/, neglogs/, wall.txt);
  `reg/base_progress.txt`; `collect.py` (the collection script). `reg/base_hu2/` is an interrupted re-time
  (empty).
- `dev/`: copies of harness modules with partial, untested fix edits (yaml helper, ports search, optical probes,
  wg prefilter with an open bug: a `kdb.Region(region)` copy that KLayout 0.30.5 rejects, view_groups children map,
  check_views members, schematic chain memo and view index, negtest thread pool, parallel checks). A starting
  point only; redo against the regression harness.

Side effects in the repo of the profiling: the baseline runs regenerated each chip's outputs (identical hashes) and
wrote the usual `.scratch/run_*.log` logs; the interrupted hu2025a re-time left `run_build_20261212-090240.log` and
`run_checks_20261212-090240.log` in that chip's `.scratch/` (its build output is identical to the baseline).

## Progress

- 2026-12-12: profile per step and class on hu2025a and murakowski2024; 6-chip baseline recorded; wg, yaml benches.
- 2026-12-12: owner paused the fix: findings and fix outline written here; fix postponed to the next release.
