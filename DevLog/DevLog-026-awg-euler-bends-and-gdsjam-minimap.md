# DevLog-026: AWG waveguide bends (Euler, no kinks) re-release and gdsjam minimap docked by default

Created 2026-12-10. Decision range reserved: D1340-D1359.

## Request (2026-12-10, Wentao)

1. "i see sharp bends in the horizontal waveguides when they offset along y a bit. That is bullshit. There should not be
   any sharp bends for photonic waveguides. Similarly the 90 deg bends look like constant curvature. They should be
   euler bends by default. Ask the corresponding subagent to fix these errors, and re-release the gds."
2. "also, make gdsjam dock the minimap by default. No need to release for this update, will lump into next release."

## Findings (2026-12-10, coordinator)

- AWG arm routes (`pic_layouts/chips/murakowski2024-si-awg/build.py`, arm-route loop) step between disc rows with jogs:
  two points `(J - jl/2, y0), (J + jl/2, y1)`, slope at most 0.25 (`config/awg.yaml` `jog_max_slope`, about 14 deg),
  then `gf.path.smooth(..., radius=6, bend=gf.path.arc)`. The two 14 deg corners get 6 um circular arcs about 1.5 um
  long: a visible kink on a straight run. Same `gf.path.arc` on every 90 deg corner of the arm routes and the 51 output
  routes to the photodiode sites: constant curvature, curvature jump at each end.
- The spiral centre S-bend (`cells/spiral.py`) is two circular arcs joined to the Archimedean arms.
- The original reconstruction subagent is no longer reachable; a fresh agent takes the fix with this brief.
- TFLN pilot (`liu2023-tfln-wdm-tx/cells/route.py`) also draws circular arcs, but its 14 bends are circle fits measured
  on the paper's picture (0.25-0.4 px rms, R = 91.9 um); left as is, flagged to the owner.

## Plan

- Stream I (agent): AWG routes with Euler bends (gdsfactory `euler`, p = 0.5, minimum radius = the configured 6 um)
  on every corner; each jog a smooth S-bend (Euler or sine S-bend with min radius >= 6 um) instead of two small-angle
  corners (superseded by D1342: jogs stay diagonals); spiral centre S-bend curvature-continuous where practical; arm lengths still L_k = L0 + k dL exactly; a
  layout check that fails on any tangent break or a radius below the minimum, with negative tests; rebuild, checks,
  netlist and LVS manifest, revision `_20261210r3` staged (no upload). Coordinator views the zoomed jogs and bends.
- Stream J (agent): gdsjam minimap docked by default; branch, tests, PR, merge to main; no release.
- Coordinator: HF upload r3 + verify, atlas chip.yaml to r3 + rebuild + commit + deploy check, gdsjam examples entry
  to r3 on main (live at the next gdsjam release).

## Decisions

