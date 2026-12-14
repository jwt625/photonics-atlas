# DevLog-032: reconstruction confidence scorecard

| Field | Value |
|---|---|
| Date | 2026-12-13 |
| Status | in progress |
| Related | DevLog-024 (Chips tab, harness), DevLog-031 (gehl2017, chen2012a; scorecard first proposed there), gdsjam repo (LVS toolbar "i" popover, manifest `gdsjam.lvs/1`) |
| Decision ids | D1480-D1499 (DevLog-031 holds D1460-D1479; the lit stream takes D1420-D1459) |

## Request (2026-12-13, Wentao)

- "yes build the confidence scorecard, and add it to the hovering info in both photonics atlas (when hovering on the
  left panel of list and when hovering on "i" on dashboard in gdsjam)"
- "no additional ingestion / raw material inspection unless really needed. Score based on prev reconstruction notes and
  audit notes as well as local convo log on my feedbacks."

## Scope

- Score all 9 published chips: liu2023, murakowski2024, rombouts2024, poet-800g Rx, hu2025a, rizzo2023, infinera-1p6t,
  gehl2017, chen2012a.
- Evidence: DevLogs, audit reports (`DevLog/audits/`), chip notes (`params.md`, `chip.yaml`, netlist and run-log
  summaries already written), the owner's messages in the local session logs. No new paper, figure or micrograph reads.
- Shown in two places: the atlas Chips list row hover, and the gdsjam LVS toolbar "i" popover.

## Plan

1. Rubric `pic_layouts/SCORECARD.md`: 7 dimensions, each 1-5 with anchored levels; overall = mean of the 7 (one decimal).
2. Per chip `pic_layouts/chips/<slug>/scorecard.yaml`: score + one plain-word note per dimension, internal `basis`
   (DevLog / audit / log references; not shipped).
3. Scoring: one agent per chip from the notes and an extract of the owner's messages (2026-12-01 onward, atlas and
   gdsjam session logs; infinera also its own project's notes); coordinator calibration across chips; fresh-context
   audit of the scores against the cited evidence.
4. Atlas: `build_pic_layouts.py` reads `scorecard.yaml` into `pic_layouts.json` (`scorecard`); Chips list `rowTip`
   shows it.
