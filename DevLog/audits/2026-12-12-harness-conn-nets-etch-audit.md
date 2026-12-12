# Harness audit: checks classes conn, nets, etch (2026-12-12)

This is a fresh-context, read-only audit of the uncommitted harness change. The change adds `pic_layouts/harness/lvs_conn.py`
and the classes `conn`, `nets` and `etch` to `checks.py`, plus `negtest.py` `swap_names` / `rewire` / `swap_labels`,
the chip netlist `net:` fields and the chip negtests. hu2025a-mems-benes-switch was left out because it is being rebuilt.

Method: mutations went on scratch GDS and config copies built with `negtest.Variant` (outside the repo, in
the session scratchpad (`auditb/`, not committed); scripts `exp_*.py`, helper `lib/aud.py`, logs `runs/*.log`).
Each copy was checked with `checks --chip <dir> <gds> --only <class>`. The chips' new negtest cases ran with `--out` in
scratch. `checks --selftest` ran in full (about 3 s, inside the 60 s cap; the CLI has no per-case filter). The chip `all`
runner was not run and no repo output was rewritten.

## Verdict

**Conditional pass.** The change does what its own tests claim, and it causes no false failures:
- The five chips report conn 0, nets 0 and etch 0 on their committed GDS.
- All 10 new chip negtest cases are caught (liu g/h, rombouts j/k/l, poet r/s, rizzo q/r, murakowski swap).
- The selftest passes 87 of 87.
- Mutations caught: device ports swapped, a route touching two routes, a via used by two connections, a crossing
  rotated 90 deg, a one-instance pass-through, labels moved to a neighbouring island, two device names swapped, two
  pad names swapped, an etch strip 0.011 um wide, and etch from an allowlisted cell spilling outside it.

The stated goal does not hold on every chip, though. Two cases still pass:
- A crossing turned into a bar or a pass-through in its shared cell (A1).
- A consistent label swap inside a differential pair on poet (A3), which passes both nets and metal.

Fix A1 and A3, or narrow the documented claim, before calling the goal met. A2 and A4-A7 are recommended.

## Findings