| id | decision | by |
|---|---|---|
| D1340 | Waveguide bends are Euler by default and no route may have a tangent break; small lateral offsets are S-bends (this part superseded by D1342). Exception: a bend shape measured on the source picture (TFLN circle fits) | owner |
| D1341 | Minimap docked by default in gdsjam; merged without a release, ships with the next one | owner |
| D1342 | Owner correction (2026-12-10): "short diagonal with two rounded corner is fine. You had sharp corners." Jogs stay diagonals with two Euler bends; the fix targets actual tangent breaks in the drawn waveguides. Skill and memory wording corrected; agent redirected | owner |
| D1343 | gdsjam minimap docked by default (2026-12-10): cause was a saved `minimap-state` from before docking became the default (floating saved on first move/resize, or no `docked` field) plus an undocked initial state when storage is unreadable; fix: state versioned (`version: 2`), older states load docked once, initial state docked; under 1024 px floating by design (unchanged). vitest 665 passed / 3 skipped, Playwright dock/rail/panel specs 28 passed (20 iPad skips), CI green; jwt625/gdsjam#86 merged (a68a467), no release (web-v0.3.8 still latest); coordinator viewed the old-floating-state shot (docked). Open: the layer panel has the same old-saved-state pattern | coordinator |
| D1344 | Stream I result (2026-12-10): r2 had no tangent break (max 3.3 deg at a route vertex, 2.04 deg at seams = spiral sampling); its corners were 6 um `gf.path.arc` drawn at 2.5-3.1 deg per vertex (facets visible only at a 3 um field), sub-1 deg corners as single vertices (below the 1 nm grid), curvature jumps at arc ends and the spiral centre. r3: Euler corners (p = 0.5, min radius 6 um, own sampler at <= 1 deg per vertex; matches gf.path.euler endpoints to 1e-5 um), spiral centre S-bend curvature-continuous (min radius 54.6 um), `bends.smooth` check (tangent break > 2.09 deg or local radius < 0.98 x 6 um) with kink / tight negative tests; r2 fails it (344), r3 passes; L0 18.156 -> 18.175 mm, max |L_drawn - L_target| on the GDS 0.0102 um; runner PASS; r3 staged (gds 14249610 B 31937462, lvs.json 598940 B d7c7c87e, lyp identical to r2), not uploaded. Coordinator view: at 50 and 30 um fields r2 and r3 corners are both visibly round and look the same; at a 500 um field both read as corners. What the owner saw is the 6 um radius at a coarse zoom, not a tangent break; asked the owner before release | coordinator |
| D1345 | Owner after the r2 / r3 side-by-side (2026-12-10): "the whole offset should be an s bend instead of this corner arc + straight + arc. r3 Spirals look good. PD corners still too sharp, there is enough space to 2x or even 3x the radius. Do r4 and update the comparison table." Supersedes D1342 on offsets. r4: every band-step offset one curvature-continuous S-bend over the whole run; photodiode route corners 3x (18 um) where they fit, else 2x; r3 spiral centre kept; skill and memory updated | owner |
| D1346 | r4 result (2026-12-10): 1432 band steps each one S-bend (two opposite Euler halves, no straight), run 20.00-73.06 um, min radius 14.25-2051 um; all 204 photodiode-route corners 18 um Euler, after the straight after each output stub went 5 -> 20 um (`output_bus.lead_um`, [assumed], matches the arm fan lead; with 5 um, 43 of 51 first corners could not take 18 um); r3 spiral centre unchanged; L0 18.179 mm, max |L_drawn - L_target| on the GDS 0.0098 um; checks PASS, LVS exact 439, neg tests PASS, tests 69 passed; staged r4 (gds 15167932 B 42f0af05, lvs.json 598940 B 8ca167cf, lyp identical), not uploaded. Coordinator viewed the a1 and d1 triplets | coordinator |
| D1347 | r4 released on the owner's go (2026-12-10, "release r4"): Hugging Face jwt625/gdsii commit 2781dba2, `publish verify` OK for all three; atlas AWG chip.yaml `files` and pic_layouts.json point at r4; r3 was never uploaded; gdsjam examples entry to r4 on gdsjam main (live at the next gdsjam release) | owner go, coordinator |

## TODO

- [x] Stream I: AWG Euler bends, kink check, r3 staged (D1344) (2026-12-10)
- [x] Coordinator view of the zoomed geometry (D1344) (2026-12-10)
- [x] Stream I r4: S-bend offsets, larger PD radius, staged (D1345, D1346) (2026-12-10)
- [x] Owner review of the r2 | r3 | r4 comparison ("Great. release r4") (2026-12-10)
- [x] HF upload r4 + verify; atlas r4 commit + deploy check; gdsjam examples entry to r4 on main (D1347) (2026-12-10)
- [x] Stream J: gdsjam minimap docked by default, merged to main (no release) (D1343) (2026-12-10)
- [x] Skill and memory: bend rule recorded (D1342) (2026-12-10)

## Progress log

- 2026-12-10: DevLog written; streams I and J launched.
- 2026-12-10: stream J done (D1343); stream I running.
- 2026-12-10: stream I done (D1344); release held for the owner's answer on corner radius.
- 2026-12-10: owner reviewed the comparison; r4 requested (D1345); agent resumed.
- 2026-12-10: r4 staged and viewed (D1346); comparison table sent to the owner.
- 2026-12-10: r4 released (D1347): atlas 1db24e5 deployed (first try), live pic_layouts.json names r4, headless load of the live Chips tab shows LVS 439/441 and the root view; jwt625/gdsjam#87 merged (2a4e71c, CI green), no gdsjam release (web-v0.3.8 still latest; the gallery entry and the docked minimap go live with the next one).