5. ~~Manifest key `scorecard` with a manifest-only republish on Hugging Face~~ (dropped on the owner's answer, D1480).
6. gdsjam: `src/lib/examples/scorecards.ts` generated from the atlas yamls (keyed by example id), lookup by the loaded
   manifest's file name (works for `?example=` and the Chips-tab `?url=&lvs=` loads), "i" popover section; tests; PR,
   release.
7. Live checks on both sites.

## Decisions

| Id | Decision |
|---|---|
| D1480 | Scorecard shipped in gdsjam's code, not in the manifest and not on Hugging Face (owner 2026-12-13: "why do you need to touch huggingface? just ship it in gdsjam. only gdsii and lyp goes into huggingface." / "and lvs yaml etc."). gdsjam matches the loaded manifest's file name to an example's `lvsUrl`, so the atlas iframe (`?url=&lvs=&lyp=`, no example id) shows it too. First proposal (manifest key + manifest-only republish of the 9 chips) dropped |
| D1481 | Rubric anchors tightened after the first 8 scorecards: scale level 4 = one stated line with no stated value in conflict, level 3 = a stated value conflicts (gehl2017 4 -> 3, rombouts2024 stays 3); optical level 4 includes withheld end parts (facet couplers and leads), level 2 = chains broken in the netlist (gehl2017 2 -> 4); completeness counts drawn = LVS exact, alias or geometry (infinera 486/489) |
| D1482 | Atlas: truncated cells show their own full text instead of the row hover, so the Chip name cell hover shows name + counts + scorecard; the year and count cells show the row hover (counts + scorecard) |
| D1484 | Fresh scorecard audit rulings. Accepted: placement 4 -> 3 for rombouts2024 (17 MMI ends not resolved, IoU 0.74-0.86), infinera (areas under wire bundles compared at block level, open residuals 10-30 px) and POET (dummy ends estimated, 1-3 px = 15-45 um vs 20 um lines); rizzo2023 optical 4 -> 3 (rings inside the de-interleaver chain withheld) and electrical 5 -> 4 (3 ring heaters withheld); chen2012a scale 4 -> 5 (stated die agrees on both axes within 1.3 %); POET geometry 2 -> 3 (78 % measured, same as infinera's 76 %); "owner" and internal jargon removed from notes. Not accepted: liu2023 scale stays 4 (the stated 2.8 mm length's extent on the picture is assumed: a check, not a line; rubric clarified); rombouts2024 review stays 3 (audits passed = high findings fixed and checked; final audit needed only for 5; rubric clarified); hu2025a placement stays 4 (borderline, audit agreed) |
| D1485 | Owner 2026-12-13: "draw a fucking radar plot instead of stupid text. Update both app. Also i dont see it on live gdsjam dashboard's "i" hover. ADD IT THERE TOO, and make the hover click stay-able instead of disappear." Radar plot (7 axes on a 1-5 grid, overall and date above, the hovered axis's note below) replaces the text rows in gdsjam's LVS "i" popover and is added to the gallery card "i" (the "dashboard": landing-page example gallery; now click-to-pin, popover moved to body so it is not inside the card button) and the side-panel example hover card. Atlas: a Score column (overall) whose hover shows the same radar and click pins it; the scorecard text is removed from the name-cell and row hovers (row hover back to counts) |
| D1486 | Owner 2026-12-13: "always report me the results from local served ver first, and then deploy" - written into the global CLAUDE.md (rule 18) and memory coding.md |
| D1487 | Owner 2026-12-13: "if you break live prod, top priority should always be fixing it unless you absolutely need my input" - a broken live site is fixed first, without asking; no local servers or side work meanwhile |
| D1483 | Scoring by one fresh agent per chip from the record only (owner: "no additional ingestion / raw material inspection unless really needed"); owner messages extracted from the atlas and gdsjam Claude Code logs 2026-12-01 onward; infinera from its own project's DevLogs and session logs |

## TODO

- [x] Rubric doc (2026-12-13)
- [x] Owner-message extract (scratch, not committed) (2026-12-13)
- [x] 9 scorecards (agents), calibration, audit (2026-12-13)
- [x] Atlas build + row hover (2026-12-13)
- [x] ~~lvs_export scorecard hook + manifest-only revision tool~~ dropped (D1480)
- [x] gdsjam type, lookup, popover, tests (2026-12-13)
- [x] Atlas deploy; gdsjam PR merged + release web-v0.3.15 (2026-12-13)
- [x] Radar plot in both apps, gallery i pinnable (D1485): atlas 21947f7, gdsjam PR #97 + web-v0.3.16
- [x] Live checks (after the deploy incident below)

## Progress log

- 2026-12-13: plan written. Owner-message extract: 157 messages 2026-12-01 onward from the atlas and gdsjam Claude Code
  session logs (scratch file).
- 2026-12-13: owner answer on the release question (D1480): no Hugging Face change; ship the scorecard in gdsjam.
- 2026-12-13: 9 scorecards written by 9 agents (one per chip). Coordinator calibration found two ambiguous anchors
  (scale: stated device lengths at both level 5 and level 3; optical: withheld facet couplers scored 2 on gehl2017 and
  4 on rombouts2024 / POET) and one reading question (infinera completeness: alias and geometry matches are drawn);
  rubric tightened, gehl2017 rescored (D1481). Overall: hu2025a 4.6, rizzo2023 4.1, chen2012a 4.0, liu2023 4.0,
  infinera 3.7, rombouts2024 3.7, POET 3.4, gehl2017 3.1, murakowski2024 3.0. `scorecard check`: 9 valid.
- 2026-12-13: atlas: `pic_layouts/harness/scorecard.py` (load, validate, shipped view without `basis`, `ts` writer),
  `build_pic_layouts.py` adds `scorecard` (9 chips; no `basis` / DevLog text in the JSON), `chip.ts` `rowTip` /
  `scorecardTip`, chip-name cell hover (D1482). svelte-check 0/0, chips vitest 6 pass (2 new). Local headless hover on
  the dev server: the gehl2017 name cell shows name, counts and the 8-line scorecard (screenshot viewed).
- 2026-12-13: gdsjam branch `feat/lvs-scorecard`: `ExampleScorecard` type, generated `scorecards.ts` (biome-stable:
  regenerating after `biome format` is byte-identical), `scorecard.ts` lookup by manifest file name, LvsToolbar "i"
  popover section (overall, date, rubric link, 7 rows with notes), `tests/lvs/scorecard.test.ts` (4 pass). pnpm check
  0/0; build ok. Local headless `vite preview`: gehl2017 by `?url=&lvs=&lyp=` (the atlas path) 394/524 and
  chen2012a by `?example=` 3844/3844 both show the scorecard, 0 console errors (screenshot viewed). The popover is
  scrollable and stays open while hovered (70vh cap).
- 2026-12-13: fresh audit of the 9 scorecards (every note number checked against its source; all completeness
  percentages and scale intervals correct); 6 score changes and note rewording accepted, 3 proposals not (D1484); rubric
  clarified (stated line located on the picture; audits passed; reviewed). Final overall: hu2025a 4.6, chen2012a 4.1,
  liu2023 4.0, rizzo2023 3.9, infinera 3.6, rombouts2024 3.6, POET 3.4, gehl2017 3.1, murakowski2024 3.0.
- 2026-12-13: shipped text version: atlas commit c3a3000 deployed (run 49153728681 success); gdsjam PR #96 merged as
  0bd7a2b, release web-v0.3.15, deploy run 49153948161 success; live gdsjam `?example=gehl2017` and `?url=&lvs=&lyp=`
  chen2012a showed the scorecard (0 console errors). Owner could not find it: he looked at the landing-page gallery
  card "i" (no scorecard there) and was sent prod checks instead of local results (D1486).
- 2026-12-13: radar version (D1485), served locally first (atlas vite dev 127.0.0.1:47622, gdsjam vite dev
  127.0.0.1:47621): gallery "i" on chen2012a: radar on hover, stays after click + pointer leave, axis hover shows the
  note, outside click closes, no example load; LVS "i" gehl2017 394/524 radar; atlas Score column 3.1 for gehl2017:
  radar on hover (3/3 runs), pinned after leave, note on axis hover, outside click closes, selected chip unchanged;
  0 console errors; screenshots viewed (one fix: Completeness label clipped, viewBox widened; Score header wrapped, column
  68 px). gdsjam pnpm check 0/0, 700 tests pass; atlas svelte-check 0/0, chips tests 5 pass. gdsjam PR #97.
- 2026-12-13: gdsjam web-v0.3.16 deployed (run 49156028069); live gallery "i" radar check passed (hover, pin, note,
  outside close, 0 console errors).
- 2026-12-13 incident: atlas deploy of 21947f7 (run 49155824461) reported success, but the GitHub Pages origin served
  0-byte bodies for 11 of the JS files (entry app.DZgDho-R.js and 10 chunks); Cloudflare cached them
  (cache-control max-age=14400), so every live page threw "(intermediate value).start is not a function". The build and
  the downloaded CI artifact both ran clean locally. Fix: `gh run rerun 49155824461` (attempt 2, success 20:07Z); the
  origin then served the right bytes and the edge entries expired and refetched (cf-cache-status EXPIRED/MISS).
  Verified live: 86/86 `_app` js/css files match the artifact sizes, browser byte-compare of the /chips load 0 diffs,
  /, /components, /chips, /history 0 page errors; Chips Score column radar: hover, pinned after leave, axis note,
  selected chip unchanged, outside click closes, 0 page errors (screenshot viewed). Lesson: after an atlas deploy,
  size-check the live `_app` assets against the artifact (an empty file means re-run the deploy) before anything else.
- 2026-12-14 incident 2 (gdsjam): gdsjam.com rendered unstyled; GitHub Pages served `assets/index-CfF5LuvK.js` (967,025 B
  in the artifact) and `version.json` as 0 bytes, with no deploy since the 20:00Z live check. Re-run of the web-v0.3.16
  deploy restored GitHub; one Cloudflare edge (LAX) cached the empty copy during the re-run window until its 10-min edge
  lifetime ended (02:38Z); browsers keep it up to 4 h (Cloudflare browser cache override max-age=14400), and the atlas
  iframe has its own cache partition. web-v0.3.17 (same commit a2a3e05) was never served: Pages keys a deployment by
  commit. gdsjam PR #98 (DevLog-008-27, docs only) merged as bbce133, web-v0.3.18 released (owner go): new main
  `index-DlIix1LK.js`; live 103/103 files match the artifact (3 edge + 1 origin request each), gdsjam.com 3 fresh loads
  styled with 9 gallery cards and 0 errors, atlas /chips embed loads chen2012a with 0 errors (screenshot viewed).
  Branches: 11 merged gdsjam branches, 2 worktrees and atlas `eo-consolidation` deleted; delete-on-merge enabled on both
  repos (owner: "they should always be cleaned up right after merge"). Skill step k updated (c07cf49).