| id | severity | finding | reproduction | suggested fix |
|---|---|---|---|---|
| A1 | high | `conn KIND` only compares devices with each other (majority vote per kind). If the shared device cell changes, every instance changes alike and nothing is reported. A kind with one member is never checked. | rombouts: the shared `crossing` cell redrawn as a bar (o1-o4, o2-o3) gives `conn 0` (R1). As a pass-through (o1-o3) it also gives `conn 0` (R1b). The full checks fail only by chance: bends (the 5.4 um Bezier bar) and optical (port without WG). A bar drawn at a legal radius would pass. A per-instance rewire is caught (R3, negtest k). | Add an absolute expectation per kind, e.g. `conn.kinds: [{symbol or category, groups: [[o1,o2,o3,o4]], reason}]` or a built-in rule for symbol `crossing`. Check it on every member, including kinds with one member. Add a selftest where the shared cell is changed. |
| A2 | medium | The KIND signature only records which ports share a core piece. Core pieces that touch no port are invisible to it, such as an evanescently coupled ring. | rizzo: the ring polygon removed from ringA3 (per-instance copy of `ring_filter_BH8`) gives conn 0, and wg, optical and ports 0 as well (Z2). | Add to the signature the number of core pieces that touch no port (and their area, rounded). |
| A3 | high | `nets` falls back to "the instance's metal" for an end without a terminal. Any label on any island touching that instance then satisfies the end. On poet every one of the 112 drawn electrical ends falls back (pads_left 16, pd_pair 32, rf_out 32, tia 32). The 32 tia ends have no metal and are dropped silently. The info line still says "64 with `net:` on the labelled metal of every drawn end". | poet GDS `swap_labels("pdtia","pd1_s1","pd1_s2")`: nets 0 and metal 0 (P1). GDS `swap_labels("rfout","rf1_s1","rf1_s2")`: nets 0 and metal 0 (P6). Netlist-side swaps pass too (P4, P5). The swap across pairs (negtest s) is caught. rizzo uses the fallback only for `tr_gnd`, which is one island, so it is harmless there. | Count a fallback end as checked only when the instance metal touches exactly one labelled island; otherwise report `nets AMBIGUOUS` (strict) or at least leave it out of `ok`. Give the poet line cells (pd_pair, rf_out, pads_left) electrical ports on their metal so they have terminals. Count ends whose instance has no metal as unchecked in the info line. |
| A4 | medium | When a connection end is withheld and checked as its drawn parent, the end becomes port-less, so any port of the parent satisfies it. | poet netlist copy with lanes 1 and 2 retargeted to pd2.o1 and pd1.o1 (both withheld, parent `pd_die`, which has GDS ports o1-o8): conn 0 (P2). | Map the withheld child to one parent port: a netlist `parent_port:`, or the parent port nearest the child's `bbox_px`. Without a mapping, count the end as unchecked, not as "checked as their drawn parent". |
| A5 | medium | conn skips netlist ids with no GDS occurrence ("not drawn once", info only). The `to_withheld` exemption also applies when the connection's drawn via is missing. | rombouts: route `split1_in` (via between split1_mmi1.o4 and the withheld facet coupler) deleted gives conn 0; ports gives 1 (R9). Crossing x_i4o4_i2o2 deleted gives conn 0; ports gives 4 (R11). Port metadata stripped from a bar-rewired crossing gives conn 0; ports gives 4 (R12). Other classes and the strict LVS export catch these, but conn reports them as passing. | Report `conn MISSING` for a non-withheld device or via id with 0 occurrences. Apply `to_withheld` only when the connection has no non-withheld via. Report a device without GDS optical ports whose netlist connections name ports as an issue. |
| A6 | medium | A keyhole on the optical core layer is only a WARNING. The published rizzo GDS has one in every ring filter. | rizzo `ring_filter_BH8` (32 instances): the WG ring is one 515-point polygon with a cut line from (-1.912, 2.540) to (0, 2.540) um (outer r 3.18 um, inner r 2.54 um, area 11.50 um2). In the baseline `--only etch` it is 1 of 4 WARNING lines (logo, SLOT, WG). Poet adds 358 SQUARE keyholes, so a core keyhole drowns in decoration warnings. This is the same failure mode as the hu2025a "crossings missing" report; gdsjam rendering was not checked in this audit. | Fail on holes and keyholes on `conn.layers` (or warn separately at the top of the output). Redraw the rizzo ring without a keyhole (two half annuli) and look at it in gdsjam. |
| A7 | medium | If lvs.yaml `top_cell` differs from the GDS top, or the registry is not a netlist, conn and nets are skipped with an info line and the run passes. This is a silent fallback. | rombouts config copy with `top_cell: renamed_top`: CHECKS PASS {conn 0, nets 0} (R10). | Without `--cell`, raise (or at least WARNING) on a top mismatch. Keep the silent skip only for `--cell` subsystem checks. |
| A8 | low | `conn.kind_allow` `ids` is matched with `re.search`, so a short pattern exempts many devices. | rombouts `kind_allow: [{ids: "x_i4"}]` exempts 18 crossings, the bar included: conn 0, "used 18x" (R4). | Use `fullmatch`, or list the matched ids in the info line. |
| A9 | low | Config validation gaps. | (V1, V2) `kind_allow.ids` or `overlap_allow.cells` given as a list passes validation, then raises `TypeError: unhashable type: 'list'` in `re`. (V3, V4) Unknown keys are ignored: `conn: {layer: [M3]}` silently checks WG, and `etch: {sliver: 5}` is dropped. (V12) `etch.sliver_um: 100` has no upper bound and hides every overlap. (V15) `role: etch` on WG passes validation and gives 9 WG-on-WG findings. Rejected as they should be: conn.layers as a string, `[]` or an unknown layer; sliver true; empty ids; a bad regex; `conn` as a list; role `Etch`. | Type-check regex fields as str. Reject unknown keys under conn and etch. Bound `sliver_um` (e.g. below half the narrowest core width). Reject an etch role on a `conn.layers` layer. |
| A10 | low | etch is vacuous on all five audited chips: no layer has an ETCH name or `role: etch`. Layers that render above the core exist all the same: rombouts ETCH_MARK 91/0 over WG 305 um2, poet EC_MARK 918 um2 and SQUARE 219 um2, rizzo SLOT 61 um2. They are not physical etch, but in gdsjam's paint order they raise the same hidden-core concern. The name rule misses TRENCH and SLOT. | Flat `layer & WG` areas on each committed GDS; etch info "etch layers none". | Set `role:` explicitly for every non-core layer drawn over the core, or list the over-core layers as info so the owner can decide. |
| A11 | low | `etch.overlap_allow` covers a whole cell: any overlap inside an allowlisted cell is exempt, not just the teeth. | rombouts copy with SHALLOW_ETCH and `overlap_allow: ^crossing$`: a 2x2 um box over the crossing centre (E3, 164 um2 over 41 instances) and a bar over the through guide (E6, 147.6 um2) both pass. Spill outside the cell is caught (E4: 9 findings). | Add optional `layers` and `max_area_um2` per entry, and report the exempt area per entry. |
| A12 | low | Performance. On murakowski (15 MB) conn takes 19.0 s, against 1.9 s for etch and 1.2 s for nets. The whole-chip WG merges into 1 polygon of 1.83 M points, and `Region.merged` alone takes 17.3 s. The `holder` scan is quadratic below 20000 placed ids (synthetic: 1.3 s at 6727, 12 s at 19999), while the prefix-set branch takes 0.001 s. The docstring quotes 10 s for hu2025a, and the SKILL speed line does not mention conn. | `--only conn` / `etch` / `nets` timed on the committed murakowski GDS; cProfile; synthetic paths. | Subtract the device regions in deep mode (DeepShapeStore, as `etch_report` does) or per cell before merging. Always use the prefix set. Update the speed notes. |
| A13 | info | The R6 message is imprecise. When the netlist gives a via to two connections, the displaced via becomes a "device", so the finding reads OPEN instead of VIA. The case is caught (3 findings). | rombouts netlist copy: `i1o1_w1` connection given via `i1o2_w1` (R6). | Optionally report "via named by 2 connections" from the netlist before extraction. |

