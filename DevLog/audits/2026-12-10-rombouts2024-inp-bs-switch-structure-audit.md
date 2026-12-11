# Structure audit: rombouts2024-inp-bs-switch (2026-12-10)

Fresh-context, read-only. Scratch (builds, negative-test copies, logs, schematic PNGs, scripts): `pic_layouts/chips/rombouts2024-inp-bs-switch/.scratch/audit_structure/`. `outputs/` not written (sha256 and mtimes unchanged).

## Passed

- Determinism: two builds byte-identical to each other and to `outputs/layout.gds`; XOR 0 on all 5 drawn layers; 204 cells, 288 instances.
- `checks` PASS (all classes 0); `--selftest` PASS (66); chip `negtests.py` 6/6 caught.
- LVS `--check` strict: exact 272, none 29 (all withheld), 0 findings; 7 stated counts pass; 17 nets, one island per SOA. GDS names = 272 drawn ids + 16 blocks; no withheld id drawn; max polygon 1820 vertices.
- 22 schematic views; every pane fit meets 9 / 7 px (lowest 9.02 / 7.22).
- `lyp --check`, `build_pic_layouts.py --check` exit 0; chip.yaml counts 204 / 301 / 342 match; `paper_id` registered; CC BY 4.0 printed in the paper.
- `netlist_gen.py` output identical to `netlist.yaml`. No paths, personal data, emoji or internal ids in committable files or the manifest.
- 151 centre lines sampled: max vertex turn 0.40 / 0.87 / 0.52 deg (route / fan / loop, sampling steps under the limits); end headings within 0.0034 deg of the axis (seams tangent-continuous); info radius = geometric radius.

## Own negative tests

Caught (25): route and fan cuts; route, SOA, MMI shifts; crossing, MMI, SOA, pad deleted; trace cut at two SOA landings (via analogue); label deleted; pad bridge; SOA electrode bridge; stray, duplicated and in-cell (crossing arm, MMI body) WG overlaps; 1 deg kinks and an R 60 corner in route cells. Not caught: S1, S2.

## Findings

| id | sev | where | evidence | fix |
|---|---|---|---|---|
| S1 | high | `config/checks.yaml` bends; `harness/checks.py` bend_report | 69 of 151 WG cells (all fan_ / loop_) never checked on geometry: bends reads `info.min_bend_radius`, smooth covers `^route_` only. 1 deg kinks (fan_split1_fa, fan_i1o1_w1, loop_t_wg_loop), a 5 deg kink, and fan_split1_fa squeezed to about 1/4 radius: all exit 0. Geometry clean today. | Harness: per-regex floors in `bends.smooth`, then `'^(route|fan|loop)_'`; add fan kink / under-radius negtests |
| S2 | medium | expected nets | Labels soa_i1o1 / soa_i2o2 swapped: exit 0 (name sets only) | Harness: optional per-net `terminals:` (pad e1, SOA e1) checked on the island |
| S3 | low | schematic | Fabric view: wires through block boxes, overlapping `x4`; t_1x8: electrical wire through EC and MMIs, withheld MMI beside the bypassing wire; fab_x padded at 3:1 | `at` hints; split fab_x |
| S4 | low | cells.yaml:7, :14; wg.py:36; placement.yaml:31 | `corner`, `taper_length` unread (p = 0 hard-coded); stale soas comment | read or drop; fix comment |
| S5 | low | chip Python | ruff 10 (B905 plan.py:492 silent truncation risk, F841 plan.py:214, F401 netlist_gen.py:15, B007); 9 files unformatted | fix, format |
| S6 | low | README.md | "15 paths"; plan has 16 | 16 |
| S7 | low | cells.yaml:7 | Circular corners rest on one circle fit (documented exception) | fidelity: list fitted corners |

## Verdict

Structurally sound and consistent; hold publication for S1 (the required kink / under-radius guard covers 82 of 151 waveguide cells). S2 is a harness gap shared by every chip.