## Mutations caught (no finding)

| case | chip | result |
|---|---|---|
| ports o2 / o3 of mod1_mux swapped in the netlist (L1) | liu | conn 4 (OPEN, JOIN) |
| net of the upper electrode set to the lower one (L16); net as an integer (V11) | liu | nets 1 (WRONG); nets 1 (NAME) |
| crossing x_i4o4_i2o2 rotated 90 deg about its centre (R2) | rombouts | conn 8 |
| one crossing as a pass-through (R3) | rombouts | conn 1 (KIND) |
| WG bridge between routes i1o1_w1 and i1o2_w1 (R5) | rombouts | conn 1 (JOIN) |
| label soa_i1o2 moved onto the soa_i1o1 island (R7) | rombouts | nets 1 (WRONG) |
| two crossing names swapped (R13); two pad names swapped (R14) | rombouts | conn 16; nets 2 |
| SHALLOW_ETCH box over a route (E1); strips 0.012 / 0.011 um over the core edge (E2, E2b); parent etch over an allowlisted crossing's core (E5) | rombouts copy | etch 1 each |
| strip 0.008 um (E2c) | rombouts copy | ignored as a sliver (info), as designed |
| heater_C2 label moved onto the heater_C3 island (Z3) | rizzo | nets 1 (WRONG) |
| chip negtests: liu g, h; rombouts j, k, l; poet r, s; rizzo q, r; murakowski swap | all | caught |

Baseline on the committed GDS, `--only conn,nets,etch`: liu 1.0 s, rombouts 1.1 s, poet 1.1 s, rizzo 1.4 s, murakowski
19.4 s. All report 0 findings.
